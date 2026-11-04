---
title: K9 Medication Item
order: 190
---

Child table row on [K9 Medical Record](k9-medical-record.md) describing one medication prescribed during the visit.

**Module:** K9 Health. **Kind:** child table.

![K9 Medication Item medications](../images/k9-medical-record-03-medications.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Medication** | `medication` | Link | v |  | -> Item | List view. |
| **Dosage** | `dosage` | Data |  |  |  | List view. |
| **Frequency** | `frequency` | Data |  |  |  |  |
| **Duration** | `duration` | Data |  |  |  |  |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Medical Record](k9-medical-record.md).

## Linked DocTypes

- `Item` (stock Frappe/ERPNext DocType): via `medication`

## Behaviour

- No controller logic.

## Related pages

- [K9 Medical Record](k9-medical-record.md)
- [Reference index](README.md)
