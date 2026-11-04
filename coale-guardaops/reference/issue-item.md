---
title: Issue Item
order: 180
---

**Issue Item** is the child table of [Guard Asset Issue](guard-asset-issue.md) (field `items`): one issued item with quantity, serial number, condition and the date it came back.

![Items grid on a Guard Asset Issue](../images/issue-item-01-items-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Item** | `item` | Link | Yes | ERPNext **Item**. |
| **Item Name** | `item_name` | Data |  | Name for display. Read-only. Fetched from `item.item_name`. |
| **Serial No** | `serial_no` | Data |  | Free-text serial number (a Data field; it is not linked to a Serial No record). |
| **Quantity** | `quantity` | Int |  | Quantity issued. Default 1. Default `1`. |
| **Condition** | `condition` | Select |  | `New`, `Good`, `Worn`, `Damaged`. Default `New`. Options: `New`, `Good`, `Worn`, `Damaged`. Default `New`. |
| **Return Date** | `return_date` | Date |  | Date the item was returned. Filling it moves the parent's status towards `Returned`. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`, editable grid) of [Guard Asset Issue](guard-asset-issue.md). Links to the stock **Item**.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller. The parent counts rows that have a **Return Date** to derive its status. Issuing and returning do not create Stock Entries: stock is not decremented or restored by this DocType.

## Related pages

- [Guard Asset Issue](guard-asset-issue.md)
- [Guard Kit](guard-kit.md)
