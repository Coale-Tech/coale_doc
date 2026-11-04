---
title: K9 Monthly Training Day
order: 200
---

Child table of [K9 Monthly Training Record](k9-monthly-training-record.md): one row per calendar day with trained flag and minutes.

**Module:** K9 Training. **Kind:** child table.

![K9 Monthly Training Day daily records](../images/k9-monthly-training-record-03-daily-records.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

Title field: `day_number`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Day** | `day_number` | Int | v |  |  | Read-only, list view. |
| **Trained** | `trained` | Check |  |  |  | List view. |
| **Duration (minutes)** | `duration_minutes` | Int |  | 0 |  | List view. |
| **Activities** | `activities` | Text |  |  |  |  |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Monthly Training Record](k9-monthly-training-record.md).

## Behaviour

- No controller logic. The parent's form script recalculates totals when `trained` or `duration_minutes` changes.

## Related pages

- [K9 Monthly Training Record](k9-monthly-training-record.md)
- [Reference index](README.md)
