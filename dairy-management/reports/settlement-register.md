---
title: Settlement Register
order: 10
---

The Settlement Register lists every submitted [Milk Settlement](../reference/milk-settlement.md) with its period, litres, gross amount, deductions, withholding tax, net payable, status and linked payment. Accounts and settlement officers use it to reconcile what was calculated against what was paid.

**Type:** Script Report on Milk Settlement. **Roles:** System Manager, Dairy System Manager, Settlement Officer, Dairy Executive. **Open:** `/desk/query-report/Settlement Register`.

![Settlement Register for November 2026](../images/settlement-register-01-report.png)

## Filters

| Filter | Required | Default | Effect |
|---|---|---|---|
| **Company** | Yes | Your default company | Settlements of this company |
| **From Date** | Yes | First day of the month three months ago | Includes settlements whose **Settlement To** date is on or after this date |
| **To Date** | Yes | Last day of this month | Includes settlements whose **Settlement To** date is on or before this date |
| **Collection Center** | No | Empty | Only settlements for this center |
| **Status** | No | Empty | Posted or Paid. The list also offers Cancelled, but a cancelled settlement is not a submitted document, so it never appears in the report |

The date filters compare the settlement's **To** date, not its creation date. The report reads submitted documents only.

## Columns

| Column | Source |
|---|---|
| **Settlement** | Link to the Milk Settlement |
| **From**, **To** | `settlement_from`, `settlement_to` |
| **Collection Center** | Center filter set on the settlement (blank when settled across centers) |
| **Suppliers** | Number of supplier lines |
| **Litres** | Total accepted litres |
| **Gross** | Sum of line gross amounts |
| **Deductions** | Sum of deduction rows, including advance recoveries |
| **WHT** | Withholding tax across lines |
| **Net Payable** | Gross - Deductions - WHT |
| **Status** | Posted or Paid |
| **Payment** | Linked Payment Entry, empty until you link one |

Rows are sorted by the **To** date, latest first. The figures are the values stored on the settlement, so they match the settlement form exactly: for `MST-2026-0001`, gross 117,838.50, deductions 7,857.45, WHT 1,805.28 and net 108,175.77.

## Chart

When the report has rows, a bar chart shows **Gross** and **Net Payable** for the 12 most recent settlements, labelled by their **To** date.

## Export

Use **Menu > Export** or **Menu > Download as PDF** on the report, and Frappe's Add to Dashboard or scheduled **Auto Email Report** features if you want it on a dashboard or delivered by email.

## Using it

1. Set the company and a date range covering the settlement end dates.
2. Filter by center or status when reconciling a group.
3. Open a row to see the supplier lines, deductions and the Payment Entry.
4. Rows with an empty **Payment** are posted but not yet linked to a payment: see [Payment batches](../workflows/payment-batches.md).
