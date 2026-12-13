---
title: Inventory
order: 80
---

The Inventory dashboard (route `/nakhoda/inventory-intelligence`) answers four questions: how much stock is healthy, how fast it turns, what is ageing, and what to reorder or move. The page is a stock snapshot; flows such as sales and COGS follow the period picker.

## Who uses it

Stock controllers, warehouse managers and buyers.

## Filters

One period picker (`DEFAULT_DATE_RANGES`, server `date_filter`; see [Shared controls](shared-controls.md)) and **Refresh**.

## Tabs

Stock overview, Turnover, ABC/XYZ, Itemwise break-even, Aging (FIFO), Warehouses and transfers, Procurement.

Footnote: "Stock turns = COGS / average stock value. Days of sales in stock = 365 / stock turns. Gross margin = (Revenue - COGS) / revenue. Changes compare with the prior period of equal length."

## How it is computed

| Measure | Rule |
|---|---|
| Health score (0 to 100) | `_health_score` penalises overstocked, low-stock and out-of-stock SKUs, weighted by severity and scaled against a reference total stock value of about one million. It returns nothing when total value is zero or less |
| Overstock | `actual_qty > avg_daily_sales x 90` |
| Low stock | Positive stock and `actual_qty < avg_daily_sales x 14` |
| Reorder alert | Forecast demand is `_weighted_forecast` of the last 3 months with weights 0.2, 0.3, 0.5 (oldest to newest). Months of cover = stock / forecast. Under 1.5 is **reorder now**, under 3 is **monitor**, otherwise **adequate**. No demand means adequate |
| Ageing | `_fifo_replay_age` replays receipts first-in first-out and buckets the remaining stock, with 181+ and 365+ day groups and a dead-stock list |
| Transfers | `plan_transfers(warehouses, target_days=30)` proposes moves between warehouses toward 30 days of cover |
| ABC | `abc_class(cum_pct)` on cumulative value share; `_strategy_for(abc_xyz)` maps each class pair to a stocking strategy |
| Itemwise break-even | `BreakevenEngine.calculate_item_breakeven`: contribution margin, break-even quantity, coverage and a red/amber/green status |

> **Unverified:** the ABC cut-offs, XYZ definition and strategy text were not read. The health-score reference value is described in a code comment as a baseline of about $1M.

## Permissions

`authorize_dashboard("inventory")` requires read on Bin, Delivery Note, Item, Item Reorder and Stock Ledger Entry.
