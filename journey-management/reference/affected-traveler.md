---
title: Affected Traveler
order: 30
---

Child table of [Incident Report](./incident-report.md) (`affected_travelers`). Each row names a Contact affected by the incident and the injury status.

## Screenshots

![Affected Traveler grid](../images/affected-traveler-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contact | `contact` | Link | Yes | Link to Contact. Shown in list view. |
| Injury Status | `injury_status` | Select | No | Options: Uninjured, Minor, Serious, Critical; the first (empty) option is blank. Shown in list view. |
| Medical Attention Required | `medical_attention_required` | Check | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
