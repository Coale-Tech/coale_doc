---
title: Attendance Fee Rate
order: 50
---

An **Attendance Fee Rate** holds the fee paid to an advocate for attending one hearing type. It is read when an [Attendance Fee Note](attendance-fee-note.md) is saved and again on approval.

![Attendance Fee Rate form](../images/attendance-fee-rate-01-form.png)

Create one record per hearing type (Mention, Full Hearing, Ruling, Directions, Settlement Conference). Changing a rate affects only notes saved or approved afterwards.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Hearing Type | `hearing_type` | Select | Yes | Options: `Mention`, `Full Hearing`, `Ruling`, `Directions`, `Settlement Conference`. Unique. |
| Fee per Attendance | `amount` | Currency | Yes |  |

## Naming and type

- DocType: `Attendance Fee Rate` (module Legal Practice), standard.
- Naming: `field:hearing_type`.
- Linked DocTypes: none.
- Track changes: no.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |

## See also

[Attendance fee notes](../workflows/attendance-fee-notes.md)
