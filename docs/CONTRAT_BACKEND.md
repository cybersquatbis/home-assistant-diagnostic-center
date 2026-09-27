# Backend contract

## Community V2 generated sensors

A clean V2 installation exposes:

- `sensor.configuration_manager_audit`: `score`, `critical_count`, `unavailable_count`, `unknown_count`, `orphaned_registry_count`, `failed_config_entries_count`.
- `sensor.registry_central_etat`: `active_entities_count`, `entity_registry_count`, `devices_count`, `config_entries_count`, `disabled_entities_count`.
- `sensor.engineering_analyse_systeme`: `entities_count`, `references_count`, `write_candidates_count`, `missing_reference_count`, scan counters.
- `sensor.dependency_graph_systeme`: `critical_entities_count`, `high_entities_count`, `missing_entities_count`, `risk_score`.
- `sensor.engineering_audit_alarme`: `score`, `p1_count`, `p2_count`, `panel_count`, `referenced_panel_count`, `next_action`.
- `sensor.engineering_audit_energie`: `score`, `p1_count`, `p2_count`, `energy_sensor_count`, `next_action`.

## Community V2 actions

- `ha_diagnostic_center.run_all`
- `ha_diagnostic_center.audit_configuration`
- `ha_diagnostic_center.build_registry`
- `ha_diagnostic_center.analyze_usage`
- `ha_diagnostic_center.analyze_dependencies`
- `ha_diagnostic_center.audit_alarm`
- `ha_diagnostic_center.audit_energy`

The V2 dashboard calls these actions directly.

## V1 legacy script contract

The original V1 dashboard remains unchanged and can still be wired to the legacy `script.ha_diag_*` IDs. V2 itself does not create or require those script entities.
