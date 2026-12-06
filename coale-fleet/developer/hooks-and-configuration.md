---
title: Hooks and Configuration
order: 72
---

Everything Coale Fleet registers with Frappe is declared in `coale_fleet/hooks.py`. This page lists it and the three places where behaviour is configured: Fleet Settings, site configuration and fixtures.

## Document events

| DocType | Events | Handler purpose |
|---|---|---|
| Vehicle | `validate`, `on_update`, `after_insert` | Only trucks keep a default trailer; Vehicle and Asset links stay in step; the fuel tank warehouse `<plate> Fuel Tank - <abbr>` is created (not for trailers) |
| Asset | `on_update`, `after_insert` | Writes the Asset back to the linked Vehicle |
| Asset Maintenance | `before_save` | Fills the vehicle from the asset |
| Trip | `on_submit`, `on_cancel` | Hook functions exist for extension and are empty; the work is done in the controller (vehicle and trailer status, Vehicle Log) |
| Fuel Entry | `on_submit`, `on_cancel` | Controller creates or cancels the Stock Entry and updates the trip cost |
| Fleet Work Order | `on_submit`, `on_cancel` | Hook functions exist for extension; they are empty in this release |

## Scheduler events

| Frequency | Jobs |
|---|---|
| Every 15 minutes | `sync_ruptela_data` |
| Every 30 minutes | `sync_driver_assignations` |
| Hourly | `sync_vehicles_from_ruptela`, `sync_fuel_events_from_ruptela`, `run_fleet_alert_checks` |
| Daily | `check_document_expiry`, `check_maintenance_due`, `check_license_expiry`, `update_vehicle_locations`, `check_tyre_alerts`, `cleanup_old_track_points`, `update_driver_behavior_stats`, `sync_trips_from_ruptela`, `sync_ecodriving_data`, `sync_geozones_from_ruptela`, `cleanup_mobile_sessions`, `process_mobile_sync_queue`, `generate_daily_driver_behavior_logs`, `check_driver_performance_decline`, `check_and_award_badges`, `generate_daily_cost_summaries` |
| Weekly | `generate_fleet_reports` |
| Monthly | `generate_monthly_driver_performance_report` |

What each job does is described in [Scheduled Jobs](../administration/scheduled-jobs.md).

## Other hooks

| Hook | Value |
|---|---|
| `required_apps` | `frappe`, `erpnext` (HRMS is optional; Driver-to-Employee links use the Employee DocType of HRMS or ERPNext) |
| `before_request` | `coale_fleet.api.permission.guard_api` |
| `website_route_rules` | `/coale-fleet` and `/coale-fleet/<path>` to the SPA host page |
| `before_uninstall` | Removes the module's Custom Fields |
| `fixtures` | Custom Fields, Roles, Item Group `Fuel`, Fleet Document Types, Tyre Positions, Vehicle Tyre Configurations, Truck Inspections Templates, mobile DocTypes (see [Installation](../getting-started/installation.md)) |

## Configuration sources

| Source | Holds | Read by |
|---|---|---|
| **Fleet Settings** (single DocType) | Ruptela connection, sync switches, thresholds, audit and mobile security settings | `utils/fleet_config.py` (`get_fleet_settings_cached`, one-hour cache cleared on save) |
| **Site configuration** (`site_config.json`) | Optional SPA preferences (for example `google_maps_api_key`, `tracking_interval`, `speed_limit_warning`, `idle_time_threshold`, `maintenance_reminder_days`) | `fuel_reconciliation_api.get_settings` and `save_settings` for the SPA Settings page |
| **Company** | Default cash account, default currency, abbreviation | Trip journal, tank warehouses |
| **Trip Expense Type** | Expense account per category | Trip journal |

Defaults for the settings fields are declared in the DocType JSON and are stored when Fleet Settings is first saved; see [Fleet Settings](../getting-started/fleet-settings.md).

## Reading settings in code

```python
from coale_fleet.utils.fleet_config import get_fleet_settings_cached

settings = get_fleet_settings_cached()
if settings.get("enabled"):
    ...
```

Use the cached accessor in request paths; read the document directly only when you need the value immediately after saving it.
