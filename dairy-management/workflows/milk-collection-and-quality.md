---
title: Milk collection and quality
order: 40
---

A [Milk Collection](../reference/milk-collection.md) records one collection run: a date, shift, center and optional route, with one line per supplier for litres and quality readings. Saving a line prices it. Submitting the collection fixes it and posts accepted litres to your raw milk warehouse.

## Prerequisites

- [Dairy Settings](../getting-started/system-settings.md) with a **Default Raw Milk Item**.
- A [Collection Center](../reference/collection-center.md) with a **Default Raw Milk Warehouse**.
- An active [Milk Pricing Plan](pricing-and-bonus-tiers.md) covering the collection date.
- [Supplier profiles](supplier-and-farmer-setup.md) for the suppliers.

## 1. Create the collection

Open `/desk/milk-collection` and choose **Add Milk Collection**.

![Milk Collection list](../images/milk-collection-01-list.png)

1. Set **Collection Date** (not in the future), **Shift**, **Collection Center** and, if the round is fixed, **Milk Route**.
2. Pick the **Default Pricing Plan**. A line can override it in its own **Pricing Plan** column.
3. Add one line per supplier: the **Supplier Profile** and **Quantity (Litres)**, then the readings you took (butterfat, SNF, temperature, lactometer, acidity, alcohol test, clot on boiling, organoleptic assessment, density).
4. Save.

![New Milk Collection with one line, before saving](../images/milk-collection-06-new-form.png)

## 2. What saving does to each line

For every line the app:

1. Loads the supplier from the profile and checks the profile is active and belongs to the company.
2. Resolves the pricing plan (line, else header) and checks it is active on the date.
3. Applies the plan's rejection rules. A matching rule ticks **Is Rejected** and sets the reason.
4. For an accepted line, sets **Rate** from the plan's tiers, **Quality Status** to Accepted, **Quality Grade** to Grade A, B or C, and **Amount** to litres x rate. For a rejected line, grade and status are **Rejected** and rate and amount are 0.
5. Estimates **Added Water (%)** when both the lactometer reading and butterfat are present.

The header totals are recalculated: total suppliers, accepted litres, rejected litres, rejection rate, weighted average butterfat and SNF, and total amount (accepted lines only).

## 3. Submit

Press **Submit**. The status becomes **Submitted**. When **Auto Create Stock Entry on Collection Submit** is on, the app creates and submits a Material Receipt Stock Entry for the accepted litres in the center's raw milk warehouse (basic rate = total amount / litres), links it in **Stock Entry** and sets the status to **Stock Posted**.

![Submitted Milk Collection](../images/milk-collection-02-form.png)

Sample `MCL-2026-0001` (2 November, morning, center `LIM-01`, route `LIM-N`): five suppliers, 535 litres, total Sh 24,888.00, Stock Entry `MAT-STE-2026-00008`.

Open a line to see its readings and the computed fields.

![Collection line detail with quality tests](../images/milk-collection-03-line-detail.png)

## 4. A rejected line

In `MCL-2026-0004`, Kipchoge Mutai's 36 litres had a lactometer reading of 24. The plan rule "Lactometer < 26" rejected the line, so the estimated added water is 15.29% and the line has rate and amount 0. The other four lines were accepted, giving accepted litres of 494, rejected litres of 36 and total Sh 22,890.00.

![Collection with a rejected line](../images/milk-collection-04-rejected-form.png)

![Rejected line detail](../images/milk-collection-05-rejected-line.png)

A collection whose lines are all rejected (`MCL-2026-0005`, one supplier failing the alcohol test) has nothing to post: no Stock Entry is created and the status stays **Submitted**.

## 5. Cancel

**Cancel** on a submitted collection cancels the linked Stock Entry and sets the status to **Cancelled**. Cancel before any settlement that covers the collection is submitted; see [Settlement engine](settlement-engine.md).

## Verify

- Header totals match the sum of the lines.
- For a posted collection, **Stock Entry** is filled and the entry shows the accepted litres in the center warehouse.
- Open the **Stock Ledger** or **Stock Balance** report for the raw milk item to see the receipt.

## Common errors

| Message | Fix |
|---|---|
| Collection Date cannot be in the future. | Use today or an earlier date. |
| At least one Milk Collection Line is required. | Add a line. |
| A supplier profile can only appear once per collection. Duplicate: {0} | Merge the lines or record the second delivery in another collection. |
| Quantity (Litres) must be greater than zero for supplier profile {0}. | Enter the litres. |
| Rejection Reason is required for rejected line {0}. | Fill **Rejection Reason** when ticking **Is Rejected** by hand. |
| Supplier profile {0} is assigned to Milk Route {1}, not {2}. | Collect the supplier on its own route or change the profile. |
| A pricing plan is required for supplier profile {0}. | Set the header or line pricing plan. |
| Please set the Default Raw Milk Item in Dairy Settings before submitting collections. | Fill the setting. |
| Collection Center {0} does not have a Default Raw Milk Warehouse configured. | Set the warehouse on the center. |
