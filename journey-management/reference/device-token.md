---
title: Device Token
order: 90
---

A **Device Token** is a push-notification (Firebase Cloud Messaging) registration of one user's browser or phone. Tokens are normally created through the `register_device_token` API, not by hand.

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| User | `user` | Link | Yes | Link to User. Shown in list view. |
| Token | `token` | Data | Yes | Unique. |
| Device Type | `device_type` | Select | No | Options: Web, Android, iOS. Default: `Web`. Shown in list view. |
| Is Active | `is_active` | Check | No | Default: `1`. |
| Last Used | `last_used` | Datetime | No | Read-only (set by the system). |

## Naming and document type

Random hash name. Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Validation.** `validate` throws `Token cannot be empty`, `Token appears to be invalid (too short)` (fewer than 20 characters), `User is required` and `Cannot register tokens for Guest user`.
- Created by `api.push.register_device_token`; deactivated (not deleted) by `unregister_device_token`.

## Related pages

- [Reference index](./README.md)
- [Notifications](../administration/notifications.md)
- [API reference](../developer/api-reference.md)
