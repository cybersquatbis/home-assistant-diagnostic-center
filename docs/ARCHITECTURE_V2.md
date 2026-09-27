# Community V2 architecture

## Goal

Community V2 turns the public cockpit into a self-contained diagnostic package while keeping the private Diagnostic Maison Alain implementation separate.

## Layers

1. `custom_components/ha_diagnostic_center/engine.py`: runtime health checks, registry counts, privacy-preserving YAML reference scan, dependency/alarm/energy scoring.
2. `sensor.py`: exposes the six stable sensor IDs used by the public cockpit.
3. integration service actions: refresh one audit or all audits on demand.
4. `dashboard/HA_DIAGNOSTIC_CENTER_V2.yaml`: display and action layer.

## Scoring is heuristic

The V2 scores are generic health indicators, not Home Assistant Core validation results. A low score means the generic checks found conditions worth reviewing; it does not prove that the installation is broken.

## Usage and dependency scan

The integration scans local YAML text for Home Assistant entity IDs and service/action calls. It intentionally does not parse `.storage` and does not retain raw file content. This keeps the first community backend simple, local and privacy-oriented.

A future V2.x can add richer parsers or optional deeper analyzers without changing the six public sensor IDs.
