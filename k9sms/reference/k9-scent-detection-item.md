---
title: K9 Scent Detection Item
order: 250
---

Child table used by [K9 Training Program Session](k9-training-program-session.md) and [K9 Monthly Training Record](k9-monthly-training-record.md): scent type with detection and false alert counts.

**Module:** K9 Training. **Kind:** child table.

![K9 Scent Detection Item scent detection summary](../images/k9-monthly-training-record-04-scent-detection-summary.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

Title field: `scent_type`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Scent Type** | `scent_type` | Link | v |  | -> K9 Scent Type | List view. |
| **Detections** | `detection_count` | Int |  | 0 |  | List view. |
| **False Alerts** | `false_alerts` | Int |  | 0 |  | List view. |
| **Notes** | `notes` | Text |  |  |  |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Monthly Training Record](k9-monthly-training-record.md), [K9 Training Program Session](k9-training-program-session.md).

## Linked DocTypes

- [K9 Scent Type](k9-scent-type.md): via `scent_type`

## Behaviour

- No controller logic. The monthly record's form script totals `detection_count` and `false_alerts`.

## Related pages

- [K9 Scent Type](k9-scent-type.md)
- [Reference index](README.md)
