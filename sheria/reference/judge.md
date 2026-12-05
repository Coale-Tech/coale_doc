---
title: Judge
order: 70
---

A **Judge** record lets cases and hearings name the presiding officer. Judges are linked on a [Case Hearing](case-hearing.md) and in the **Judge Table** of a [Legal Case](legal-case.md). The e-filing import creates a Judge for any judge name in the portal data that does not yet exist.

![Judge form](../images/judge-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Judge Name | `judge_name` | Data | Yes |  |
| Court | `court` | Link |  | Links to `Court`. |
| Designation | `designation` | Data |  |  |
| Email Address | `email_address` | Data |  | Format: Email. |
| Contact Number | `contact_number` | Data |  | Format: Phone. |

## Naming and type

- DocType: `Judge` (module Legal Practice), standard.
- Naming: `field:judge_name`.
- Linked DocTypes: `Court`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
