---
title: K9 Training Program Session
order: 390
---

Child table of [K9 Training Program Template](k9-training-program-template.md): one planned session (week, day, subject, methodology, minutes, equipment, scents).

**Module:** K9 Training. **Kind:** child table.

![K9 Training Program Session program sessions](../images/k9-training-program-template-03-program-sessions.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

Title field: `session_subject`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Week** | `week_number` | Int | v |  |  | List view. |
| **Day** | `day_number` | Select | v | Day 1 | `Day 1`, `Day 2`, `Day 3`, `Day 4`, `Day 5`, `Day 6`, `REST` | List view. |
| **Session Subject** | `session_subject` | Data | v |  |  | List view. |
| **Methodology** | `methodology` | Text |  |  |  |  |
| **Duration (minutes)** | `duration_minutes` | Int |  | 60 |  | List view. |
| **Equipment Required** | `equipment_required` | Table |  |  | -> K9 Equipment Item |  |
| **Scent Types** | `scent_types` | Table |  |  | -> K9 Scent Detection Item |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Training Program Template](k9-training-program-template.md).

## Linked DocTypes

- [K9 Equipment Item](k9-equipment-item.md): via `equipment_required (table)`
- [K9 Scent Detection Item](k9-scent-detection-item.md): via `scent_types (table)`

## Behaviour

- No controller logic. The template's form script maintains the subject on `session_subject` change.

## Related pages

- [K9 Training Program Template](k9-training-program-template.md)
- [K9 Equipment Item](k9-equipment-item.md)
- [K9 Scent Detection Item](k9-scent-detection-item.md)
- [Reference index](README.md)
