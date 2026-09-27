# Installation - Community V2

## Option A - HACS custom repository

1. In HACS, open Custom repositories.
2. Add `cybersquatbis/home-assistant-diagnostic-center` as category **Integration**.
3. Install **HA Diagnostic Center**.
4. Restart Home Assistant.
5. Go to Settings > Devices & services > Add integration.
6. Search for **HA Diagnostic Center** and add it.
7. Verify that the six diagnostic sensors exist.
8. Make sure `custom:button-card` is installed and loaded.
9. Add a Manual card to a dashboard and paste `dashboard/HA_DIAGNOSTIC_CENTER_V2.yaml`.
10. Press **ANALYSER TOUTE LA MAISON** once to refresh all reports.

## Option B - manual custom component

Copy `custom_components/ha_diagnostic_center` into `/config/custom_components/ha_diagnostic_center`, restart Home Assistant, then continue from step 5 above.

## Service actions

- `ha_diagnostic_center.run_all`
- `ha_diagnostic_center.audit_configuration`
- `ha_diagnostic_center.build_registry`
- `ha_diagnostic_center.analyze_usage`
- `ha_diagnostic_center.analyze_dependencies`
- `ha_diagnostic_center.audit_alarm`
- `ha_diagnostic_center.audit_energy`

All actions are read-only diagnostics.

## First-run checks

Open Developer Tools > States and verify the six documented sensors. If an entity ID already exists in your installation, Home Assistant may add a numeric suffix; update the corresponding dashboard reference in that uncommon case.

## Uninstall

Remove HA Diagnostic Center from Settings > Devices & services, then uninstall/delete the custom integration. No equipment configuration is changed by the integration.
