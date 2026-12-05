---
title: Chef dashboard and production
order: 200
---

The Chef Dashboard (`/Hotel/chef`) is the kitchen's working screen. It shows what is happening in the kitchen today, lets the chef ask the main store for stock, issue stock to production, plan meals for events and breakfast, repack bulk items into portions, review the Work Orders behind every dish, and mark kitchen staff present. This page walks through each tab. The warehouses and thresholds it uses come from [Chef Settings](../reference/chef-settings.md); the stock figures can be audited with the [Negative Stock Report](../reports/negative-stock-report.md) and the [Repack Yield Report](../reports/repack-yield-report.md).

## Prerequisites

- [Chef Settings](../reference/chef-settings.md) has a **Kitchen Warehouse** and a **Main Store Warehouse** (different warehouses). The record is created with the company default warehouse on first use.
- The user is a chef or cook (roles set in [Restaurant Settings](../reference/restaurant-settings.md)) or has an inventory or restaurant role (Stock Manager, Stock User, Purchase Manager, Hotel Manager, Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier).
- Dishes that are cooked to order have a Bill of Materials so that a Work Order can be created for them.
- Store users who manage one warehouse have a [User Warehouse Assignment](../reference/user-warehouse-assignment.md).

## Open the dashboard

Go to **Restaurant > Chef Dashboard** in the sidebar or open `/Hotel/chef`. The tabs are Dashboard, Event Meals, Breakfast, Material Requests, Stock Balances, Production History, Staff Duty, Repack and Settings. Badges show upcoming events, B&B reservations, pending material requests and active work orders. **Refresh** reloads the figures.

![Chef Dashboard with kitchen statistics, quick actions and an attention banner for pending material requests](../images/chef-dashboard-and-production-01-dashboard.png)

The **Dashboard** tab shows these figures:

| Card | What it counts |
|---|---|
| Today's Events | Events happening today, with the number of upcoming events. |
| Event Guests | Guests expected at today's events. |
| B&B Guests | Bed and breakfast guests today, with the number of reservations. |
| Active Work Orders | Submitted Work Orders that are Not Started, In Process or Material Transferred; the change line shows how many completed today. |
| Low Stock Items | Stock items in the kitchen warehouse with a quantity above 0 and below the **Low Stock Threshold**. |
| Pending MR | Submitted Material Transfer requests with status Pending or Partially Ordered. |
| Stock Issues Today | Submitted Material Issue stock entries dated today. |

An amber **Attention Required** banner lists low stock and pending requests. **Quick Actions** open the **Issue Stock**, **Plan Event Meals**, **Breakfast Planning** and **Request Stock** screens.

## Request stock from the main store

Goal: refill the kitchen from the main store.

1. Open the **Material Requests** tab (or click **Request Stock**). The header shows `From: {main store} -> To: {kitchen warehouse}`.
2. Check the **Low Stock Items** panel. **Add All to Request** copies the low items into the request.
3. In **New Material Request** choose the **Required By** date and enter a **Reason**.
4. In the item table click **Search item...**, pick the item and set **Qty to Request**. The table shows the kitchen and store stock for the item. **Add Row** adds another line, the bin icon removes one and **Clear All** empties the table.
5. Click **Create Material Request**.

![Material Requests tab with low stock panel, new request form and recent requests](../images/chef-dashboard-and-production-02-material-requests.png)

What the system does: it creates and submits a Material Request of type Material Transfer from the main store to the kitchen warehouse, with the description `Kitchen Restocking Request` unless a reason is given. The store then transfers the stock with a Stock Entry. **Recent Material Requests** lists pending and submitted requests with a search box.

Errors: `No valid items to request` when no row has an item and a quantity.

## Issue stock to the kitchen

Goal: record ingredients taken out of the kitchen warehouse for production or waste.

1. Click **Issue Stock** on the Dashboard tab.
2. Add rows with **Add Row**: item, quantity and a note if needed.
3. Click **Submit Stock Issue**.

What the system does: it creates and submits a Material Issue Stock Entry from the kitchen warehouse with the purpose `Kitchen Issue`. **Recent Stock Issues** lists the latest ones.

Errors:

- `Row {n}: Item code is required`
- `Row {n}: Quantity must be greater than 0`
- `Row {n}: Insufficient stock for {item name}. Available: {x}, Requested: {y}`

## Check stock balances

Open **Stock Balances**. Switch between **Kitchen Warehouse**, **Main Store** and **Compare** to see raw material and consumable items with their quantities and a status that marks items at or below the **Low Stock Threshold**. In the **Compare** view each row shows the kitchen and main store quantities, and **Transfer** opens a new Material Transfer request in Desk for that item. Use 25, 50 or 100 rows per page.

## Plan event and breakfast meals

- **Event Meals** lists upcoming events for the chosen number of days ahead. **Add Meals** on an event plans the dishes and creates the Material Requests for the ingredients, and **View WOs** shows the Work Orders created for it.
- **Breakfast** is used for bed and breakfast guests. **New Breakfast Material Issue** starts a draft issue, **Add to Draft Material Issue** adds items and **Submit Material Issue** posts it. It uses the kitchen warehouse of [Hotel Settings](../reference/hotel-settings.md); without one it shows `Kitchen warehouse not configured in Hotel Settings`.

