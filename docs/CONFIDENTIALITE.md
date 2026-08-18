# Confidentialite - edition communautaire

The public repository contains only generic logic. No entity names, device IDs, users, IP addresses, notification targets or rules from the private Diagnostic Maison Alain installation are included.

## V2 local scan

Community V2 performs part of its usage/dependency audit by reading local `.yaml` and `.yml` configuration files inside the Home Assistant config directory.

The scanner deliberately skips `.storage`, `secrets.yaml`, `known_devices.yaml`, `custom_components`, backups, `www`, media, TTS and dependency directories. It also limits the number and size of scanned files.

Raw configuration content is not stored in sensor attributes or diagnostics. The public sensors expose aggregate counts and scores only.

## No external transport

The integration has no external Python requirements and no network client. Its audits run locally inside Home Assistant.

## Before sharing your own modified dashboard

Review any dashboard YAML you have customized before publishing it. Entity IDs, room names and URLs can reveal private information even when no password is present. Never publish raw `.storage`, secrets, access tokens or Home Assistant credentials.
