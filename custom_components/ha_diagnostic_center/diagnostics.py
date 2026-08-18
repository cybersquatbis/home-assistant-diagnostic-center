"""Downloadable diagnostics for HA Diagnostic Center."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN, VERSION


async def async_get_config_entry_diagnostics(hass: HomeAssistant, entry: ConfigEntry) -> dict:
    """Return count-only reports. No entity ids or file contents are included."""
    manager = hass.data[DOMAIN].get("manager")
    return {"version": VERSION, "reports": manager.snapshot() if manager is not None else {}}
