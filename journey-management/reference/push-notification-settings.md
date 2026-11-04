---
title: Push Notification Settings
order: 180
---

**Push Notification Settings** is a single DocType that switches Firebase Cloud Messaging push notifications on or off, stores the Firebase credentials and chooses which events send a push.

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Enable Push Notifications | `enable_push_notifications` | Check | No | Default: `0`. |

### Firebase Configuration

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Firebase Project ID | `firebase_project_id` | Data | No | Shown when `eval:doc.enable_push_notifications`. |
| Firebase Server Key | `firebase_server_key` | Password | No | Shown when `eval:doc.enable_push_notifications`. |
| Firebase Sender ID | `firebase_sender_id` | Data | No | Shown when `eval:doc.enable_push_notifications`. |

### Notification Preferences

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Notify on Check-in Reminder | `notify_on_checkin_reminder` | Check | No | Default: `1`. |
| Notify on SOS Alert | `notify_on_sos_alert` | Check | No | Default: `1`. |
| Notify on Geofence Breach | `notify_on_geofence_breach` | Check | No | Default: `1`. |
| Notify on Incident | `notify_on_incident` | Check | No | Default: `1`. |
| Notify on Journey Status Change | `notify_on_journey_status_change` | Check | No | Default: `1`. |

## Naming and document type

Single DocType (one record, no naming). Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TRM Manager | 0 | Yes | Yes | - | - | - | - | - | Yes | Yes | Yes | - | - |
| System Manager | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Validation.** When enabled, `Firebase Project ID is required when push notifications are enabled.` and `Firebase Server Key is required when push notifications are enabled.`
- The five `notify_on_*` ticks are read by `utils.push_utils.send_alert_push`. That function is defined but is not called from any other module in the app, so ticking them has no effect today; see [Notifications](../administration/notifications.md).

## Related pages

- [Reference index](./README.md)
- [Settings](../getting-started/settings.md)
- [Notifications](../administration/notifications.md)
