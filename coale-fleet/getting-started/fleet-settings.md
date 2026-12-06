---
title: Fleet Settings
order: 23
---

Fleet Settings is the single configuration document for Coale Fleet. It holds the Ruptela telematics connection, the fuel variance thresholds, reminder look-ahead periods, tyre and maintenance reference values, cost benchmarks, mobile login protection and audit logging switches. Open it from the awesome bar (`Fleet Settings`) or from the SPA **Settings** page.

- DocType: `Fleet Settings` (module Telematics), single (one record per site).
- Track changes: yes.
- Linked DocTypes: Department.

![Fleet Settings: telematics connection, actions and sync options](../images/fleet-settings-01-form-a.png)

## Who can change it

System Manager has full access; Fleet Manager can read and write. The calls behind the **Test Connection** and **Sync** buttons require System Manager or Fleet Manager.

## How settings are read

Scheduled jobs and controllers read the saved Fleet Settings document, and the configuration helpers keep a copy in the cache for up to an hour; saving the document clears that copy. A change therefore applies to the next run.

The defaults listed in the field table are stored when the document is saved. **After installation, open Fleet Settings once and save it** so that every default (login protection, audit logging, request retries and timeout, tread and reminder values) is stored. Until then those fields read as 0 or unchecked.

Saving Fleet Settings validates the telematics section:

| Condition | Message |
|---|---|
| Integration enabled with no API key | `Ruptela API Key is required when integration is enabled` |
| Sync Interval below 5 | `Sync interval must be at least 5 minutes` |
| Track History Retention below 1 | `Track history retention must be at least 1 day` |

When **Log Configuration Changes** is on, each save writes a [Fleet Audit Log](../reference/fleet-audit-log.md) entry listing the changed fields.

## Sections

### Telematics connection and actions

Tick **Enable Telematics Integration**, enter the **Ruptela API URL** and **Ruptela API Key**, and save. The buttons then become available:

| Button | What it does | Notes |
|---|---|---|
| Test Connection | Calls the Ruptela objects endpoint with the stored key and reports `Connection successful. Found N objects.` or the error | Enable the integration and save first |
| Sync Vehicles & Drivers | Creates or updates Telematics Device, Vehicle, Driver and Employee records from every Ruptela object; sets Last Full Sync | Asks for confirmation |
| Sync Drivers | Creates or updates Driver and Employee records from Ruptela drivers | Asks for confirmation |
| Sync Trips | Imports Ruptela trips now | Shown when Sync Trips is on |
| Sync Geozones | Imports Ruptela geozones into Fleet Location now | Shown when Sync Geozones is on |
| Link Events to Trips | Back-fills the Trip link on existing Telematics Events and Track Points by vehicle and time overlap | |

See [Ruptela Telematics](../workflows/ruptela-telematics.md) for what each synchronised object becomes.

![Fleet Settings: API client, company, security and fuel reconciliation](../images/fleet-settings-01-form-b.png)

### Fuel reconciliation

The three percentage fields classify each daily reconciliation: variance up to the **Default Variance Threshold** is OK, above it is Warning, above the **Critical Threshold** is Critical. A warehouse can override the default threshold. See [Daily Fuel Reconciliation](../workflows/daily-fuel-reconciliation.md).

### Company, security and audit

**Custom Company Abbreviation** changes the suffix used for warehouse and account names. The **Login** fields protect the mobile login: after the configured number of failed attempts from one address, the address is blocked for the configured number of minutes. The audit switches decide which events are written to the [Fleet Audit Log](../reference/fleet-audit-log.md).

![Fleet Settings: tyre and document alert thresholds, cost configuration, telematics reference](../images/fleet-settings-01-form-c.png)

### Alert thresholds and costs

**Document Expiry Reminder** and **Maintenance Due Reminder** set the look-ahead of the daily jobs in [Scheduled Jobs](../administration/scheduled-jobs.md). The **Cost Configuration** section selects the HRMS department whose salary cost is allocated to vehicles as maintenance labour, the allocation method, and the cost-per-kilometre benchmark used by [Vehicle Cost Summary](../reference/vehicle-cost-summary.md).

![Fleet Settings: fuel management, maintenance, tyre management, safety and geofence reference values](../images/fleet-settings-01-form-d.png)

### Reference values

The fuel management, maintenance, tyre management, safety, geofence and notification fields at the end of the form hold organisation-wide reference values (service intervals, tread depths, speed limit, g-force thresholds and similar). They are kept with the settings so that reports and the SPA can show them. The field table below states for each one whether any automated check reads it.

![Fleet Settings: notification recipients](../images/fleet-settings-01-form-e.png)

## Field reference

