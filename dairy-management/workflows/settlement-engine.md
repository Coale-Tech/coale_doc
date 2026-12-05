---
title: Settlement engine
order: 80
---

A [Milk Settlement](../reference/milk-settlement.md) calculates what each supplier is owed for a period. It totals the accepted milk from submitted collections, deducts advance recoveries and other deductions, applies withholding tax and shows the net payable per supplier and in total. Submitting it fixes the figures, records the advance recoveries and creates buyer-initiated invoices where required.

## Prerequisites

- Submitted [Milk Collections](milk-collection-and-quality.md) in the period.
- [Dairy Settings](../getting-started/system-settings.md) with the withholding tax rate (2% in the sample).
- Optionally active [Supplier Advances](supplier-advances.md).

## 1. Create the settlement

Open `/desk/milk-settlement` and choose **Add Milk Settlement**.

![Milk Settlement list](../images/milk-settlement-01-list.png)

1. Pick the **Company**, **Settlement From** and **Settlement To**.
2. Optionally narrow by **Collection Center**, **Milk Route** and **Pricing Plan**. Only collections matching every filter you set are included.
3. Press **Preview Collections** (draft documents) to list the suppliers, collection counts, litres and gross amounts that will be settled. The dialog reads "Found N supplier(s) with submitted collections."; with nothing to settle it says "No submitted Milk Collections found for the selected range."
4. Add any manual deductions in **Deduction Details** (below).
5. Save.

![New Milk Settlement form](../images/milk-settlement-02-new-form.png)

![Preview Collections dialog](../images/milk-settlement-03-preview-dialog.png)

## 2. What saving calculates

Every save rebuilds the settlement from scratch, so changes to collections, advances or settings show on the next save:

1. **Source rows.** Accepted (non-rejected) lines of submitted collections of the company in the date range, grouped by supplier profile: collection count, litres, average rate (gross / litres) and gross amount.
2. **Manual deductions.** Each row of **Deduction Details** needs a supplier profile that has collections in the range and an amount above 0.
3. **Advance recovery.** For each active advance with an outstanding balance, a **Loan Recovery** row is added unless the advance is already in the table. The amount follows the advance's [recovery type](supplier-advances.md), capped at the outstanding balance and at the supplier's remaining gross.
4. **Withholding tax.** Each line's gross multiplied by the **Withholding Tax Rate (%)**, rounded to two decimals. Lines of suppliers marked **Withholding Tax Exempt** get 0. Tax is calculated on the gross, before deductions.
5. **Net.** Line net = gross - deductions - withholding tax. Header totals sum the lines: supplier count, litres, gross, total deductions, total withholding tax and **Net Payable**.

## 3. Review

Sample `MST-2026-0001` (1 to 15 November, all suppliers):

| Supplier | Litres | Gross | Deductions | Withholding tax | Net |
|---|---|---|---|---|---|
| Achieng Odhiambo | 85 | 3,784.50 | 500.00 | 75.69 | 3,208.81 |
| Kipchoge Mutai | 102 | 4,896.00 | 3,000.00 | 97.92 | 1,798.08 |
| Limuru Women Dairy Cooperative | 1,522 | 71,241.00 | 0.00 | 1,424.82 | 69,816.18 |
| Mwangi Kariuki (exempt) | 593 | 27,574.50 | 2,757.45 | 0.00 | 24,817.05 |
| Nyambura Gathoni | 18 | 810.00 | 100.00 | 16.20 | 693.80 |
| Wanjiru Njoroge | 205 | 9,532.50 | 1,500.00 | 190.65 | 7,841.85 |
| **Total** | | **117,838.50** | **7,857.45** | **1,805.28** | **108,175.77** |

The deductions are the three automatic advance recoveries (1,500.00, 2,757.45 and 3,000.00) and two manual rows: Feeds 500.00 for Achieng Odhiambo and Transport 100.00 for Nyambura Gathoni.

![Settlement lines](../images/milk-settlement-05-lines.png)

![Deduction details](../images/milk-settlement-06-deductions.png)

### Manual deduction types

A manual row has a **Supplier Profile**, a **Deduction Type** (Advance, Transport, Feeds, Loan Recovery or Other), a **Description**, optional reference fields and an **Amount**. Use these rows for feed purchases, transport charges, savings or share contributions and other recoveries.

## 4. Submit

Press **Submit**. The app:

1. Writes a recovery row on each advance in the deductions (see [Supplier advances](supplier-advances.md)).
2. For each supplier whose profile has **Buyer Initiated Invoice Required**, creates and submits a Purchase Invoice for the supplier (date = **Settlement To**, item = the Default Raw Milk Item, quantity = litres, rate = average rate, plus the profile's default tax template if any) and stores it in the line's **Purchase Invoice**. In the sample, the cooperative's invoice is `ACC-PINV-2026-00001`. Because the invoice uses the line's litres and the rounded average rate, its total can differ from the settlement gross by a few shillings (71,244.82 against 71,241.00).
3. Sets **Status** to **Posted**.

![Posted Milk Settlement](../images/milk-settlement-04-submitted-form.png)

The settlement itself posts no General Ledger entries. Payment is made with a Payment Entry or your payment channel (see [Payment batches](payment-batches.md)).

## 5. Mark as paid

After paying, create the ERPNext Payment Entry, submit it and select it in the settlement's **Payment Entry** field (editable after submit). The status becomes **Paid**. A draft or cancelled Payment Entry is refused with "Linked Payment Entry must be submitted."

Sample `MST-2026-0002` (16 to 30 November, route `LIM-S`, Nyambura Gathoni): gross 1,023.00, withholding tax 20.46, net 1,002.54, paid with Payment Entry `ACC-PAY-2026-00002`.

![Paid Milk Settlement](../images/milk-settlement-07-paid-form.png)

## 6. Cancel

**Cancel** removes the settlement's recovery rows from the advances, cancels the Purchase Invoices it created, and sets the status to **Cancelled**. Cancelled settlements do not count for the overlap check, so you can create a corrected one.

## Overlap rule

Two settlements (not cancelled) with the same company, collection center, route and pricing plan cannot cover overlapping dates. Setting different filters (for example a route) lets you settle separate groups for the same dates, as the sample does.

## Verify

- The line gross figures add up to the header **Gross Amount**.
- Net Payable = Gross - Total Deductions - Total Withholding Tax.
- The [Settlement Register](../reports/settlement-register.md) shows the same totals.

## Common errors

| Message | Fix |
|---|---|
| Settlement To cannot be earlier than Settlement From. | Correct the dates. |
| No submitted Milk Collections were found for the selected settlement range and filters. | Submit the collections or widen the filters. |
| An overlapping Milk Settlement already exists for the same filters. | Cancel the other settlement or change the dates or filters. |
| Deduction supplier profile {0} has no matching submitted Milk Collection in this settlement range. | Remove the deduction or widen the range. |
| Deduction Amount must be greater than zero for supplier profile {0}. | Enter a positive amount. |
| Linked Payment Entry must be submitted. | Submit the Payment Entry first. |
