---
title: Mobile Session
order: 430
---

A Mobile Session records one sign-in of a driver or supervisor on a phone or tablet: who, which device, from which address, when it was last active and when it expires.

![Mobile Session form: user, device, activity times, expiry and sync status](../images/mobile-session-01-form.png)

- DocType: `Mobile Session` (module Fleet Management), standard.
- Naming: `field:session_id`.
- Title field: `session_id`.
- Track changes: yes.
- Linked DocTypes: User.

The document name is the **Session ID**, a 32-character token. Fleet Manager and System Manager can read sessions; nobody can create them from the Desk, because the DocType is read-only for every role.

## Controller behaviour

| Event | What happens |
|---|---|
| Validate | If **Expires At** is empty it is set to 24 hours from now. If **Session ID** is empty a 32-character random id is generated, but the document is named from that field before validation runs, so a new session must be inserted with its Session ID already filled |
| Before save | **Login Time** and **Last Activity** default to the current time |
| On update | For an active session **Last Activity** is set to the current time on the in-memory document; the value is not written back unless another save follows |

## How sessions are created and removed

- **Creation.** The bundled mobile API (`mobile_login` and the other endpoints in the [API reference](../administration/api-reference.md)) does not insert Mobile Session records. The records on the documentation site were inserted directly. A mobile client that manages its own sessions can create them through the REST API with a user that has write permission, which the standard roles do not have.
- **Removal.** The daily job `cleanup_mobile_sessions` deletes sessions whose **Last Activity** is older than 7 days or whose **Expires At** has passed. The same job removes old [Mobile Sync Log](mobile-sync-log.md) and [Mobile Sync Queue](mobile-sync-queue.md) rows. See [Scheduled jobs](../administration/scheduled-jobs.md).
- **Sign-out.** `mobile_logout` acts on the Frappe login session, not on Mobile Session records. On the documentation site it returned `{"success": false, "message": "Logout failed", "error": "'Session' object has no attribute 'delete'"}`, and a Mobile Session row stays until the cleanup job removes it.

> **Unverified:** a real phone or the mobile client was not available on the documentation site. Sessions created by a client, and the effect of `sync_status` changes from a device, were not observed.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Session ID | `session_id` | Data | Yes | Unique session token and the document name. Unique. |
| User | `user` | Link | Yes | User the session belongs to. Links to User. |
| Device ID | `device_id` | Data | Yes | Identifier of the phone or tablet. |
| Device Info | `device_info` | Text |  | Free-text description of the device (model, operating system). |
| Login Time | `login_time` | Datetime | Yes | When the session started. Defaults to the time of the first save. Default `Now`. |
| Last Activity | `last_activity` | Datetime |  | Last time the session was used. The daily cleanup deletes sessions idle for more than 7 days. Default `Now`. |
| Expires At | `expires_at` | Datetime | Yes | Session expiry. The daily cleanup deletes sessions whose expiry has passed. |
| Is Active | `is_active` | Check |  | Ticked while the session is usable. Default `1`. |
| IP Address | `ip_address` | Data |  | IP address recorded for the session. |
| User Agent | `user_agent` | Text |  | Browser or app user agent string. |
| App Version | `app_version` | Data |  | Version of the mobile client. |
| Sync Status | `sync_status` | Select |  | State of the session's current synchronisation. Options: `idle`, `syncing`, `error`. Default `idle`. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |
| System Manager | Yes |  |  |  |  |  | Yes | Yes |

## See also

- [Mobile app and offline sync](../workflows/mobile-offline-sync.md)
- [SPA on phones and tablets](../workflows/mobile-spa.md)
- [Mobile Sync Queue](mobile-sync-queue.md) and [Mobile Sync Log](mobile-sync-log.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md) for the mobile permission flags
