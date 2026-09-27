"""Read-only audit engine for HA Diagnostic Center."""
from __future__ import annotations

import asyncio
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import re
import time
from typing import Callable

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .const import (
    DOMAIN,
    REPORT_ALARM,
    REPORT_CONFIGURATION,
    REPORT_DEPENDENCIES,
    REPORT_ENERGY,
    REPORT_REGISTRY,
    REPORT_USAGE,
)

ENTITY_RE = re.compile(
    r"\b(?:alarm_control_panel|binary_sensor|button|camera|climate|cover|"
    r"device_tracker|fan|humidifier|input_boolean|input_button|input_datetime|"
    r"input_number|input_select|light|lock|media_player|number|person|remote|"
    r"scene|select|sensor|siren|switch|timer|update|vacuum|valve|water_heater)"
    r"\.[a-z0-9_]+\b"
)
SERVICE_RE = re.compile(r"(?:service|action)\s*:\s*([a-z0-9_]+\.[a-z0-9_]+)")

CONTROL_DOMAINS = {
    "alarm_control_panel", "button", "climate", "cover", "fan", "input_boolean",
    "light", "lock", "media_player", "scene", "script", "siren", "switch",
    "vacuum", "valve", "water_heater",
}
CRITICAL_DOMAINS = {"alarm_control_panel", "lock", "siren"}
ENERGY_DEVICE_CLASSES = {"energy", "gas", "power", "water"}
SKIP_DIRS = {".git", ".storage", "backups", "blueprints", "custom_components", "deps", "media", "tts", "www"}
SKIP_FILES = {"secrets.yaml", "known_devices.yaml"}
MAX_FILES = 300
MAX_FILE_BYTES = 1024 * 1024


@dataclass(slots=True)
class ScanResult:
    """Aggregate YAML reference scan without retaining file contents."""
    references: Counter[str]
    services: Counter[str]
    scanned_files: int
    skipped_files: int
    read_errors: int
    duration_ms: int


