# Changelog

## V2.0.0-beta.1 - Community backend

- add installable `ha_diagnostic_center` custom integration;
- add six generated diagnostic sensors compatible with the public cockpit contract;
- add seven read-only Home Assistant service actions;
- add configuration, registry, usage, dependency, alarm and energy audit engines;
- add local privacy-preserving YAML reference scan;
- add V2 Lovelace dashboard calling integration actions directly;
- add HACS metadata and GitHub validation workflows;
- keep the V1 dashboard available as a legacy interface.

### Beta note

Python/JSON/YAML syntax can be validated in CI, but the integration still needs real Home Assistant installation testing before a stable V2.0.0 tag.

## V1.0.0 - Community Edition

- first public release of HA Diagnostic Center;
- anonymized private references;
- published the `custom:button-card` Lovelace cockpit;
- documented the legacy contract with 6 sensors and 7 scripts;
- added installation, privacy and validation notes.

### Known V1 limitation

V1 publishes the interface only. Its audit backend was not included.
