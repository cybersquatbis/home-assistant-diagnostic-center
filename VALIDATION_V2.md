# V2 validation

Local pre-publish checks:

- Python files compile with `python -m compileall`;
- `manifest.json`, translations, icons and `hacs.json` parse as JSON;
- V2 dashboard parses as YAML;
- service names in `services.yaml` match the registered integration actions;
- repository includes Hassfest and HACS GitHub Actions.

Runtime validation still required on a real Home Assistant instance:

1. install through HACS or manual copy;
2. restart and add the integration;
3. confirm all six sensors;
4. call each service action;
5. confirm dashboard updates and no write actions occur;
6. inspect Home Assistant logs for custom integration warnings/errors.
