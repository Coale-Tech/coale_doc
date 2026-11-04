---
title: Guard Asset Issue
order: 170
---

A **Guard Asset Issue** records the equipment handed to one guard (uniform, radio, boots), which items came back and in what condition. The count of pending issues is shown as a number card on the GuardForce Operations workspace.

![Guard Asset Issue form](../images/guard-asset-issue-01-form.png)

![Guard Asset Issue list view](../images/guard-asset-issue-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `KIT-.YYYY.-.#####`. |
| **Employee** | `employee` | Link | Yes | Guard who receives the equipment. |
| **Employee Name** | `employee_name` | Data |  | The title of the record. Read-only. Fetched from `employee.employee_name`. |
| **Company** | `company` | Link |  | Optional company; fetched from the employee's company. Fetched from `employee.company`. |
| **Guard Kit** | `kit` | Link |  | Optional kit template. Use the form action that runs `populate_from_kit` to load its items. |
| **Issue Date** | `issue_date` | Date | Yes | Date of issue; defaults to today. Default `Today`. |
| **Expected Return Date** | `expected_return_date` | Date |  | Date by which the equipment is due back. Informational. |
| **Status** | `status` | Select |  | `Issued`, `Partially Returned`, `Returned`, `Written Off`. Recomputed on every save from the item return dates (see Behaviour); `Written Off` is set by hand and is overwritten if every item has a return date. Options: `Issued`, `Partially Returned`, `Returned`, `Written Off`. Default `Issued`. |
| **Items** | `items` | Table |  | Issued items with condition and return date. See [Issue Item](issue-item.md). |

Sections on the form, in order: **Items**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `KIT-.YYYY.-.#####` (for example `KIT-2026-00001`). Submittable: no. Track changes: on. Title field: `employee_name`. Default sort: `issue_date` DESC.

Child table: [Issue Item](issue-item.md) (`items`). Links to the stock **Employee** and **Company** and to [Guard Kit](guard-kit.md). The grid is editable.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes |  |
| GuardForce Site Supervisor | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Guard | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Status on save** (`validate` calls `update_status_from_items`). With no item rows nothing changes. Otherwise, with *r* items that have a **Return Date** out of *n*: `r = n` gives `Returned`; `0 < r < n` gives `Partially Returned`; `r = 0` leaves the current status alone (so a status of `Returned` is not reset to `Issued` if the return dates are cleared).

**Loading a kit** (`populate_from_kit`, whitelisted). Throws `Select a Guard Kit first` without a kit. Otherwise it clears the items table and adds one row per kit item with `item`, `item_name`, `quantity` and condition `New`. The method is not wired to a button in the DocType's JavaScript (the folder has no `.js`), so it has to be called from a Client Script or the API.

**Number card.** The **Pending Asset Issues** card on the workspace counts Guard Asset Issue records with `docstatus = 0`. Because the DocType is not submittable, every record has `docstatus = 0`, so the card counts all issues regardless of status.

## Related pages

- [Issue Item](issue-item.md)
- [Guard Kit](guard-kit.md)
- [Uniform and asset issue](../workflows/uniform-and-asset-issue.md)
- [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md)
