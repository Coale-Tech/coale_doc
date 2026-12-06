---
title: Mobile app and offline sync
order: 440
---

Understand how a mobile client signs in to Coale Fleet, pulls master data, sends trips and syncs after being offline, and what the server stores about it.

## What exists on the server

| Part | Purpose |
|---|---|
| Mobile API (`coale_fleet.fleet_management.api.mobile_api`) | Eleven endpoints for sign-in, sync and trips; see the table below |
| [Mobile Session](../reference/mobile-session.md) | Record of a client sign-in |
| [Mobile Sync Queue](../reference/mobile-sync-queue.md) | Changes waiting to be applied |
| [Mobile Sync Log](../reference/mobile-sync-log.md) | Audit trail of sync events |
| Daily jobs `cleanup_mobile_sessions` and `process_mobile_sync_queue` | Clean-up and queue processing; see [Scheduled jobs](../administration/scheduled-jobs.md) |
| `mobile_app_config.json` in the app folder | A client configuration specification |

The web app described in [Web app guide](spa-guide.md) has no service worker, local storage or offline queue code.

## Endpoints

Every endpoint catches errors and returns `{"success": false, "message": ..., "error": ...}` instead of an HTTP error. Paths start with `/api/method/coale_fleet.fleet_management.api.mobile_api.`.

| Endpoint | Guest | What it does |
|---|---|---|
| `mobile_login` | Yes | Signs in with user and password; returns the user, roles and the mobile permission flags |
| `mobile_logout` | No | Ends the login session |
| `sync_master_data` | No | Returns vehicles, drivers and, for managers, locations and fuel stations |
| `sync_trips` | No | Returns trips for the user |
| `sync_telematics_data` | No | Returns telematics data |
| `create_trip_mobile` | No | Creates a trip |
| `update_trip_status_mobile` | No | Changes a trip's status |
| `upload_trip_attachment_mobile` | No | Attaches a file to a trip |
| `get_mobile_dashboard` | No | Returns `user_info`, `summary`, `recent_activity` and `alerts` |
| `log_mobile_sync_event` | No | Writes a Mobile Sync Log entry |
| `check_mobile_app_version` | Yes | Compares the client version with the server |

### Sign in

`mobile_login` counts unsuccessful sign-in attempts per IP address. With the limits in [Fleet Settings](../getting-started/fleet-settings.md) set, an address that exceeds them gets `Too many failed attempts. Please try again later.` with `error: "ip_blocked"`. A wrong password returns `{"success": false, "message": "Invalid credentials", "error": "invalid_credentials", ...}`.

### Permission flags

| Role | Flags |
|---|---|
| Fleet Manager, System Manager | All `can_*` flags |
| Driver | `can_view_trips`, `can_view_drivers`, `can_sync_data`, `can_upload_attachments` |

A Driver calling `create_trip_mobile` gets `Insufficient permissions to create trips`. A Fleet Manager gets `{"success": true, "message": "Trip created successfully", "trip_id": ..., "trip_name": ...}`.

## Client configuration values

`mobile_app_config.json` is a specification for the client, not code the server runs. It names `conflict_resolution: server_wins`, a sync interval of 300000 ms and a maximum offline period of 7 days. The server enforces none of these values.

> **Unverified:** no mobile client was available, so offline storage, the sync interval, conflict handling and background tracking were not observed. Several endpoints also returned server-side messages on the documentation site (for example unknown column messages from `sync_trips` and `sync_telematics_data`, and `Sync ID is required` from `log_mobile_sync_event`); check [Troubleshooting](../administration/troubleshooting.md) before relying on them.

## Server-side cleanup

`cleanup_mobile_sessions` deletes sync logs older than 30 days, sessions inactive for 7 days or past expiry, and queue entries with the status `completed` or `failed` older than 14 days. `process_mobile_sync_queue` takes up to 100 pending queue entries per run, oldest first.

## See also

- [Mobile Session](../reference/mobile-session.md), [Mobile Sync Queue](../reference/mobile-sync-queue.md), [Mobile Sync Log](../reference/mobile-sync-log.md)
- [API reference](../administration/api-reference.md)
- [Web app on phones and tablets](mobile-spa.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
