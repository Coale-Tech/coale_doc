---
title: Traveler Language
order: 260
---

Child table of [Traveler Profile](./traveler-profile.md) (`languages_spoken`). Each row is one language and the proficiency of the traveller.

## Screenshots

![Traveler Language grid](../images/traveler-language-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Language | `language` | Data | Yes | Shown in list view. |
| Proficiency | `proficiency` | Select | Yes | Options: Basic, Conversational, Fluent, Native. Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
