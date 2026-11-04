---
title: Guard kit and asset issue
order: 100
---

A **Guard Kit** is the standard set of uniform and equipment items a guard receives. A **Guard Asset Issue** records which items were handed to which guard, and their return. The app tracks status from the return dates.

## Goal

Define a kit, issue it to a guard and track returns.

## Prerequisites

- ERPNext **Items** for each kit line.
- Role: Ops Manager or Admin to create kits and issues.

## Steps

1. Open **GuardForce Operations > Assets & Kits > Guard Kit** and create a kit: **Kit Name** (the document name), **Company** and the **Kit Items** table. Each row has **Item** (required), **Quantity** (default 1) and **Replacement Cycle (months)**.
2. Open **Guard Asset Issue** and click **Add**. Choose the **Employee**, then add **Items** rows: **Item**, **Serial No**, **Quantity**, **Condition** (`New`, `Good`, `Worn`, `Damaged`) and **Return Date** when known.
3. Save. Status is calculated: `Issued` while nothing is returned, `Partially Returned` when some rows have a return date, `Returned` when every row has one. `Written Off` is a status that is set by hand.
4. When items come back, enter the **Return Date** per row and save.

![Guard Kit](../images/guard-kit-01-form.png)

![Kit items](../images/kit-item-01-items-grid.png)

![Guard Asset Issue](../images/guard-asset-issue-01-form.png)

![Issue items](../images/issue-item-01-items-grid.png)

![Asset issue list](../images/guard-asset-issue-02-list.png)

Field details: [Guard Kit](../reference/guard-kit.md), [Kit Item](../reference/kit-item.md), [Guard Asset Issue](../reference/guard-asset-issue.md), [Issue Item](../reference/issue-item.md).

## What the system does

- On every save of a Guard Asset Issue the status is recomputed from the Issue Item return dates.
- **Employee hook.** When an Employee is saved with status `Active`, the app looks for an issue to that employee in status `Issued`. If there is none and the company has a Guard Kit, it builds a `Material Request` of type Purchase for the kit items. See the known defect below.
- The workspace number card **Pending Asset Issues** counts open issues (draft state) and the shortcuts link to both DocTypes.

## Known issue

The Employee hook reads `default_warehouse` from the Company; the column is missing in the installed ERPNext so saving an Active Employee can fail with **`Unknown column default_warehouse`** ([Troubleshooting, known issue 2](../administration/troubleshooting.md#known-issues)). Until fixed, create the Material Request by hand and do not rely on the automatic kit provisioning.

## Verify

1. After saving, the status in the list is `Issued`, then `Partially Returned` or `Returned` as return dates are filled.
2. The Issue Item rows keep their serial numbers and conditions.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Status stays `Issued` after a return | Return Date not entered on every row | Fill all rows |
| `Unknown column default_warehouse` on saving an Employee | Defect in the Employee hook | See above |
| No Material Request created | No Guard Kit for the company, or an issue already exists in status Issued | Create the kit, or ignore |