## Production Work Orders from the POS

Work Orders for cooked dishes are created without any action on the dashboard:

1. A waiter sends an order and the cashier or POS creates the Sales Invoice (see the restaurant workflows).
2. When the invoice contains an item that has a Bill of Materials, Hoteli creates a Work Order for it and links it to the invoice. Split invoices do not create one.
3. When the kitchen marks the order **Served** (Kitchen Order Status), the Work Order is completed and the finished item is stocked and consumed.

Meals produced from daily preparation, events and breakfast carry the references `DAILY-PREP-`, `EVENT-` and `BREAKFAST-`; all others are shown as **POS Order**.

## Review production history

1. Open the **Production History** tab.
2. Choose the period (Last 7, 14, 30 or 90 days), the type (All Types, Daily Prep, Events, Breakfast, POS Orders) and the status (All Status, Completed, In Process, Not Started, Material Transferred), or type in **Search**.
3. Read the cards: Total Work Orders, Completed, In Process, Not Started and Total Cost, and the **Production by Type** breakdown.
4. Read the table: Work Order, Item, Type, Reference, Qty, Produced, Cost, Status, Date and Actions.

![Production History tab with summary cards, production by type and the work order table](../images/chef-dashboard-and-production-03-production-history.png)

**Cost** is the total outgoing value of the submitted Manufacture and Material Issue Stock Entries of the Work Order. A manager can keep a note per Work Order as a [Production Log](../reference/production-log.md).

## Repack bulk items

Goal: turn a bulk item into portions and keep the stock correct.

1. On the item form, tick **Can Be Repacked** and fill the **Repack Targets** table (see [Item Repack Target](../reports/repack-yield-report.md#item-repack-target)). The target items have **Repacked From** set to the source item.
2. Open the **Repack** tab. Choose the **Repack Item (Source)**, the **Source Quantity** and the **Source Warehouse**.
3. Under target items choose each **Target item**, **Qty** and **Target warehouse**; **Add Target Item** adds another.
4. Click **Create Repack Entry**. The message `Repack entry created successfully` appears.
5. A manager finds the entry under **Recent Repack Entries** (date, source, targets, status Draft or Submitted) and clicks **Approve**. The message `Repack entry approved` appears and stock moves.

**View All** opens the list of Repack Stock Entries in Desk.

What the system does: **Create Repack Entry** saves a draft Stock Entry of type Repack with the source and target rows; **Approve** submits it. The [Repack Yield Report](../reports/repack-yield-report.md) compares the quantities with the yield ratios of the Repack Targets table.

## Staff duty

Open **Staff Duty** to see the kitchen staff on shift today (employees of the **Kitchen Department** in Chef Settings). Mark each employee **Present**, **Absent** or **Half Day** (choose the leave type), or use **Mark All Present**. The tab badge shows the active work orders.

## Settings

The **Settings** tab edits the same values as [Chef Settings](../reference/chef-settings.md): kitchen warehouse, main store warehouse, kitchen department, default batch size and low stock threshold. **Save Settings** stores them and **Reset** restores the saved values.

![Settings tab of the chef dashboard with warehouse, department and operational settings](../images/chef-dashboard-and-production-05-settings.png)

## How to verify

- A request shows under **Recent Material Requests** and as a Material Request in `/desk/material-request`.
- A stock issue is a submitted Material Issue in `/desk/stock-entry`, and the kitchen quantity falls on **Stock Balances**.
- A Work Order appears under **Production History** with its status and cost.
- A repack shows as a Stock Entry of type Repack and in the Repack Yield Report.

## Common errors and fixes

| Message | Cause | Fix |
|---|---|---|
| `Default Batch Size must be at least 1` | The batch size is 0 or negative. | Enter 1 or more. |
| `Low Stock Threshold cannot be negative` | The threshold is below 0. | Enter 0 or more. |
| `Kitchen Warehouse and Main Store Warehouse should be different` | Both warehouses are the same. | Choose two warehouses. |
| `No valid items to request` | The request has no complete item row. | Add an item and a quantity. |
| `Row {n}: Insufficient stock for {item name}. Available: {x}, Requested: {y}` | The kitchen has less than requested. | Request stock first or reduce the quantity. |
| `Kitchen warehouse not configured in Hotel Settings` | Breakfast issue without a kitchen warehouse. | Set **Kitchen Warehouse** in Hotel Settings. |
| `Not permitted` messages | The user has no kitchen, inventory or restaurant role. | Assign one of the roles in the prerequisites. |

## Related pages

- [Chef Settings](../reference/chef-settings.md), [Production Log](../reference/production-log.md), [User Warehouse Assignment](../reference/user-warehouse-assignment.md).
- [Negative Stock Report](../reports/negative-stock-report.md), [Repack Yield Report](../reports/repack-yield-report.md).
- [Staff accounts](staff-accounts.md), [Petty cash](petty-cash.md).
