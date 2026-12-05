---
title: Parent Login Log
order: 420
---

A **Parent Login Log** is an audit row written automatically each time a user who owns one or more Guardian records signs in. It answers "when did this parent last use the portal, and from where". Nobody can create, edit or delete these rows by hand. See [Parent portal and consent](../workflows/parent-portal-and-consent.md).

![Parent Login Log list showing guardian, user and login time of recent guardian sign-ins](../images/parent-login-log-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Guardian | `guardian` | Link → Guardian |  | The Guardian record owned by the user. Read-only. List column. |
| User | `user` | Link → User |  | The user who signed in. Read-only. List column. |
| Logged In At | `logged_in_at` | Datetime |  | Server time of the sign-in. Read-only. List column. |
| Ip | `ip` | Data |  | The request IP address seen by the server (behind a proxy this is the address Frappe resolves for the request). Read-only. |

## Naming and type

Named by random hash. Not submittable. Sorted by creation. Changes are tracked.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes |  |  |  | Report, Export |
| Bursar | Yes |  |  |  | Report, Export |
| Head Teacher | Yes |  |  |  | Report, Export |

No role can create, write or delete. Guardians cannot see their own log.

## How rows are written

`hooks.py` registers `on_session_creation = ["frappe_education_kenya.parent_ops.on_session_creation"]`. Frappe runs it after every successful interactive login (desk or portal). The hook looks up every Guardian belonging to the user (`get_guardians_for_user`: Guardians whose **User** is the user, then Guardians with no user whose **Email Address** matches the user's e-mail) and inserts one log row per Guardian with the time and IP address. A user who is not a guardian produces no row; a user linked to two Guardian records produces two rows per login.

## Controller behaviour

- `validate` refuses any save that is not a new record inserted by the login hook: `Login records are written only by the authenticated session hook.` (also for System Manager and with `ignore_permissions`).
- `on_trash` always refuses: `Login audit records cannot be deleted.`

There is no automatic clean-up of old rows. To keep the table small, archive or purge it at database level under your data-retention policy.

## Related pages

- [Parent portal and consent](../workflows/parent-portal-and-consent.md)
- [Guardian Consent](guardian-consent.md)
