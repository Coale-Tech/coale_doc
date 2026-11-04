---
title: Offline Sync Log
order: 230
---

An **Offline Sync Log** is written for each action that a phone queued while offline and later replayed against the server. It lets an administrator see what was queued, when, whether it synced, and the original payload.

![Offline Sync Log form](../images/offline-sync-log-01-form.png)

![Offline Sync Log list view](../images/offline-sync-log-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `OSL-.YYYY.-.#####`. |
| **Device** | `device` | Link | Yes | [Mobile Device](mobile-device.md) the action came from. |
| **Action Type** | `action_type` | Select | Yes | Kind of action: `check_in`, `check_out`, `occurrence`, `sos`, `approve_replacement`. Options: `check_in`, `check_out`, `occurrence`, `sos`, `approve_replacement`. |
| **Status** | `status` | Select |  | `Pending`, `Synced`, `Failed`, `Conflict`. The sync API writes `Synced`, `Failed` or `Conflict`; `Pending` is the default for manual records. Options: `Pending`, `Synced`, `Failed`, `Conflict`. Default `Pending`. |
| **Queued At** | `queued_at` | Datetime | Yes | When the action was queued on the phone (the action's timestamp, or now when missing). |
| **Synced At** | `synced_at` | Datetime |  | When the server processed it. |
| **Payload** | `payload` | JSON | Yes | The original action payload as JSON. |

Sections on the form, in order: **Payload**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `OSL-.YYYY.-.#####` (for example `OSL-2026-00001`). Submittable: no. Track changes: on. Default sort: `queued_at` DESC.

Naming-series DocType. Links to [Mobile Device](mobile-device.md).

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes |  | Yes |
| GuardForce Ops Manager | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

No controller logic. Records are created by `api.sync.sync_offline_actions(actions)` (whitelisted), one per action, only when the action carries a `device_id` of an existing [Mobile Device](mobile-device.md):
- `check_in`: calls `Guard Deployment.check_in`; if the deployment is already `Checked-In` or `Checked-Out` it returns `already_checked_in` and logs `Synced`.
- `check_out`: calls `Guard Deployment.check_out`.
- `occurrence`: calls `report_occurrence`; `sos`: calls `send_sos`; `approve_replacement`: calls `approve_replacement`.
- Any other type fails with `Unknown action type: {0}`.

A `frappe.DuplicateEntryError` is logged as `Conflict` (result error `Duplicate entry`); any other exception is logged as `Failed` with the error message in the API response (the log row stores only the payload, not the error). The whole call commits at the end. The API does not check that the deployment belongs to the caller, unlike the online `check_in`.

## Related pages

- [Mobile Device](mobile-device.md)
- [Offline sync](../workflows/offline-sync.md)
- [API reference](../administration/api-reference.md)