Fields in form order. "Default" is the value applied when the document is first saved.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Enable Telematics Integration | `enabled` | Check |  | Master switch for the Ruptela telematics integration. When off, every Ruptela sync job and the manual sync and test buttons return without contacting Ruptela. Saving with this on requires the API key: `Ruptela API Key is required when integration is enabled`. Also on the SPA Settings page. Default `0`. |
| Enable Automatic Position Sync | `enable_automatic_sync` | Check |  | When off, the 15-minute position sync and the 30-minute driver assignation sync skip their run; the manual buttons still work. Default `0`. Shown when `enabled`. |
| **Ruptela API Configuration** | | Section | | |
| Ruptela API URL | `ruptela_api_url` | Data |  | Base URL of the Ruptela fleet API. Used by Test Connection and every sync call. Falls back to `https://api.fm-track.com` when empty. Default `https://api.fm-track.com`. |
| Ruptela API Key | `ruptela_api_key` | Password |  | API key from your Ruptela account. Stored encrypted and shown masked; sent as the `api_key` request parameter. Only System Manager and Fleet Manager can run the calls that use it. |
| Sync Interval (Minutes) | `sync_interval_minutes` | Int |  | Must be at least 5: `Sync interval must be at least 5 minutes`. The position sync itself runs on the fixed 15-minute schedule in `hooks.py`; changing this number does not change that schedule. Default `15`. |
| Last Full Sync | `last_full_sync` | Datetime |  | Set to the current time by the **Sync Vehicles & Drivers** button (`sync_ruptela_objects`). Read-only. |
| **Actions** | | Section | | |
| Test Connection | `test_connection` | Button |  | Calls `/objects` on the configured Ruptela URL with the stored key and reports `Connection successful. Found N objects.` or the error returned (authentication, timeout, network). Requires the integration to be enabled; the form asks you to enable it first. Shown when `enabled`. |
| Sync Vehicles & Drivers | `sync_now` | Button |  | Fetches every Ruptela object and creates or updates Telematics Device, Vehicle, Driver and Employee records. Asks for confirmation. Sets Last Full Sync. Shown when `enabled`. |
| Sync Drivers | `sync_drivers` | Button |  | Fetches Ruptela drivers and creates or updates Driver and Employee records. Asks for confirmation. Shown when `enabled`. |
| Sync Trips | `sync_trips_btn` | Button |  | Runs the Ruptela trip import immediately instead of waiting for the daily job. Shown when the integration and Sync Trips are on. Shown when `eval:doc.enabled && doc.sync_trips`. |
| Sync Geozones | `sync_geozones_btn` | Button |  | Runs the geozone import immediately; geozones become Fleet Location records. Shown when the integration and Sync Geozones are on. Shown when `eval:doc.enabled && doc.sync_geozones`. |
| Link Events to Trips | `link_events_to_trips_btn` | Button |  | Back-fills the Trip link on existing Telematics Events and Track Points by matching vehicle and time overlap. Shown when `enabled`. |
| **Sync Options** | | Section | | |
| Sync Vehicles from Ruptela | `sync_vehicles` | Check |  | Import and update Telematics Device records from Ruptela objects. When off, the vehicle/object sync reports `Vehicle sync is disabled`. Default `1`. |
| Sync Track History | `sync_track_history` | Check |  | Stores historical GPS points as Telematics Track Point records. They are removed after Track History Retention (Days). Default `0`. |
| Sync Events | `sync_events` | Check |  | Imports driving events (speeding, harsh braking and so on) as Telematics Event records during the position sync. Default `1`. |
| Sync Fuel Events | `sync_fuel_events` | Check |  | Imports fuel refill and drain events (hourly job). Default `1`. |
| Sync Trips | `sync_trips` | Check |  | Imports Ruptela trips (daily job) as Trip records. Default `1`. |
| Sync Geozones | `sync_geozones` | Check |  | Imports geozone definitions (daily job) into Fleet Location. Default `1`. |
| Sync Ecodriving Scores | `sync_ecodriving` | Check |  | Imports ecodriving scores for drivers (daily job). Default `1`. |
| Sync Driver Assignations | `sync_driver_assignations` | Check |  | Keeps driver-to-vehicle assignment in step with Ruptela (30-minute job). Default `1`. |
| Track History Retention (Days) | `track_history_days` | Int |  | Retention for Telematics Track Point. The daily cleanup deletes points older than this many days. Must be at least 1: `Track history retention must be at least 1 day`. Shown when Sync Track History is on. Default `7`. Shown when `sync_track_history`. |
| Auto-Create Vehicles & Drivers | `auto_create_vehicles` | Check |  | When on, the Ruptela trip import may create new Trip records for trips it has not seen. When off, existing trips are updated and no new ones are created. Default `1`. |
| **API Configuration** | | Section | | |
| API Retry Max Attempts | `api_retry_max_attempts` | Int |  | Retries for a failed Ruptela request (default 3). Read by the telematics API client. Default `3`. |
| API Retry Backoff (seconds) | `api_retry_backoff_seconds` | Int |  | Base wait in seconds between retries; the wait grows exponentially (default 2). Read by the telematics API client. Default `2`. |
| API Request Timeout (seconds) | `api_request_timeout_seconds` | Int |  | Timeout for each Ruptela request in seconds (default 30). Read by the telematics API client. Default `30`. |
| API Rate Limit (per minute) | `api_rate_limit_per_minute` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `60`. |
| **Company Configuration** | | Section | | |
| Custom Company Abbreviation | `custom_company_abbreviation` | Data |  | Overrides `Company.abbr` when the app builds names such as `Fuel - <abbr>` and `<plate> Fuel Tank - <abbr>`. Leave empty to use the company abbreviation. |
| Default Fuel Warehouse Name | `default_fuel_warehouse_name` | Data |  | Reference value. No scheduled job, controller or report reads this field in this release. The parent warehouse name is always `Fuel - <abbreviation>`. Read-only. Shown when `eval:doc.custom_company_abbreviation`. |
| Default Fuel Expense Account | `default_fuel_expense_account` | Data |  | Reference value. No scheduled job, controller or report reads this field in this release. The expense account name is always `Trip Fuel - <abbreviation>`. Read-only. Shown when `eval:doc.custom_company_abbreviation`. |
| **Security & Audit** | | Section | | |
| Login Max Attempts | `login_max_attempts` | Int |  | Failed mobile logins from one address before it is blocked (default 5). Used by the mobile login endpoint. Default `5`. |
| Login Block Duration (minutes) | `login_block_minutes` | Int |  | How long the address stays blocked (default 30). While blocked the mobile login returns `Too many failed attempts. Please try again later.` Default `30`. |
| Login Attempt Window (minutes) | `login_window_minutes` | Int |  | Period in which failed attempts are counted (default 15). Default `15`. |
| Enable Audit Logging | `enable_audit_logging` | Check |  | Master switch for Fleet Audit Log entries. Default `1`. |
| Audit Log Retention (days) | `audit_log_retention_days` | Int |  | Retention in days read by the audit cleanup routine `coale_fleet.utils.audit.cleanup_old_audit_logs`. The routine is not on the default scheduler, so entries are kept until it is run. Default `90`. |
| Log Warehouse Creation | `log_warehouse_creation` | Check |  | Writes a Fleet Audit Log entry when a vehicle fuel tank warehouse is created. Default `1`. |
| Log Configuration Changes | `log_configuration_changes` | Check |  | Writes a Fleet Audit Log entry listing the changed fields each time Fleet Settings is saved. Default `1`. |
| Log API Errors | `log_api_errors` | Check |  | Writes a Fleet Audit Log entry for Ruptela API errors. Default `1`. |
| **Fuel Reconciliation Settings** | | Section | | |
| Enable Daily Reconciliation | `enable_daily_reconciliation` | Check |  | Shown on the SPA Settings page. The Desk Daily Fuel Reconciliation form does not check it. Default `1`. |
| Default Variance Threshold (%) | `default_variance_threshold_percent` | Float |  | Variance at or below this percentage gets status `OK`. A warehouse can override it with its own variance threshold. Used by [Daily Fuel Reconciliation](../reference/daily-fuel-reconciliation.md). Default `0.5`. |
| Warning Threshold (%) | `warning_threshold_percent` | Float |  | Reference for the warning band. In the reconciliation controller a variance above the default threshold is `Warning` up to the critical threshold. Default `1.0`. |
| Critical Threshold (%) | `critical_threshold_percent` | Float |  | Variance above this percentage gets status `Critical`. Default `2.0`. |
| Require Variance Explanation | `require_variance_explanation` | Check |  | When on, a reconciliation with status `Warning` or `Critical` cannot be saved without a Variance Explanation: `Variance Explanation is required when variance status is {0}`. Default `1`. |
| **Tyre Alert Thresholds** | | Section | | |
| Low Tread Buffer (mm) | `low_tread_buffer_mm` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. The daily tyre check warns when the tread is within 2 mm of the tyre's own minimum tread depth. Default `2`. |
| Rotation Due Alert (km) | `rotation_due_km` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. The daily rotation check warns within 500 km of the vehicle's Next Tyre Rotation (km). Default `500`. |
| Inspection Due (days) | `inspection_due_days` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `30`. |
| **Document Alert Thresholds** | | Section | | |
| Document Expiry Reminder (days) | `document_expiry_reminder_days` | Int |  | Look-ahead for the daily expiry check: driver licences, driver certifications and vehicle insurance expiring within this many days produce a notification (default 30). Default `30`. |
| Maintenance Due Reminder (days) | `maintenance_due_reminder_days` | Int |  | Look-ahead for the daily check on a vehicle's Next Service Date (default 7). The odometer check warns within 500 km of the next service odometer. Default `7`. |
| **Cost Configuration** | | Section | | |
| Maintenance Department | `maintenance_department` | Link |  | HRMS department whose employees' salary cost is apportioned to vehicles as maintenance labour in Vehicle Cost Summary. Links to Department. |
| Maintenance Cost Allocation Method | `maintenance_cost_allocation` | Select |  | How that department's cost is split across vehicles: `Equal per vehicle`, `Per KM` or `Per work orders completed`. Options: (blank), `Equal per vehicle`, `Per KM`, `Per work orders completed`. Default `Equal per vehicle`. |
| Benchmark Cost Per KM | `benchmark_cost_per_km` | Currency |  | Target cost per kilometre. Vehicle Cost Summary compares each vehicle against it for the efficiency rating, and the SPA vehicle pages show it. Default `2.0`. |
| Cost Variance Threshold % | `cost_variance_threshold_percent` | Float |  | Percentage above the benchmark considered over target. Read by the SPA vehicle pages. Default `20`. |
| **Telematics Integration** | | Section | | |
| Ruptela Account ID | `ruptela_account_id` | Data |  | Reference value. No scheduled job, controller or report reads this field in this release. |
| Telematics Sync Interval (minutes) | `telematics_sync_interval` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `5`. |
| **Fuel Management** | | Section | | |
| Fuel Warning Threshold (%) | `fuel_warning_threshold` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Fuel variance bands are the Fuel Reconciliation Settings above. Default `5`. |
| Fuel Critical Threshold (%) | `fuel_critical_threshold` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `10`. |
| Auto-reconcile Fuel | `auto_reconcile_fuel` | Check |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `0`. |
| Fuel Reconciliation Frequency | `fuel_reconciliation_frequency` | Select |  | Reference value. No scheduled job, controller or report reads this field in this release. Options: (blank), `daily`, `weekly`, `monthly`. Default `daily`. Shown when `auto_reconcile_fuel`. |
| **Fuel Consumption Alerts** | | Section | | |
| High Fuel Consumption Alert (L/100km) | `high_fuel_consumption_alert` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `15`. |
| Low Fuel Alert Level (L) | `low_fuel_alert_level` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `20`. |
| **Maintenance Settings** | | Section | | |
| Maintenance Reminder Days Before Due | `maintenance_reminder_days` | Int |  | Shown on the SPA Settings page. The scheduled maintenance check uses Maintenance Due Reminder (days) in Document Alert Thresholds. Default `7`. |
| Overdue Escalation (days) | `overdue_escalation_days` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `3`. |
| Maintenance Email Notifications | `maintenance_email_notifications` | Check |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `1`. |
| Oil Change Interval (km) | `oil_change_interval` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `10000`. |
| Tire Rotation Interval (km) | `tire_rotation_interval` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `15000`. |
| Major Service Interval (km) | `major_service_interval` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `50000`. |
| Inspection Interval (days) | `inspection_interval_days` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `30`. |
| **Tyre Management** | | Section | | |
| Minimum Tread Depth (mm) | `min_tread_depth` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Each [Tyre](../reference/tyre.md) carries its own minimum tread depth. Default `3`. |
| Warning Tread Depth (mm) | `warning_tread_depth` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `4`. |
| Tyre Rotation Interval (km) | `tyre_rotation_interval` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `10000`. |
| Max Tyre Age (months) | `max_tyre_age_months` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `60`. |
| **Safety Thresholds** | | Section | | |
| Speed Limit (km/h) | `speed_limit` | Int |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `120`. |
| Harsh Braking Threshold (g) | `harsh_braking_threshold` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `0.4`. |
| Harsh Acceleration Threshold (g) | `harsh_acceleration_threshold` | Float |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `0.3`. |
| **Geofence Alerts** | | Section | | |
| Geofence Entry Alerts | `geofence_entry_alerts` | Check |  | Reference value. No scheduled job, controller or report reads this field in this release. Entry and exit alerts are controlled per [Fleet Location](../reference/fleet-location.md). Default `1`. |
| Geofence Exit Alerts | `geofence_exit_alerts` | Check |  | Reference value. No scheduled job, controller or report reads this field in this release. Default `1`. |
| **Notifications** | | Section | | |
| Alert Email Recipients | `alert_email_recipients` | Small Text |  | Reference value. No scheduled job, controller or report reads this field in this release. Alerts go to users with the Fleet Manager or System Manager role as in-app notifications. |

## Related

- [Installation](installation.md), [First-Run Checklist](first-run-checklist.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
- [Fleet Audit Log](../reference/fleet-audit-log.md)
