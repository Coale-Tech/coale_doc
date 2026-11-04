---
title: K9 Security Audit Log
order: 270
---

Read-only log of security-relevant events written by the API security layer (`security.py::log_security_event`): dashboard access, permission denials and similar.

**Module:** K9 Management. **Kind:** standard document.

![K9 Security Audit Log list view](../images/k9-security-audit-log-01-list.png)

![K9 Security Audit Log form](../images/k9-security-audit-log-02-form.png)

## Naming

Autoincrement integer.

Title field: `event_type`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Event Type** | `event_type` | Select | v |  | `rate_limit_exceeded`, `authentication_failed`, `guest_access_denied`, `mobile_auth_failed`, `validation_failed`, `emergency_card_access`, `permission_denied`, `suspicious_activity`, `dashboard_access`, `unit_readiness_access`, `feeding_log_created`, `deployment_started`, `deployment_ended`, `k9_access_denied`, `permission_check_error`, `emergency_card_medical_access` |  |
| **User** | `user` | Link | v |  | -> User |  |
| **IP Address** | `ip_address` | Data | v |  |  |  |
| **Timestamp** | `timestamp` | Datetime | v |  |  |  |
| **Status** | `status` | Select |  | Success | `Success`, `Failed`, `Warning` |  |

### Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Details** | `details` | Code |  |  | `JSON` | Read-only. |

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| K9 Auditor | v |  |  |  | v | v | v | v |  |
| K9 System Manager | v |  |  | v | v | v | v | v | v |
| System Manager | v | v | v | v | v | v | v | v |  |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `user`

## Behaviour

- Created programmatically with `ignore_permissions=True`; nobody edits it. `before_save()` fills `timestamp` with the current time if empty.
- Naming: autoincrement (integer names). The sandbox shows names `1` to `10`.
- Event types observed in the sandbox: `dashboard_access`, `unit_readiness_access`, `emergency_card_access`. `details` stores JSON.

## Related pages

- [Security logging](../administration/logs.md)
- [Developer: security layer](../developer/hooks-and-configuration.md)
- [Reference index](README.md)
