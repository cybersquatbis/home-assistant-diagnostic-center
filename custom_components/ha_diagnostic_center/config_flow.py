"""Config flow for HA Diagnostic Center."""
from __future__ import annotations

from homeassistant import config_entries

from .const import DOMAIN, NAME


class HADiagnosticCenterConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Create the single local diagnostic instance."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Create the integration entry without external credentials."""
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        return self.async_create_entry(title=NAME, data={})
