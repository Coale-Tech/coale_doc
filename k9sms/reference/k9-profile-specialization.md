---
title: K9 Profile Specialization
order: 230
---

Child table of [K9 Profile](k9-profile.md): the specializations a K9 is trained in with proficiency level and certification flag.

**Module:** K9 Management. **Kind:** child table.

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Specialization** | `specialization` | Link | v |  | -> K9 Specialization | List view. |
| **Proficiency Level** | `proficiency_level` | Select |  |  | `Beginner`, `Intermediate`, `Advanced`, `Expert` | List view. |
| **Certified** | `certified` | Check |  |  |  | List view. |
| **Certification Date** | `certification_date` | Date |  |  |  |  |
| **Certification Expiry** | `certification_expiry` | Date |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Profile](k9-profile.md).

## Linked DocTypes

- [K9 Specialization](k9-specialization.md): via `specialization`

## Behaviour

- No controller logic.

## Related pages

- [K9 Profile](k9-profile.md)
- [K9 Specialization](k9-specialization.md)
- [Reference index](README.md)
