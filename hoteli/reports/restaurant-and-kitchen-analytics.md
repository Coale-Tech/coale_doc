---
title: Restaurant and kitchen analytics
order: 140
---

Two analytics pages in the Hotel web app describe the restaurant's performance for a chosen period. **Bar & Restaurant Analytics** shows orders, revenue, sales by day and hour, top selling items, waiter performance, payment methods and the current table status. **Kitchen Analytics** shows the kitchen's orders, preparation time, food cost, margin and the profitability of each dish. Both read the orders sent from the [Restaurant POS](../workflows/restaurant-pos.md).

**Open it:** Hotel web app sidebar, under **Reports**: **Bar & Restaurant** (`/Hotel/reports/restaurant`) and **Kitchen Analytics** (`/Hotel/reports/kitchen`).

**Roles:** Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User, Restaurant Staff, Restaurant Cashier and Cashier can load the data. The pages appear in the menu for users whose Restaurant Settings roles give them the management section; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Filters

Both pages have the same period controls at the top.

| Filter | Description |
|---|---|
| Period buttons **7 Days**, **14 Days**, **30 Days**, **Custom** | **30 Days** is selected when the page opens. Each button sets the period to the last 7, 14 or 30 days, ending today. |
| From and To dates | Default: 30 days ago to today. Changing either date selects **Custom**. |
| **Refresh** | Reloads the page for the period. |

## Bar & Restaurant Analytics

![Bar & Restaurant Analytics with the period buttons, the summary cards and the charts Daily Revenue Trends and Hourly Sales Distribution](../images/restaurant-and-kitchen-analytics-01-restaurant.png)

### Columns and how the numbers are calculated

All figures except **Bar Revenue**, **Waiter Performance** and **Table Status (Current)** use the submitted (paid) restaurant Sales Invoices whose posting date is in the period.

| Item | How it is calculated |
|---|---|
| **Total Orders** | Number of submitted restaurant Sales Invoices in the period. |
| **Total Revenue** | Sum of the invoices' grand total. |
| **Avg Order Value** | Average grand total per invoice. |
| **Bar Revenue** | Sum of the item amounts on Bar [Kitchen Bar Orders](../reference/kitchen-bar-order.md) created in the period. |
| **Room Service** | Grand total of the period's restaurant invoices whose Kitchen Bar Order has no table. |
| **Daily Revenue Trends** | Per posting date: number of orders and revenue. |
| **Hourly Sales Distribution** | Orders and revenue per hour of the invoice posting time (06:00 to 23:00 are shown). |
| **Top Selling Items** | The ten items with the highest quantity: **Item**, **Qty**, **Revenue** (sum of line amounts) and **Orders** (number of invoices containing the item). |
| **Waiter Performance** | The ten waiters with the most Kitchen Bar Orders in the period: **Waiter** (`Unassigned` when empty), **Orders**, **Revenue** (sum of the item amounts) and **Avg Order** (revenue divided by orders). Names come from [Waiter Secret Key](../reference/waiter-secret-key.md) records. |
| **Payment Methods** | Per mode of payment on the period's invoices: number of invoices and amount. |
| **Table Status (Current)** | Number of active [Restaurant Tables](../reference/restaurant-table.md) in each status today; it does not depend on the period. |

A panel without data reads `No daily data`, `No hourly data`, `No item data`, `No waiter data`, `No payment method data` or `No table status data`. While loading the page shows `Loading restaurant analytics...`; on a failure it shows `Error loading restaurant analytics` and **Try Again**.

## Kitchen Analytics

![Kitchen Analytics with eight summary cards and the charts Daily Order Trends and Peak Hours](../images/restaurant-and-kitchen-analytics-02-kitchen.png)

### Columns and how the numbers are calculated

The page uses the Kitchen [Kitchen Bar Orders](../reference/kitchen-bar-order.md) created in the period (order type **Kitchen**).

| Item | How it is calculated |
|---|---|
| **Total Orders** | Number of Kitchen orders. The line below shows how many are still `Sent` (`{n} pending`). |
| **Revenue** | Sum of the item amounts of those orders. |
| **Avg Order Value** | Revenue divided by the number of orders. |
| **Completion Rate** | Orders with status `Completed` divided by all orders, as a percentage with one decimal, and `{n} completed`. |
| **Avg Prep Time** | Average number of minutes between the creation and the last change of the Kitchen [Kitchen Order Status](../reference/kitchen-order-status.md) records that reached `Ready` or `Served`, with the shortest and longest time (`{min}–{max} range`). |
| **Food Cost %** | Total cost divided by revenue, as a percentage. The note reads `Below 28% benchmark` under 28, `Above 35% benchmark` over 35 and a note in between. |
| **Cancellation Rate** | Cancelled Kitchen Order Status records divided by the number of orders, and `{n} cancelled`. |
| **Gross Margin** | (Revenue minus cost) divided by revenue, with the margin amount below. |
| Item cost | Quantity times the item's last purchase rate, or its valuation rate when there is no purchase rate. When the item is produced from a bill of materials (see [Chef dashboard and production](../workflows/chef-dashboard-and-production.md)), the unit cost of the production in the period is used instead. |
| **Daily Order Trends** | Per date: orders, revenue and cost (legend **Orders**, **Revenue**, **Cost**). |
| **Peak Hours** | Orders per hour of the order's creation time (from 06:00). |
| **Preparation Time by Item** | Average minutes from order to ready for the ten slowest items; shown when there is data. |
| **Cancellations** | The cancelled orders (`{n} cancelled across {m} invoices`); empty text `No cancellations in this period`. |
| **Item Profitability** | One row per item with **Item**, **Qty**, **Revenue**, **Unit Cost**, **Total Cost**, **Gross Profit**, **Margin** and **Prep**. Sort with **Revenue**, **Margin %** or **Gross Profit**. Twenty rows per page with **Previous** and **Next** and `{a}–{b} of {n} items`; empty text `No item data for this period`. |

On a failure the page shows `Error loading kitchen analytics` and **Try Again**.

## Export

The pages have no export button. To keep the figures, use the browser's print function to save the page as a PDF, or use the Desk list views of [Kitchen Bar Order](../reference/kitchen-bar-order.md), [Kitchen Order Status](../reference/kitchen-order-status.md) and Sales Invoice with the standard **Export** menu.

## Related pages

- [Restaurant POS](../workflows/restaurant-pos.md), [Kitchen and bar displays](../workflows/kitchen-and-bar-displays.md).
- [Daily revenue report](daily-revenue-report.md), [Hotel analytics](hotel-analytics.md).
