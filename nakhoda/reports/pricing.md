---
title: Pricing
order: 70
---

The Pricing dashboard (route `/nakhoda/price-intelligence`, sidebar **Pricing**) shows how much discount you give, the margin you realise by item, and how selling prices move over time. It reads invoiced lines, so it shows what happened, not what the price list says.

## Who uses it

Sales and pricing managers.

## Filters

None. The page uses a fixed window (`get_selling_price_intelligence`, cache key `selling_price_intelligence:v2`). **Refresh** recomputes it.

## Cards and sections

| Block | Meaning |
|---|---|
| Discount given | List price value less realised value on invoice lines |
| Against list price | Discount as a share of list value |
| Invoiced revenue | Revenue on the lines in scope |
| Realised margin | Margin on lines that carry a booked cost. Items costed are counted |
| Margin by item | Margin per item |
| Average selling price by item | Indexed: the first month equals 100. Up to 8 items (`_SERIES_ITEMS`) |
| Margin, revenue and cost by item | A combined view |
| Discount by item | Share of list value |
| Quotations under approved floor | Shows "Quotation floors are not tracked on this site" when no floors exist |
| Pricing approval queue | Shows "Pricing approvals are not tracked on this site" when none exist |

Footnote: "Margin = (average realised price - invoiced unit cost) / average realised price, on the invoice lines that carry a booked cost. Items without one have no margin. Discount = list price value - realised value on invoice lines, shown as a share of list value."

## Price forecast

`price_forecast(item_code, horizon_days=30)` forecasts one item's price. It needs read on `Item` and an item code ("An item is required to forecast a price."), at least 4 data points (`_MIN_POINTS`) and uses a 365-day look-back (`_LOOKBACK_DAYS`). Confidence is a word derived from the number of points and the error (`_confidence(n_points, smape)`).

## Permissions

Read on Sales Invoice. Without it: "Ask for read access to Sales Invoice."
