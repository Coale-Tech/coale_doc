---
title: Kitchen Order Status
order: 200
---

A Kitchen Order Status is the progress card of one restaurant order in one preparation area: **Kitchen** or **Bar**. Hoteli creates it the moment the restaurant Sales Invoice is created, with the status **New**, and the [kitchen and bar displays](../workflows/kitchen-and-bar-displays.md) move it through **In Progress**, **Ready** and **Served** as the staff press **Start**, **Ready** and **Serve**. An order appears in the POS **Finalize Order** list when all of its Kitchen Order Status records are **Served**. The items to prepare are on the matching [Kitchen Bar Order](kitchen-bar-order.md).

**Open it:** Hotel workspace > Restaurant & Kitchen > **Kitchen Order Status**, or `/desk/kitchen-order-status`. The displays are the normal place to change a status; the Desk form is for review and corrections.

![Kitchen Order Status list with invoice, section and status columns](../images/kitchen-order-status-01-list.png)

![Kitchen Order Status form for a served bar order](../images/kitchen-order-status-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sales Invoice ID | `invoice_id` | Link | Yes | Link to **Sales Invoice**. The restaurant order. |
| Kitchen Section | `kitchen_section` | Select | No | Options: `Kitchen`, `Bar`. Default `Kitchen`. Decides which display shows the order. |
| Kitchen Status | `status` | Select | No | Options: `New`, `In Progress`, `Ready`, `Served`, `Cancelled`. Default `New`. The displays show `New`, `In Progress` and `Ready` orders. |
| Table Number | `table_number` | Data | No | The table of the order, copied from the invoice. |
| Waiter | `waiter` | Data | No | The waiter of the order, copied from the invoice. |
| Priority | `priority` | Select | No | Options: `Normal`, `High`, `Urgent`. Default `Normal`. Shown as a badge on the display card; a `High` card has a red border. |
| Special Instructions | `special_instructions` | Text | No | Note for the preparation area, shown on the display card when filled in. The item-level notes typed in the POS are on the [Kitchen Bar Order](kitchen-bar-order.md) rows. |
| Kitchen Notes | `kitchen_notes` | Text | No | Notes from the kitchen. The display API writes the notes sent with a status change here. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash), so the record name is a short random code such as `ec71802a2e`. Track changes is off. Default sort `modified` DESC. Links to: **Sales Invoice**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

Only the System Manager role is listed on the DocType. Kitchen staff change the status from the displays, which update the record on their behalf; the display call requires the Restaurant, Front Desk or Finance roles (`Restaurant Manager`, `Restaurant Staff`, `Restaurant Cashier`, `Cashier`, `Hotel Manager`, `Front Desk`, `Front Desk User`, `Hotel Reception`, `Accounts Manager`, `Accounts User`).

## Controller behaviour

The DocType has no validation of its own. The behaviour comes from the Sales Invoice and from the display:

**When a restaurant invoice is created**

- One Kitchen Order Status is created per preparation area that has items: an area is **Bar** when the item group name of a line contains `Beverage`, `Beverages`, `Drink`, `Drinks`, `Alcoholic Beverage` or `Non-Alcoholic Beverage`, and **Kitchen** for every other line. The record copies the table number and the waiter from the invoice, with priority `Normal`.
- A realtime event `new_kitchen_order` is published to the `kitchen_updates` room, for screens that listen for new orders.
- When **Auto-Complete Kitchen Orders (Skip KDS Workflow)** is on in [Restaurant Settings](restaurant-settings.md), the status is set to `Served` at once.

**When the invoice is submitted or cancelled**

- Submitting the invoice (at payment) moves a `New` status to `In Progress`.
- Cancelling the invoice sets the status to `Cancelled`; the card disappears from the displays.

**When the status is changed on a display (`update_kitchen_order_status`)**

- The record is found by invoice and section, the new status is written, and the notes are written to **Kitchen Notes** when sent. A realtime event `kitchen_order_updated` is published and the call returns `Kitchen order status updated successfully`.

**When the status becomes `Served` (`on_update` hook)**

- Hoteli completes the kitchen production linked to the order (the Work Orders and stock entries described in [Chef Settings](chef-settings.md) and [Production Log](production-log.md)) and publishes the realtime event `production_completed`.

## Related pages

- [Kitchen and bar displays](../workflows/kitchen-and-bar-displays.md), [Restaurant POS](../workflows/restaurant-pos.md).
- [Kitchen Bar Order](kitchen-bar-order.md), [Restaurant Settings](restaurant-settings.md), [Chef Settings](chef-settings.md), [Production Log](production-log.md).
- [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md).
