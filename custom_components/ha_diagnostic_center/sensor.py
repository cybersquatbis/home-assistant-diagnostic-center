"""Diagnostic sensors exposed to Home Assistant."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DOMAIN, REPORT_ALARM, REPORT_CONFIGURATION, REPORT_DEPENDENCIES,
    REPORT_ENERGY, REPORT_REGISTRY, REPORT_USAGE,
)
from .engine import DiagnosticManager


@dataclass(frozen=True, slots=True)
class DiagnosticSensorDescription:
    key: str
    entity_id: str
    name: str


SENSORS = (
    DiagnosticSensorDescription(REPORT_CONFIGURATION, "sensor.configuration_manager_audit", "Configuration Manager Audit"),
    DiagnosticSensorDescription(REPORT_REGISTRY, "sensor.registry_central_etat", "Registry Central Etat"),
    DiagnosticSensorDescription(REPORT_USAGE, "sensor.engineering_analyse_systeme", "Engineering Analyse Systeme"),
    DiagnosticSensorDescription(REPORT_DEPENDENCIES, "sensor.dependency_graph_systeme", "Dependency Graph Systeme"),
    DiagnosticSensorDescription(REPORT_ALARM, "sensor.engineering_audit_alarme", "Engineering Audit Alarme"),
    DiagnosticSensorDescription(REPORT_ENERGY, "sensor.engineering_audit_energie", "Engineering Audit Energie"),
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    """Set up the six stable community contract sensors."""
    manager: DiagnosticManager = hass.data[DOMAIN]["manager"]
    async_add_entities([DiagnosticSensor(manager, description) for description in SENSORS])


class DiagnosticSensor(SensorEntity):
    """Push sensor backed by a DiagnosticManager report."""

    _attr_has_entity_name = False
    _attr_should_poll = False

    def __init__(self, manager: DiagnosticManager, description: DiagnosticSensorDescription) -> None:
        self.manager = manager
        self.description = description
        self.entity_id = description.entity_id
        self._attr_unique_id = f"{DOMAIN}_{description.key}"
        self._attr_name = description.name
        self._remove_listener: Callable[[], None] | None = None

    @property
    def native_value(self):
        return self.manager.reports.get(self.description.key, {}).get("state", "unknown")

    @property
    def extra_state_attributes(self):
        report = self.manager.reports.get(self.description.key, {})
        return {key: value for key, value in report.items() if key != "state"}

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        @callback
        def _updated() -> None:
            self.async_write_ha_state()
        self._remove_listener = self.manager.add_listener(_updated)

    async def async_will_remove_from_hass(self) -> None:
        if self._remove_listener is not None:
            self._remove_listener()
            self._remove_listener = None
        await super().async_will_remove_from_hass()