class DiagnosticManager:
    """Compute privacy-preserving, read-only diagnostics."""

    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.reports: dict[str, dict] = {}
        self._listeners: set[Callable[[], None]] = set()
        self._lock = asyncio.Lock()

    def add_listener(self, listener: Callable[[], None]) -> Callable[[], None]:
        self._listeners.add(listener)
        def _remove() -> None:
            self._listeners.discard(listener)
        return _remove

    def _notify(self) -> None:
        for listener in tuple(self._listeners):
            listener()

    @staticmethod
    def _timestamp() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _status(score: int, critical: int = 0) -> str:
        if critical > 0:
            return "critical"
        return "attention" if score < 85 else "ok"

    def _set_report(self, key: str, state: str, **attributes) -> None:
        self.reports[key] = {"state": state, "last_run": self._timestamp(), **attributes}

    def snapshot(self) -> dict[str, dict]:
        return {key: dict(value) for key, value in self.reports.items()}

    async def async_run_all(self) -> None:
        async with self._lock:
            scan = await self._async_scan_yaml()
            self._compute_registry()
            self._compute_configuration()
            self._compute_usage(scan)
            self._compute_dependencies(scan)
            self._compute_alarm(scan)
            self._compute_energy()
            self._notify()

    async def async_audit_configuration(self) -> None:
        async with self._lock:
            self._compute_configuration(); self._notify()

    async def async_build_registry(self) -> None:
        async with self._lock:
            self._compute_registry(); self._notify()

    async def async_analyze_usage(self) -> None:
        async with self._lock:
            self._compute_usage(await self._async_scan_yaml()); self._notify()

    async def async_analyze_dependencies(self) -> None:
        async with self._lock:
            self._compute_dependencies(await self._async_scan_yaml()); self._notify()

    async def async_audit_alarm(self) -> None:
        async with self._lock:
            self._compute_alarm(await self._async_scan_yaml()); self._notify()

    async def async_audit_energy(self) -> None:
        async with self._lock:
            self._compute_energy(); self._notify()

    async def _async_scan_yaml(self) -> ScanResult:
        return await self.hass.async_add_executor_job(self._scan_yaml_files)

    def _scan_yaml_files(self) -> ScanResult:
        start = time.monotonic()
        root = Path(self.hass.config.config_dir)
        references: Counter[str] = Counter(); services: Counter[str] = Counter()
        scanned = skipped = errors = 0
        try:
            candidates = sorted(root.rglob("*.yaml")) + sorted(root.rglob("*.yml"))
        except OSError:
            candidates = []; errors += 1
        seen: set[Path] = set()
        for path in candidates:
            if path in seen:
                continue
            seen.add(path)
            if scanned >= MAX_FILES:
                skipped += 1; continue
            try:
                relative = path.relative_to(root)
            except ValueError:
                skipped += 1; continue
            if path.name in SKIP_FILES or any(part in SKIP_DIRS for part in relative.parts[:-1]):
                skipped += 1; continue
            try:
                if path.stat().st_size > MAX_FILE_BYTES:
                    skipped += 1; continue
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                errors += 1; continue
            scanned += 1
            references.update(ENTITY_RE.findall(text)); services.update(SERVICE_RE.findall(text))
        return ScanResult(references, services, scanned, skipped, errors, int((time.monotonic() - start) * 1000))

    def _compute_registry(self) -> None:
        entity_registry = er.async_get(self.hass); device_registry = dr.async_get(self.hass)
        states = self.hass.states.async_all()
        disabled = sum(1 for entry in entity_registry.entities.values() if entry.disabled_by is not None)
        self._set_report(REPORT_REGISTRY, "ready", active_entities_count=len(states),
                         entity_registry_count=len(entity_registry.entities), devices_count=len(device_registry.devices),
                         config_entries_count=len(self.hass.config_entries.async_entries()), disabled_entities_count=disabled)

    def _compute_configuration(self) -> None:
        entity_registry = er.async_get(self.hass); states = self.hass.states.async_all()
        state_map = {state.entity_id: state for state in states}
        unavailable = [state for state in states if state.state == "unavailable"]
        unknown = [state for state in states if state.state == "unknown"]
        orphaned = [entry for entry in entity_registry.entities.values() if entry.disabled_by is None and entry.entity_id not in state_map]
        failed_entries = 0
        for entry in self.hass.config_entries.async_entries():
            value = getattr(entry.state, "value", str(entry.state)).lower()
            if value in {"setup_error", "setup_retry", "migration_error"}:
                failed_entries += 1
        unavailable_critical = sum(1 for state in unavailable if state.entity_id.split(".", 1)[0] in CRITICAL_DOMAINS)
        critical_count = failed_entries + unavailable_critical
        penalty = min(40, len(unavailable) * 2) + min(15, len(unknown)) + min(20, len(orphaned) // 3) + min(50, failed_entries * 20)
        score = max(0, 100 - penalty)
        self._set_report(REPORT_CONFIGURATION, self._status(score, critical_count), score=score,
                         critical_count=critical_count, unavailable_count=len(unavailable), unknown_count=len(unknown),
                         orphaned_registry_count=len(orphaned), failed_config_entries_count=failed_entries)

    def _known_entity_ids(self) -> set[str]:
        known = set(er.async_get(self.hass).entities)
        known.update(state.entity_id for state in self.hass.states.async_all())
        return known

    @staticmethod
    def _is_internal_reference(entity_id: str) -> bool:
        return entity_id in {"sensor.configuration_manager_audit", "sensor.registry_central_etat",
                             "sensor.engineering_analyse_systeme", "sensor.dependency_graph_systeme",
                             "sensor.engineering_audit_alarme", "sensor.engineering_audit_energie"}

    def _compute_usage(self, scan: ScanResult) -> None:
        refs = Counter({eid: count for eid, count in scan.references.items() if not self._is_internal_reference(eid)})
        known = self._known_entity_ids(); missing = [eid for eid in refs if eid not in known]
        write_candidates = sum(count for service, count in scan.services.items() if service.split(".", 1)[0] in CONTROL_DOMAINS)
        state = "attention" if missing or scan.read_errors else "ok"
        self._set_report(REPORT_USAGE, state, entities_count=len(refs), references_count=sum(refs.values()),
                         write_candidates_count=write_candidates, missing_reference_count=len(missing),
                         scanned_files=scan.scanned_files, skipped_files=scan.skipped_files,
                         read_errors=scan.read_errors, scan_duration_ms=scan.duration_ms)

    def _compute_dependencies(self, scan: ScanResult) -> None:
        refs = Counter({eid: count for eid, count in scan.references.items() if not self._is_internal_reference(eid)})
        known = self._known_entity_ids()
        unavailable = {state.entity_id for state in self.hass.states.async_all() if state.state == "unavailable"}
        missing = {eid for eid in refs if eid not in known}
        critical = {eid for eid, count in refs.items() if count >= 2 and eid in (missing | unavailable)}
        high = {eid for eid, count in refs.items() if count >= 5 and eid not in critical}
        risk_score = min(100, len(critical) * 20 + len(missing) * 5 + len(high) * 2)
        state = "critical" if critical else "attention" if risk_score >= 25 else "ok"
        self._set_report(REPORT_DEPENDENCIES, state, critical_entities_count=len(critical),
                         high_entities_count=len(high), missing_entities_count=len(missing), risk_score=risk_score,
                         scanned_files=scan.scanned_files, scan_duration_ms=scan.duration_ms)

    def _compute_alarm(self, scan: ScanResult) -> None:
        panels = [state for state in self.hass.states.async_all() if state.entity_id.startswith("alarm_control_panel.")]
        if not panels:
            self._set_report(REPORT_ALARM, "not_configured", score=100, p1_count=0, p2_count=0, panel_count=0,
                             referenced_panel_count=0, next_action="No alarm_control_panel entity detected")
            return
        p1 = sum(1 for panel in panels if panel.state in {"unknown", "unavailable"})
        referenced = sum(1 for panel in panels if scan.references.get(panel.entity_id, 0) > 0)
        p2 = 1 if referenced == 0 else 0; score = max(0, 100 - p1 * 30 - p2 * 10)
        next_action = "Restore unavailable alarm entities" if p1 else "Review alarm automation coverage" if p2 else "No priority issue detected"
        self._set_report(REPORT_ALARM, self._status(score, p1), score=score, p1_count=p1, p2_count=p2,
                         panel_count=len(panels), referenced_panel_count=referenced, next_action=next_action)

    def _compute_energy(self) -> None:
        sensors = [state for state in self.hass.states.async_all() if state.entity_id.startswith("sensor.")
                   and state.attributes.get("device_class") in ENERGY_DEVICE_CLASSES]
        if not sensors:
            self._set_report(REPORT_ENERGY, "not_configured", score=100, p1_count=0, p2_count=0,
                             energy_sensor_count=0, next_action="No energy, power, gas or water sensor detected")
            return
        p1 = sum(1 for sensor in sensors if sensor.state in {"unknown", "unavailable"})
        p2 = sum(1 for sensor in sensors if sensor.attributes.get("device_class") in {"energy", "gas", "water"}
                 and not sensor.attributes.get("state_class"))
        score = max(0, 100 - min(60, p1 * 12) - min(30, p2 * 3))
        next_action = "Restore unavailable energy entities" if p1 else "Review state_class on cumulative energy sensors" if p2 else "No priority issue detected"
        self._set_report(REPORT_ENERGY, self._status(score, p1), score=score, p1_count=p1, p2_count=p2,
                         energy_sensor_count=len(sensors), next_action=next_action)
