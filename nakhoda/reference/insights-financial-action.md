---
title: Insights Financial Action
order: 200
---

An **Insights Financial Action** is a follow-up task raised from an insight or alert: what to do, for which department, how urgent, who owns it and by when. The controller stamps who resolved it and when. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing actions survive the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `FINACT-.YYYY.-.#####`. |
| Title | `title` | Data | Yes | Short name of the action. Shown in the list. |
| Department | `department` | Select | Yes | `Financial`, `Sales`, `Customer`, `Operations`, `Risk`, `HR` or `Manufacturing`. Indexed, shown in the list and a standard filter. |
| Priority | `priority` | Select | | `Low`, `Medium`, `High` or `Urgent`. Default `Medium`. Shown in the list and a standard filter. |
| Status | `status` | Select | | `Open`, `In Progress`, `Resolved` or `Dismissed`. Default `Open`. Indexed, shown in the list and a standard filter. |
| Description | `description` | Small Text | | What needs to be done. |
| Source Alert | `source_alert` | Data | | Read-only. The alert message the action was created from, if any. |
| Assigned To | `assigned_to` | Link (User) | | Owner of the action. Shown in the list. |
| Due Date | `due_date` | Date | | Shown in the list. |
| Resolved On | `resolved_on` | Datetime | | Read-only. Set by the controller. |
| Resolved By | `resolved_by` | Link (User) | | Read-only. Set by the controller. |

## Naming and type

- DocType: `Insights Financial Action`, module Nakhoda, standard (not submittable).
- Naming: by naming series, `FINACT-.YYYY.-.#####`.
- Track changes: yes, so each status change is in the document's version history.
- Linked DocTypes: `User` through `assigned_to` and `resolved_by`. `source_alert` is plain text, not a link to [AI Insight Alert](ai-insight-alert.md).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | Yes | Yes | | Email, Export, Report, Share |
| Insights Admin | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |
| Insights User | Yes | Yes | Yes | | Email, Export, Report, Share |
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`validate` runs on every save and keeps the two read-only fields consistent with `status`:

- When `status` is `Resolved` or `Dismissed`: `resolved_on` is set to now if empty, and `resolved_by` to the session user if empty. Values already present are kept.
- For any other status, both fields are cleared. Moving a resolved action back to `Open` or `In Progress` (for example because the fix did not hold) therefore erases who resolved it and when; the version history keeps the old values.

There are no other validations and no user-visible error messages.

## Who creates the records

Nothing in the app creates this DocType and the SPA does not reference it. Records are created from the Desk list or through the resource API by the roles above. `source_alert` is read-only on the form, so it can only be filled by an API or import that sets it.

## Related pages

- [AI Insight Alert](ai-insight-alert.md)
- [Reference overview](README.md)
