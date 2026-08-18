# HA Diagnostic Center - Community Edition

HA Diagnostic Center is a local diagnostic cockpit for Home Assistant.

## Community V2

V2 adds an installable backend to the V1 Lovelace cockpit. The backend is a custom Home Assistant integration under `custom_components/ha_diagnostic_center` and exposes six stable diagnostic sensors plus seven service actions.

The private Diagnostic Maison Alain project is not part of this repository. This repository contains only generic community logic.

### What V2 audits

- configuration and runtime entity health;
- entity/device/config-entry inventory;
- YAML entity references and control service usage;
- dependency risk based on references plus current availability;
- alarm control panel health;
- energy, power, gas and water sensor readiness.

The backend is read-only: it does not turn devices on/off and does not rewrite Home Assistant configuration.

## Install V2

Recommended: add this repository to HACS as a custom **Integration**, install it, restart Home Assistant, then add **HA Diagnostic Center** from Settings > Devices & services.

Manual installation is also supported by copying `custom_components/ha_diagnostic_center` into your Home Assistant config directory.

Then install/load `custom:button-card` and copy `dashboard/HA_DIAGNOSTIC_CENTER_V2.yaml` into a Manual card.

Full steps: [`docs/INSTALLATION_V2.md`](docs/INSTALLATION_V2.md).

## Stable V2 entities

The integration creates these sensor IDs on a clean installation:

- `sensor.configuration_manager_audit`
- `sensor.registry_central_etat`
- `sensor.engineering_analyse_systeme`
- `sensor.dependency_graph_systeme`
- `sensor.engineering_audit_alarme`
- `sensor.engineering_audit_energie`

V2 calls integration actions directly, for example `ha_diagnostic_center.run_all`; it does not require the seven legacy `script.ha_diag_*` helpers.

## V1 remains available

`dashboard/HA_DIAGNOSTIC_CENTER_PUBLIC.yaml` is kept unchanged as the original V1 cockpit. It still documents its legacy backend contract in `docs/CONTRAT_BACKEND.md`.

## Privacy model

The backend runs inside Home Assistant. For YAML usage/dependency analysis it scans local `.yaml`/`.yml` configuration files, but skips `.storage`, `secrets.yaml`, `custom_components`, backups and other non-configuration directories. It retains aggregate counts only; it does not publish file contents, secrets, entity lists, tokens or personal identifiers.

See [`docs/CONFIDENTIALITE.md`](docs/CONFIDENTIALITE.md).

## Development status

**V2.0.0-beta.1**

The code is designed for Home Assistant 2026.1+ and includes GitHub validation for Python syntax, JSON, Hassfest and HACS repository checks. A real Home Assistant installation test is still recommended before declaring V2 stable.
