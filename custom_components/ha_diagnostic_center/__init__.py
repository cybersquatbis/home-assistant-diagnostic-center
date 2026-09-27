"""HA Diagnostic Center community backend."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import config_validation as cv

from .const import (
    DOMAIN,
    PLATFORMS,
    SERVICES,
    SERVICE_ANALYZE_DEPENDENCIES,
    SERVICE_ANALYZE_USAGE,
    SERVICE_AUDIT_ALARM,
    SERVICE_AUDIT_CONFIGURATION,
    SERVICE_AUDIT_ENERGY,
    SERVICE_BUILD_REGISTRY,
    SERVICE_RUN_ALL,
)
from .engine import DiagnosticManager

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

SERVICE_METHODS = {
    SERVICE_RUN_ALL: "async_run_all",
    SERVICE_AUDIT_CONFIGURATION: "async_audit_configuration",
    SERVICE_BUILD_REGISTRY: "async_build_registry",
    SERVICE_ANALYZE_USAGE: "async_analyze_usage",
    SERVICE_ANALYZE_DEPENDENCIES: "async_analyze_dependencies",
    SERVICE_AUDIT_ALARM: "async_audit_alarm",
    SERVICE_AUDIT_ENERGY: "async_audit_energy",
}


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up integration-level service actions."""
    domain_data = hass.data.setdefault(DOMAIN, {})

    async def _handle_service(call: ServiceCall) -> None:
        manager: DiagnosticManager | None = domain_data.get("manager")
        if manager is None:
            raise HomeAssistantError(
                "HA Diagnostic Center is not configured. Add it from Devices & Services first."
            )
        await getattr(manager, SERVICE_METHODS[call.service])()

    if not domain_data.get("services_registered"):
        for service in SERVICES:
            hass.services.async_register(DOMAIN, service, _handle_service)
        domain_data["services_registered"] = True
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up the configured diagnostic backend."""
    domain_data = hass.data.setdefault(DOMAIN, {})
    manager = DiagnosticManager(hass)
    domain_data["manager"] = manager
    domain_data["entry_id"] = entry.entry_id
    await manager.async_run_all()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the diagnostic entities."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        domain_data = hass.data.get(DOMAIN, {})
        domain_data.pop("manager", None)
        domain_data.pop("entry_id", None)
    return unload_ok
