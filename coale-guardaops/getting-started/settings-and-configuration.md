---
title: Settings and configuration
order: 20
---

Coale GuardaOps has **no settings DocType**. Its behaviour is configured in five places: the site configuration file, master data (Client Site, Guard Post, Shift Type), the Desk and OS-level scheduler, fixed constants in code, and a small number of mobile-app settings. This page lists every one of them so you know what can and cannot be changed without editing code.

## 1. Site configuration (`site_config.json`)

| Key | Used by | Effect | Default |
|---|---|---|---|
| `deepl_api_key` | `coale_guardaops.utils.deepl.call_deepl` | API key for the free DeepL endpoint (`https://api-free.deepl.com/v2/translate`). Without it every automatic translation fails and writes a [Translation Failure Log](../reference/translation-failure-log.md). | Not set |

Set it with `bench --site <site> set-config deepl_api_key <key>`. Details in [Translation and languages](../administration/translation.md).

## 2. Master data that controls behaviour

These are the fields users actually "configure". Each is documented on its reference page.

| Where | Field | Controls |
|---|---|---|
| [Client Site](../reference/client-site.md) | **Latitude**, **Longitude**, **Geofence Radius (meters)** (default 200) | Distance check at check-in. No coordinates means no check. See [Check-in and check-out](../workflows/check-in-and-check-out.md). |
| Client Site | **Client Notification Level** (`All`, `High and Critical`, `Critical Only`, `None`; default `None`) | Whether and when the client's contacts are e-mailed about an occurrence. See [Incidents](../workflows/incidents-and-sla-notifications.md). |
| Client Site | **SLA Response Time (minutes)**, **SLA Document** | Stored and shown on the phone's site screen. The server does not enforce them. |
| Client Site | **Contract End Date** | Computes **Contract Status**: `Expired` when past, `Expiring` within 90 days, otherwise `Active`. |
| Client Site | **Supervisor PIN** (Password) | Verified server-side when a guard uses the supervisor override at face verification. |
| [Site Contact](../reference/site-contact.md) | **Receives Notifications** (default on), **Email**, **Phone** | Recipients of occurrence e-mails; the first contact's phone receives the SOS SMS. |
| [Guard Post](../reference/guard-post.md) | **Required Headcount** (default 1), **Billing Type**, **Standard Rate**, **Negotiated Rate**, **Overtime Rate**, **Is Armed** | The daily coverage job compares deployments to the headcount; billing rate lookup uses negotiated rate if set, otherwise standard rate. |
| Shift Type (stock HRMS) | **Start Time**, **End Time** | The no-show job (start time + 30 minutes) and contracted hours (end minus start, past midnight handled). |
| Employee | **User ID**, **GW Number**, **Guard Rank** | Links the login to the guard; the mobile API resolves the current Employee from **User ID** only. |
| [Guard Kit](../reference/guard-kit.md) | Items and **Company** | Template for kit issue and the Employee hook. |

## 3. Scheduler

The six jobs run from `scheduler_events` in `hooks.py`. There is no UI to change their timing; to change it you edit the hook or use Frappe's Scheduled Job Type list for the hourly and daily jobs. Cron entries are fixed:

| Job | Schedule |
|---|---|
| `coale_guardaops.tasks.detect_no_shows` | `*/15 * * * *` |
| `coale_guardaops.tasks.compute_daily_coverage` | `0 6 * * *` |
| `coale_guardaops.tasks.auto_escalate_occurrences` | hourly |
| `coale_guardaops.utils.translation.retry_failed_translations` | hourly |
| `coale_guardaops.tasks.flag_overdue_action_items` | daily |
| `coale_guardaops.api.retention.run_data_retention` | daily |

See [Scheduled jobs](../administration/scheduled-jobs.md).

## 4. Values fixed in code

These have no setting; changing them means changing the source. The numbers are the ones read in the code.

| Value | Where | Number |
|---|---|---|
| No-show grace period | `tasks.detect_no_shows` | 30 minutes after shift start |
| Default geofence radius | Client Site field default and `GuardDeployment.validate_geofence` fallback | 200 m |
| Contract "Expiring" window | `ClientSite.compute_contract_status` | 90 days |
| Escalation thresholds | `tasks.auto_escalate_occurrences` | Critical after 4 h (level below 2); High after 24 h (level below 1); any severity after 48 h (level below 2) |
| Face verification retention | `api.retention` | Verification logs 12 months, failure snapshots 30 days |
| Face match threshold on the phone | `FaceVerifyActivity` | 0.75 cosine similarity, 3 attempts |
| Phone session length | `SessionManager` | 8 hours |
| Offline sync cadence on the phone | `OfflineSyncWorker`, `TemplateSyncWorker` | every 15 minutes and every 6 hours |
| Translation retries | `utils.translation` | 3 retries |

## 5. Mobile app configuration

The Android app asks the user for the site address on first launch and stores it. Build-time values (`API_BASE_URL`, `SITE_NAME`) and an `environments.json` file (dev, staging, prod) are in the project. See [Mobile app administration](../administration/mobile-app-administration.md).

## Settings referenced by code but not present

Two settings DocTypes are queried by code, yet neither exists in the app's DocType folders:

- **GuardForce Settings** is read by `check_app_update` (fields `latest_app_version` and `app_download_url`). The method first tests that the DocType exists; when it does not, or no version is stored, it answers `update_available: false`, so the phone never offers an update.
- The web app's **Configuration** screen (`/guardaops/config`, Admin section) runs a `get_list` on a settings DocType by name, asking for the fields `confidence_threshold`, `enrollment_expiry_days`, `default_geofence_radius`, `push_notifications` and `app_version`. When the call fails the screen catches the error and shows hard-coded defaults (threshold 0.85, expiry 365 days, radius 200 m). The screen is read-only and its values do not drive any server or phone behaviour.

> **Unverified:** neither DocType appeared on the reference site. Treat the Configuration screen as informational. Both are listed in [Troubleshooting](../administration/troubleshooting.md#known-issues).

## Where configuration lives in Desk

![Workspace shortcuts to master data](../images/desk-workspace-01-guardforce-operations.png)

Master data is reached from the workspace sections **Scheduling**, **Sites & Teams**, **Incidents**, **Assets & Kits** and **Biometrics & Devices**.
