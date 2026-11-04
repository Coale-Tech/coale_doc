---
title: Mobile Device
order: 220
---

A **Mobile Device** is a registered Android phone running the GuardaOps app. It carries the push token, the assigned site and the app and OS versions, and is the anchor for [Offline Sync Log](offline-sync-log.md) and [Face Verification Log](face-verification-log.md) entries.

![Mobile Device form](../images/mobile-device-01-form.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Device ID** | `device_id` | Data | Yes | Android device id. The DocType is named from it, so the id is unique. Unique. |
| **Employee** | `employee` | Link |  | Guard using the device. Re-set to the calling employee every time the device registers. |
| **Employee Name** | `employee_name` | Data |  | Name for display. Read-only. Fetched from `employee.employee_name`. |
| **Assigned Site** | `assigned_site` | Link |  | Site the device is used at. |
| **FCM Token** | `fcm_token` | Small Text |  | Firebase Cloud Messaging token for push notifications. |
| **Platform** | `platform` | Data |  | Free text, for example `Android`. |
| **OS Version** | `os_version` | Data |  | OS version reported by the app. |
| **App Version** | `app_version` | Data |  | App version reported by the app. |
| **Last Seen** | `last_seen` | Datetime |  | Time of the last registration or sync call. |

Sections on the form, in order: **Technical Details**.

## Naming, type and linked DocTypes

Named by the value of the `device_id` field (`autoname = field:device_id`); that value must therefore be unique. Submittable: no. Track changes: on. Default sort: `last_seen` DESC.

Named by `device_id`. Links to [Client Site](client-site.md) and the stock **Employee**. Referenced by [Offline Sync Log](offline-sync-log.md) (`device`) and [Face Verification Log](face-verification-log.md) (`device`).

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

No controller class logic. Records are created and updated by `api.device.register_device(device_id, fcm_token, site, platform, os_version, app_version, employee)` (whitelisted): the `employee` argument is ignored and the Employee linked to the session user is used (`No Employee record linked to your user account` when none); an existing device gets only the supplied values and `last_seen = now`.

`send_push_notification(recipients, title, body, data)` looks up the FCM tokens of the recipients and only **writes a log line**: the source marks the actual FCM call as a TODO, so no push notification is sent. It returns the number of devices found.

Separately, the guest-callable `check_app_update(current_version)` returns `update_available`, the latest version and a download URL; it reads the `GuardForce Settings` DocType when that is installed (it is not installed in the sandbox) and otherwise falls back to a hard-coded APK path. See [API reference](../administration/api-reference.md).

## Related pages

- [Offline Sync Log](offline-sync-log.md)
- [Face Verification Log](face-verification-log.md)
- [Guard Face Enrollment](guard-face-enrollment.md)
