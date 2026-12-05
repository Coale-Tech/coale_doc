---
title: Pricing plans and bonus tiers
order: 30
---

A [Milk Pricing Plan](../reference/milk-pricing-plan.md) turns quality readings into a price per litre: a base price, plus or minus the tiers that match the line's butterfat, SNF and temperature. It also carries the rejection rules that stop bad milk at the gate. Each plan is valid for a period and one active plan per company may cover any date.

![Milk Pricing Plan with bonus tiers and rejection rules](../images/milk-pricing-plan-01-form.png)

## Prerequisites

- A company. The plan's currency is filled from the company's default currency.

## 1. Create the plan

Open `/desk/milk-pricing-plan` and choose **Add Milk Pricing Plan**.

1. Enter the **Plan Name**, **Company**, **Effective From**, an optional **Effective To** and the **Base Price Per Litre**. The sample plan "Standard Raw Milk 2026" starts 2026-01-01 with no end date and a base price of Sh 45.00.
2. Leave **Active** ticked.
3. Add the bonus tiers and rejection rules described below.
4. Save.

![Milk Pricing Plan list](../images/milk-pricing-plan-02-list.png)

## 2. Quality bonus and penalty tiers

Each tier row has a **Parameter** (Butterfat, SNF or Temperature), a **Min Value**, a **Max Value** and a **Bonus Amount (per Litre)**. A positive amount is a bonus and a negative amount is a penalty. Min and Max are both inclusive. Leave **Max Value** empty (or 0) for no upper limit.

The sample plan has five tiers:

| Parameter | Min | Max | Amount per litre |
|---|---|---|---|
| Butterfat | 3.5 | 3.99 | +1.00 |
| Butterfat | 4.0 | open | +2.00 |
| SNF | 8.5 | 8.99 | +0.50 |
| SNF | 9.0 | open | +1.00 |
| Temperature | 10 | 40 | -1.50 |

### How the rate is calculated

The rate is the base price plus the amount of **every** tier whose range contains the line's value. A value of 0 (not recorded) skips that parameter. The result is rounded to two decimals.

| Supplier | Butterfat | SNF | Temperature | Calculation | Rate |
|---|---|---|---|---|---|
| Wanjiru Njoroge | 3.8 | 8.7 | 6 C | 45.00 + 1.00 + 0.50 | 46.50 |
| Kipchoge Mutai | 4.2 | 9.1 | 5 C | 45.00 + 2.00 + 1.00 | 48.00 |
| Achieng Odhiambo | 3.2 | 8.2 | 7 C | 45.00 (no tier matches) | 45.00 |
| Achieng Odhiambo (later) | 3.3 | 8.3 | 12 C | 45.00 - 1.50 | 43.50 |

Keep tier ranges contiguous. A reading that falls in a gap between two tiers (for example 3.995 between 3.99 and 4.0) matches neither.

## 3. Rejection rules

A rule has a **Parameter**, an **Operator** (`<`, `>`, `<=`, `>=`, `=`), a **Threshold Value** and a **Rejection Reason**. The sample plan has five:

| Parameter | Operator | Threshold | Reason shown on the line |
|---|---|---|---|
| Alcohol Test | = | 0 | Failed alcohol test |
| Clot on Boiling | = | 0 | Clotted on boiling |
| Acidity | > | 0.18 | High acidity |
| Lactometer | < | 26 | Adulteration suspected: low lactometer reading |
| Temperature | > | 30 | Delivered above 30 C |

Numeric parameters (Butterfat, SNF, Temperature, Acidity, Lactometer) are skipped when the line value is 0 or empty. **Alcohol Test** and **Clot on Boiling** are choices on the line; **Fail** counts as 0 and any other result (Pass, Not Tested) as 1, which is why the rule is "= 0". See [Quality grading and rejection](quality-grading-and-rejection.md).

## 4. Plan periods

A plan that is **Active** cannot overlap another active plan of the same company. To change prices, set **Effective To** on the old plan and create a new plan from the next day, or untick **Active**. A collection can only use a plan that is active and in period on the collection date.

## Verify

Create a collection line with the readings above; after you save, the **Rate** field shows the calculated value (see [Milk collection and quality](milk-collection-and-quality.md)).

## Common errors

| Message | Fix |
|---|---|
| Another active Milk Pricing Plan overlaps this effective period for the same company. | Shorten or deactivate the other plan. |
| Effective To date cannot be earlier than Effective From date. | Correct the dates. |
| Row {0}: Max Value must be greater than or equal to Min Value. | Fix the tier, or leave Max empty for open-ended. |
| Row {0}: Rejection Reason is required. | Enter the reason text. |
| Milk Pricing Plan {0} is inactive. / is not yet effective on {1}. / expired before {1}. | Use a plan that is active on the collection date. |
