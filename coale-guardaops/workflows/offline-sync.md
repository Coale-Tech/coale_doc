---
title: Mobile offline sync
order: 120
---

The Android app queues actions it cannot send, and a background worker sends them in order when connectivity returns. The server processes each action, reports a result per action and logs it in the **Offline Sync Log**.

## Goal

Understand how queued actions are stored, retried and logged, and how to read the log.

## Prerequisites

- The Android app registered as a [Mobile Device](../reference/mobile-device.md) (registered by `register_device`).
- The device signed in; the sync worker uses the stored API key.

## How it works (phone)

1. Check-in, check-out, incident, SOS and approve-replacement actions are stored in the phone's encrypted local database table `offline_actions` with the payload, timestamp, GPS and a priority (SOS first).
2. A WorkManager job, **OfflineSyncWorker**, runs periodically every 15 minutes when the network is connected and also right after connectivity is restored. It sends all pending actions in one call.
3. Failed actions are retried up to five times with exponential backoff (starting at 30 s); then they are marked `failed` locally.
4. Separately **TemplateSyncWorker** refreshes face templates every 6 hours.
5. The roster is cached on the phone for display.

## What the server does

`coale_guardaops.api.sync.sync_offline_actions(actions)` receives a JSON list, each with `action`, `payload`, `timestamp`, `gps`, `device_id`. For each item:

| Action | Handler |
|---|---|
| `check_in` | `Guard Deployment.check_in` |
| `check_out` | `Guard Deployment.check_out` |
| `occurrence` | `report_occurrence` |
| `sos` | `send_sos` |
| `approve_replacement` | `approve_replacement` |

A duplicate entry returns status `conflict` with `Duplicate entry`; any other error returns `failed` with the message; success returns `synced`. For each item an **Offline Sync Log** (`OSL-YYYY-#####`) is written with device, action type, status, queued-at, synced-at and the payload JSON.

![Offline Sync Log form](../images/offline-sync-log-01-form.png)

![Sync log list](../images/offline-sync-log-02-list.png)

Field details: [Offline Sync Log](../reference/offline-sync-log.md). Devices appear in Desk under **Biometrics & Devices**; the web app has **Sync** and **Devices** admin screens (`/guardaops/sync`, `/guardaops/devices`).

## Verify

1. The Offline Sync Log lists the device, action and status `Synced`.
2. The deployment shows the check-in time recorded by the phone's queue (the status, hours and attendance fill as for an online check-in).

## Common errors

| Status | Meaning | Fix |
|---|---|---|
| `Failed` | The action raised an error, for example geofence or wrong status | Read the error in the log; correct and redo manually |
| `Conflict` | Duplicate | Nothing to do |
| Stuck `Pending` | Device never connected, or the worker stopped | Open the app online, use the force sync in the web app Config screen |

> **Unverified in the source:** the web app and Android app only read the log; some verified gaps (queue writes, template storage) are listed in [Troubleshooting, known issues](../administration/troubleshooting.md#known-issues).
