---
title: Scheduled jobs
order: 400
---

Coale Fleet runs 23 scheduled jobs for imports, expiry reminders, maintenance and tyre checks, alerts, driver scoring and clean-up; this page lists each with its schedule, what it does, the settings that drive it and how to run it by hand.

## Where the jobs are defined

The jobs are declared in `scheduler_events` in the app's `hooks.py` and show in the Desk under **Scheduled Job Type** (23 rows whose method starts with `coale_fleet`). They run only while the site's scheduler is enabled and a worker is running. Notifications created by the jobs are Notification Logs of type Alert for every user with the [Fleet Manager](../getting-started/roles-and-permissions.md) role.

## Schedule overview

| Schedule | Jobs |
|---|---|
| Every 15 minutes | `sync_ruptela_data` |
| Every 30 minutes | `sync_driver_assignations` |
| Hourly | `sync_vehicles_from_ruptela`, `sync_fuel_events_from_ruptela`, `tasks.run_fleet_alert_checks` |
| Daily | `tasks.check_document_expiry`, `check_maintenance_due`, `check_license_expiry`, `update_vehicle_locations`, `check_tyre_alerts`, `cleanup_old_track_points`, `monitoring_api.update_driver_behavior_stats`, `sync_ecodriving_data`, `sync_geozones_from_ruptela`, `mobile_api.cleanup_mobile_sessions`, `mobile_api.process_mobile_sync_queue`, `driver_behavior_analytics.generate_daily_driver_behavior_logs`, `driver_performance_alerts.check_driver_performance_decline`, `badge_engine.check_and_award_badges`, `fleet_cost_analytics.generate_daily_cost_summaries` |
| Weekly | `tasks.generate_fleet_reports` |
| Monthly | `driver_performance_reports.generate_monthly_driver_performance_report` |

## Telematics jobs

The Ruptela jobs run only when **Enable Telematics Integration** is on in [Fleet Settings](../getting-started/fleet-settings.md); the 15-minute and 30-minute jobs also need **Enable Automatic Position Sync**. Each import also has its own **Sync ...** option. Details are in [Ruptela telematics](../workflows/ruptela-telematics.md).

| Job | What it does |
|---|---|
| `sync_ruptela_data` | Updates positions on devices and vehicles, then imports events when **Sync Events** is on |
| `sync_driver_assignations` | Sets or clears the current driver on a device and the current vehicle on a driver |
| `sync_vehicles_from_ruptela` | Creates and updates devices, vehicles and drivers from Ruptela objects |
| `sync_fuel_events_from_ruptela` | Creates `Fuel Fill` and `Fuel Drain` [Telematics Events](../reference/telematics-event.md) for the last 7 days |
| `sync_ecodriving_data` | Updates driver ecodriving scores from the last 30 days |
| `sync_geozones_from_ruptela` | Creates and updates Fleet Locations from geozones |
| `cleanup_old_track_points` | Deletes [track points](../reference/telematics-track-point.md) older than **Track History Retention (Days)** |
| `update_driver_behavior_stats` | Recomputes each active driver's 30-day event counts and behavior score |
| `update_vehicle_locations` | Registered for position updates; it makes no changes of its own. Positions are written by `sync_ruptela_data` |

## Document and maintenance jobs

| Job | What it does | Driving setting |
|---|---|---|
| `check_document_expiry` | Runs the licence, certification and insurance expiry checks and the document alert checks. Drivers whose licence expired are set to Suspended, their primary and current vehicle are cleared, and a notification and an Error Log entry titled `Driver Auto-Suspended` are created | **Document Expiry Reminder** (default 30 days) |
| `check_license_expiry` | Licence reminders; it is also called inside `check_document_expiry`, so the reminder runs twice a day | same |
| `check_maintenance_due` | Notifies when `Vehicle.next_service_date` is within the reminder window, or when the last odometer is within 500 of `next_service_odometer` | **Maintenance Due Reminder** (default 7 days) |
| `check_tyre_alerts` | Tyres in service at or within 2 mm of the minimum tread depth; rotation due within 500 km; submitted retreads Sent or In Process past `expected_return_date` | Tyre fields on each [Tyre](../reference/tyre.md) |

## Alerts, scoring and cost jobs

| Job | What it does |
|---|---|
| `run_fleet_alert_checks` | Calls `alerts_api.run_alert_checks`: overdue trips (Warning under 2 hours, Critical beyond), fuel variance on trips completed in the last hour, and vehicles with `last_fuel_level` below 20 (at most one alert per vehicle per 4 hours). It skips a check when an Open or Acknowledged alert of that type already exists. Messages: `Trip X is N.N hours overdue`, `Fuel variance of NL detected on trip X`, `Vehicle P has low fuel level (N L remaining)`. See [Fleet Alert](../reference/fleet-alert.md) |
| `generate_daily_driver_behavior_logs` | Creates Daily [Driver Behavior Logs](../reference/driver-behavior-log.md) for yesterday |
| `check_driver_performance_decline` | Looks at logs of the last 7 days (at least 2 per driver) and creates a `Performance Decline` alert for a score drop above 10, a score more than 15 below the fleet average, 3 or more consecutive declines or a grade drop; at most one open alert per driver per 48 hours |
| `check_and_award_badges` | Awards safety, efficiency, streak, milestone and improvement [badges](../reference/driver-badge.md) to active drivers from their latest log |
| `generate_daily_cost_summaries` | Creates one-day [Vehicle Cost Summary](../reference/vehicle-cost-summary.md) records for non-inactive vehicles that have none |
| `generate_fleet_reports` (weekly) | Writes a summary line (trips, distance, fuel, expenses, fuel entries, work orders for the previous week) to the `coale_fleet` application log; it creates no document |
| `generate_monthly_driver_performance_report` (monthly) | For drivers with a Monthly behavior log dated exactly one month ago, creates or updates a draft [Driver Performance Review](../reference/driver-performance-review.md). Its description mentions a PDF and an email; neither is produced |

## Mobile clean-up jobs

`cleanup_mobile_sessions` and `process_mobile_sync_queue` run daily. See [Mobile Session](../reference/mobile-session.md), [Mobile Sync Queue](../reference/mobile-sync-queue.md) and [Mobile Sync Log](../reference/mobile-sync-log.md).

## Run a job by hand

1. In the Desk open **Scheduled Job Type**, choose the job and press **Execute** (System Manager), or
2. Run it in a console: `bench --site <site> console`, then call it, for example `frappe.get_attr("coale_fleet.tasks.check_maintenance_due")()`.
3. For the Ruptela imports, prefer the buttons in Fleet Settings; they call the same methods and report a summary.

Whitelisted jobs can also be started through the API; see the [API reference](api-reference.md). Check **Error Log** and the [logs guide](logs.md) after a run.

> **Unverified:** the scheduler was paused on the documentation site, so none of the jobs ran on their schedule there. Ruptela jobs were run once through a local stand-in for the API. The remaining behaviour comes from the job code.

## See also

- [Troubleshooting](troubleshooting.md)
- [Fleet Settings](../getting-started/fleet-settings.md)
- [Ruptela telematics](../workflows/ruptela-telematics.md)
- [Hooks and configuration](../developer/hooks-and-configuration.md)
