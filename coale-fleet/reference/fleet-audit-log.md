---
title: Fleet Audit Log
order: 41
---

Fleet Audit Log is an append-only record of security and configuration events in Coale Fleet: who changed Fleet Settings, which fuel tank warehouses were created for vehicles, which mobile logins succeeded, failed or were blocked, and errors returned by the Ruptela API. It is read-only for Fleet Manager and is managed by System Manager.

- DocType: `Fleet Audit Log` (module Fleet Management), standard.
- Title field: `event_type`.
- Linked DocTypes: DocType, User.

![Fleet Audit Log list with one row per event](../images/fleet-audit-log-01-list.png)

## Event types

| Event Type | Written when | Controlled by |
|---|---|---|
| Warehouse Creation | A fuel tank warehouse is created for a vehicle | Enable Audit Logging and Log Warehouse Creation |
| Configuration Change | [Fleet Settings](../getting-started/fleet-settings.md) is saved with at least one changed field. The entry lists each field with its old and new value | Enable Audit Logging and Log Configuration Changes |
| API Error | A Ruptela API request returns an error. Request data is stored with passwords, tokens and keys replaced by `***REDACTED***` | Enable Audit Logging and Log API Errors |
| Security: login_success, login_failed, login_attempt_blocked, login_blocked | The mobile login endpoint authenticates, rejects or blocks an address | Always written |

The switches are in Fleet Settings under **Security & Audit**.

![A Configuration Change entry showing the changed field, old value and new value](../images/fleet-audit-log-02-form.png)

## Naming

Entries are named `FLT-<YYYYMMDD>-<HHMMSS>-<EVENT TYPE>`, where the event type is upper-cased with spaces replaced by underscores and cut to 20 characters, for example `FLT-20261205-212104-CONFIGURATION_CHANGE`.

## Retention

**Audit Log Retention (days)** in Fleet Settings (default 90) is the age used by `coale_fleet.utils.audit.cleanup_old_audit_logs`, which deletes entries older than that. Run it from a scheduled job of your own if you want automatic purging.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Event Details** | | Section | | |
| Event Type | `event_type` | Data | Yes | What happened: `Warehouse Creation`, `Configuration Change`, `API Error` or `Security: <event>` (for example `Security: login_failed`). Also the title of the entry. Read-only. Shown in list view. |
| Event Date | `event_date` | Datetime |  | Time of the event; set to now on save when empty. Default `now`. Read-only. Shown in list view. |
| **Document Reference** | | Section | | |
| Document Type | `document_type` | Link |  | DocType of the record the event is about (for example Warehouse or Fleet Settings). Links to DocType. Read-only. |
| Document Name | `document_name` | Data |  | Name of that record (for an API error, the endpoint). Read-only. |
| Reference DocType | `reference_doctype` | Link |  | DocType of a related record (for a warehouse creation, Vehicle). Links to DocType. Read-only. |
| Reference Name | `reference_name` | Data |  | Name of the related record (the vehicle). Read-only. |
| **Event Data** | | Section | | |
| Event Details | `event_details` | Code |  | JSON payload: for configuration changes the list of changed fields with old and new values; for security events the severity and details; for API errors the endpoint, message, status code and request data with passwords, tokens and keys replaced by `***REDACTED***`. Read-only. |
| **User Information** | | Section | | |
| User | `user` | Link | Yes | User who triggered the event (Guest for failed logins). Links to User. Default `Administrator`. Read-only. Shown in list view. |
| IP Address | `ip_address` | Data |  | Client address when the event came from a web request. Read-only. |
| User Agent | `user_agent` | Text |  | Browser or client string, when recorded. Read-only. |
| **Metadata** | | Section | | |
| Created Via | `created_via` | Data |  | Source of the entry, when recorded. Read-only. |
| Related To | `related_to` | Data |  | Free-text pointer to a related item, when recorded. Read-only. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |

## Related

- [Roles and Permissions](../getting-started/roles-and-permissions.md)
- [Logs](../administration/logs.md)
