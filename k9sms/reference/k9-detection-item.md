---
title: K9 Detection Item
order: 40
---

Child table of [K9 Deployment](k9-deployment.md): one row per scent detection (type, time, result).

**Module:** K9 Operations. **Kind:** child table.

![K9 Detection Item detections](../images/k9-deployment-03-detections.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Type** | `item_type` | Select | v |  | `Narcotic`, `Explosive`, `Currency`, `Firearm`, `Contraband`, `Article`, `Other` | List view. |
| **Description** | `item_description` | Data | v |  |  | List view. |
| **Quantity** | `quantity` | Data |  |  |  | List view. |
| **Est. Value** | `estimated_value` | Currency |  |  |  |  |
| **Location Found** | `location_found` | Data |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Deployment](k9-deployment.md).

## Behaviour

- No controller logic.

## Related pages

- [K9 Deployment](k9-deployment.md)
- [Reference index](README.md)
