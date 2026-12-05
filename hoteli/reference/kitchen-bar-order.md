---
title: Kitchen Bar Order
order: 190
---

A Kitchen Bar Order is the ticket that tells the kitchen or the bar what to prepare for one restaurant order. When a waiter sends an order from the [Restaurant POS](../workflows/restaurant-pos.md), Hoteli splits the order lines by item group and creates one Kitchen Bar Order for the food lines (order type **Kitchen**) and one for the drink lines (order type **Bar**), each with the table, the waiter and the items with quantities, prices and special instructions. The tickets are printed on the kitchen and bar printers from [Restaurant Settings](restaurant-settings.md) and are the data behind the item, waiter and cost figures in [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md). The progress of the order through the preparation steps is tracked separately in [Kitchen Order Status](kitchen-order-status.md).

**Open it:** Hotel workspace > Restaurant & Kitchen > **Kitchen Bar Order**, or `/desk/kitchen-bar-order`. Records are created by the POS; they are normally only viewed or printed in Desk.

![Kitchen Bar Order list with sales invoice, order type, status and table](../images/kitchen-bar-order-01-list.png)

![Kitchen Bar Order form for a bar ticket with its items](../images/kitchen-bar-order-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Hidden. Option and default `KBO-.YYYY.-`. |
| Sales Invoice | `sales_invoice` | Link | Yes | Link to **Sales Invoice**. The restaurant order this ticket belongs to. It is the title of the record. |
| Order Type | `order_type` | Select | Yes | Options: `Kitchen`, `Bar`. Food lines create `Kitchen`, drink lines create `Bar`. |
| Status | `status` | Select | No | Options: `Sent`, `Completed`. Default `Sent`; every ticket the POS creates is `Sent`. |
| Table | `table` | Link | No | Link to **Restaurant Table**. |
| Waiter | `waiter` | Data | No | Name of the waiter who took the order. |
| Creation Time | `creation_time` | Datetime | No | Default `Now`; set again when the record is inserted. |
| **Order Items** *(section break)* | | | | |
| Items | `items` | Table | Yes | Rows of **Kitchen Bar Order Item** (below). At least one row. |

## Child table: Items (`items`, DocType Kitchen Bar Order Item)

One row is one menu item on the ticket.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item Code | `item_code` | Link | Yes | Link to **Item**. |
| Item Name | `item_name` | Data | No | Read-only. |
| Qty | `qty` | Float | Yes | Default `1`. |
| Rate | `rate` | Currency | No | Price per unit at the time of the order. |
| Amount | `amount` | Currency | No | Read-only. Quantity times rate. |
| Special Instructions | `special_instructions` | Small Text | No | Note for this line, for example "no onions". Printed on the ticket when filled in. It is empty for lines added from the POS cart, which has no field for it, and can be edited on the form. |

## Naming, structure and links

Module `hoteli`. Naming: by **Naming Series** (`KBO-.YYYY.-`, for example `KBO-2026-41324`). Track changes is on (version history). Title field `sales_invoice`. Default sort `modified` DESC. Links to: **Sales Invoice**, **Restaurant Table**, **Item** (rows).

`Kitchen Bar Order Item` is a child table: rows live inside the Kitchen Bar Order and have no list or form of their own. Track changes is on.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| POS User | Yes | Yes | Yes |  |  |  | Yes |  |  |

## Controller behaviour

**On save (`validate`)**

- `Kitchen Bar Order must have at least one item`.

**Before insert (`before_insert`)**

- **Creation Time** is set to the current time.

**How the POS creates tickets.** After the restaurant Sales Invoice is saved, `create_kitchen_bar_orders` goes through its lines:

- An item whose group is **Food Item Group (Kitchen)** or one of its child groups goes to the `Kitchen` ticket; an item in **Beverage Item Group (Bar)** or one of its child groups goes to the `Bar` ticket. A line in neither group is not placed on any ticket.
- A ticket is created only for a side that has lines. Each ticket takes the table and waiter of the order and the special instructions sent with each line.
- When neither item group is set in [Restaurant Settings](restaurant-settings.md) the call returns `Kitchen/Bar item groups not configured in Restaurant Settings` and no ticket is created.
- Each ticket is printed through the printer set in **Kitchen Order Printer** or **Bar Order Printer** with the **Kitchen/Bar Order Print Format**; a ticket is printed only when both the printer and the format are set.

The POS reports the result as `Orders created with {n} kitchen items and {m} bar items`.

## Related pages

- [Restaurant POS](../workflows/restaurant-pos.md), [Kitchen and bar displays](../workflows/kitchen-and-bar-displays.md).
- [Kitchen Order Status](kitchen-order-status.md), [Restaurant Settings](restaurant-settings.md), [Restaurant Table](restaurant-table.md), [Waiter Secret Key](waiter-secret-key.md).
- [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md).
