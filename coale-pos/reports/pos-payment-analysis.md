---
title: POS Payment Analysis
order: 40
---

The **POS Payment Analysis** report breaks down POS revenue by payment method, showing transaction counts, totals, averages, and the cash-vs-digital split. It answers the question "how is the store being paid?"

## Who uses it

- Finance teams auditing cash-handling procedures.
- Store managers monitoring M-Pesa vs. cash trends.
- Operations reviewing whether to add or remove payment methods.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the period. |
| **To Date** | Date | ✓ | End of the period. |
| **Company** | Link → Company | — | Limits to one legal entity. |
| **POS Profile** | Link → POS Profile | — | Limits to one terminal. |

Return invoices are excluded (`si.is_return = 0`). The report reads from `tabSales Invoice Payment`, so each payment method on a split-tender invoice is counted separately.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Payment Method** | `mode_of_payment` | Link → Mode of Payment | ERPNext Mode of Payment name. |
| **Transaction Count** | `transaction_count` | Int | Count of distinct invoices (`COUNT(DISTINCT sip.parent)`) that used this payment method. |
| **Total Amount** | `total_amount` | Currency | Sum of all payments via this method. |
| **% of Total** | `percentage` | Percent | `total_amount / sum(all_total_amounts) * 100`. |
| **Avg Transaction** | `avg_transaction` | Currency | `AVG(sip.amount)` — average single payment amount for this method. |
| **Min Amount** | `min_amount` | Currency | Smallest single payment recorded for this method. |
| **Max Amount** | `max_amount` | Currency | Largest single payment recorded for this method. |

Results are ordered by `total_amount DESC`.

## How numbers are calculated

A single SQL query:

```sql
SELECT
    sip.mode_of_payment,
    COUNT(DISTINCT sip.parent) as transaction_count,
    SUM(sip.amount) as total_amount,
    AVG(sip.amount) as avg_transaction,
    MIN(sip.amount) as min_amount,
    MAX(sip.amount) as max_amount
FROM `tabSales Invoice Payment` sip
INNER JOIN `tabSales Invoice` si ON si.name = sip.parent
WHERE si.docstatus = 1 AND si.is_pos = 1 AND si.is_return = 0
  AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s ...
GROUP BY sip.mode_of_payment
ORDER BY total_amount DESC
```

`percentage` is computed in Python after the query as `(total_amount / grand_total) * 100`.

The cash vs. digital split in the summary uses the `type` field of the **Mode of Payment** DocType: modes with `type == "Cash"` count as Cash; all other types (Bank, Phone, General) count as Digital. This is consistent with the classification used by the **POS Daily Sales Summary** report.

## Chart

A **pie chart** of `total_amount` by `mode_of_payment`. The colour palette cycles through six colours (blue, green, red, yellow, teal, grey).

## Report summary (KPI cards)

| Card | Value |
|---|---|
| Payment Methods Used | Count of distinct methods in the result |
| Total Transactions | Sum of `transaction_count` |
| Total Amount | Sum of `total_amount` (green) |
| Top Payment Method | `mode_of_payment` of the first (highest-amount) row |
| Cash % | `cash_amount / total_amount * 100` |
| Digital % | `100 - Cash %` |

## Screenshot

![POS Payment Analysis](../images/pos-payment-analysis-01-report.png)

## Export and scheduling

Use **Actions → Export**. Schedule via **Auto Email Report**.
