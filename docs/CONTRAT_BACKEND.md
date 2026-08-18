# Contrat backend de la carte

La carte attend les entités suivantes.

## Capteurs

- `sensor.configuration_manager_audit`
  - état : `ok`, `attention`, `critique`, etc.
  - attributs utilisés : `score`, `critical_count`.

- `sensor.registry_central_etat`
  - attribut utilisé : `active_entities_count`.

- `sensor.engineering_analyse_systeme`
  - attributs utilisés : `entities_count`, `references_count`, `write_candidates_count`.

- `sensor.dependency_graph_systeme`
  - attributs utilisés : `critical_entities_count`, `high_entities_count`, `risk_score`.

- `sensor.engineering_audit_alarme`
  - attributs utilisés : `score`, `p1_count`, `p2_count`.

- `sensor.engineering_audit_energie`
  - attributs utilisés : `score`, `p1_count`, `p2_count`, `next_action`.

## Scripts publics attendus

- `script.ha_diag_analyser_systeme_complet`
- `script.ha_diag_lancer_audit_configuration`
- `script.ha_diag_construire_registry`
- `script.ha_diag_lancer_analyse_usages_systeme`
- `script.ha_diag_lancer_analyse_dependances_systeme`
- `script.ha_diag_analyser_alarme`
- `script.ha_diag_analyser_energie_complete`

## Adapter à son installation

Si votre backend existe déjà sous d'autres noms, il n'est pas nécessaire de renommer vos entités. Modifiez les références dans `HA_DIAGNOSTIC_CENTER_PUBLIC.yaml` pour pointer vers vos propres capteurs et scripts.

Aucun de ces noms n'est imposé par Home Assistant : il s'agit du contrat choisi pour cette édition communautaire.
