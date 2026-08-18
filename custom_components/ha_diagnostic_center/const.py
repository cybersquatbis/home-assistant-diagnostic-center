"""Constants for HA Diagnostic Center."""
from __future__ import annotations

DOMAIN = "ha_diagnostic_center"
NAME = "HA Diagnostic Center"
VERSION = "2.0.0-beta.1"
PLATFORMS = ["sensor"]

SERVICE_RUN_ALL = "run_all"
SERVICE_AUDIT_CONFIGURATION = "audit_configuration"
SERVICE_BUILD_REGISTRY = "build_registry"
SERVICE_ANALYZE_USAGE = "analyze_usage"
SERVICE_ANALYZE_DEPENDENCIES = "analyze_dependencies"
SERVICE_AUDIT_ALARM = "audit_alarm"
SERVICE_AUDIT_ENERGY = "audit_energy"
SERVICES = (
    SERVICE_RUN_ALL, SERVICE_AUDIT_CONFIGURATION, SERVICE_BUILD_REGISTRY,
    SERVICE_ANALYZE_USAGE, SERVICE_ANALYZE_DEPENDENCIES, SERVICE_AUDIT_ALARM,
    SERVICE_AUDIT_ENERGY,
)

REPORT_CONFIGURATION = "configuration"
REPORT_REGISTRY = "registry"
REPORT_USAGE = "usage"
REPORT_DEPENDENCIES = "dependencies"
REPORT_ALARM = "alarm"
REPORT_ENERGY = "energy"
