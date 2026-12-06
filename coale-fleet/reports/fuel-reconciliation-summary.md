---
title: Fuel Reconciliation Summary
order: 100
---

Fuel Reconciliation Summary lists the submitted [Daily Fuel Reconciliations](../reference/daily-fuel-reconciliation.md) in a date range, with the variance of each tank-day, a chart and summary cards.

![Fuel Reconciliation Summary for the Depot tank with summary cards, a status chart and the reconciliation rows](../images/fuel-reconciliation-summary-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Fuel Reconciliation Summary** or at `/desk/query-report/Fuel Reconciliation Summary`.

## Filters

| Filter | Description |
|---|---|
| From Date, To Date | Reconciliation date range. |
| Tank (Warehouse) | Limits to one fuel storage tank. |
| Variance Status | OK, Warning or Critical. |
| Company | Limits to one company. |

## Columns

| Column | Meaning |
|---|---|
| Date, Reconciliation, Tank | The record and its tank. The name links to the reconciliation. |
| Opening (L), Closing (L) | Volumes from the dip readings. |
| Tank Drop (L) | Opening minus closing. |
| Pump Sales (L) | Litres dispensed by the pumps. |
| Deliveries (L) | Tank Refill litres into the tank. |
| Expected Drop (L) | Pump sales minus deliveries. |
| Variance (L), Variance % | Actual drop minus expected drop, and its percentage. |
| Status | OK, Warning or Critical, shown as a coloured badge. |

## Calculation

The report reads submitted reconciliations only and shows their saved values; nothing is recalculated. It adds a total row. The cards show total reconciliations, the number OK, Warning and Critical, the total variance and the total pump sales. The stacked bar chart counts OK, Warning and Critical by date for the last 30 dates in the result.

In the screenshot the Depot tank is filtered from 01-09-2026 to 31-12-2026: 12 reconciliations, 9 OK, 1 Warning and 2 Critical, with a total pump sale of 1,164 L. The first record, `DFR-2026-12-0012`, is the Critical variance from the Yard-to-Depot transfer.

## Export and scheduling

Use the **Menu > Export** option for CSV or Excel, or set up an Auto Email Report for it.

## See also

- [Daily fuel reconciliation workflow](../workflows/daily-fuel-reconciliation.md)
