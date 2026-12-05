---
title: Quality grading and rejection
order: 50
---

Every collection line is graded or rejected when you save it. This page lists the exact rules so you can predict the result before you collect: the KEBS grade thresholds, the pricing plan's rejection rules, manual rejection and the added-water estimate.

## Prerequisites

- A [Milk Pricing Plan](pricing-and-bonus-tiers.md) with the rejection rules you want.
- A [Milk Collection](milk-collection-and-quality.md) in progress.

## 1. Order of evaluation

For each line, in this order:

1. If **Is Rejected** is not ticked, the plan's rejection rules are checked in table order. The first rule that matches rejects the line and supplies the reason.
2. A rejected line gets **Quality Status** = Rejected, **Quality Grade** = Rejected, **Rate** = 0 and **Amount** = 0.
3. An accepted line gets its **Rate** from the plan's tiers, **Quality Status** = Accepted and a grade from the table below.
4. The added-water estimate is calculated for both accepted and rejected lines.

## 2. Grade thresholds

The grade follows the KEBS raw cow milk thresholds the code implements:

| Grade | Condition |
|---|---|
| Grade A | Butterfat >= 3.5% and SNF >= 8.5%, with a Normal organoleptic assessment |
| Grade B | Butterfat >= 3.0% and SNF >= 8.0% |
| Grade C | Below Grade B |

Any **Organoleptic Assessment** other than Normal (Abnormal Smell, Abnormal Color or Abnormal Taste) gives Grade C regardless of the readings. An empty assessment counts as Normal.

The grade is informational: the price comes from the plan's tiers, not from the grade. In the sample, Achieng Odhiambo with 3.2% butterfat and 8.2% SNF is Grade B and is paid the base price of Sh 45.00.

## 3. Automatic rejection rules

A rule rejects the line when `actual <operator> threshold` is true.

| Parameter | Taken from | Notes |
|---|---|---|
| Butterfat, SNF, Temperature, Acidity, Lactometer | The line's numeric readings | Skipped when the reading is 0 or empty |
| Alcohol Test, Clot on Boiling | The line's choice fields | Fail = 0, anything else = 1 |

With the sample plan, a lactometer reading of 24 triggers "Lactometer < 26" and the reason "Adulteration suspected: low lactometer reading". A failed alcohol test triggers "Failed alcohol test".

![Rejected line with the reason filled by the plan](../images/milk-collection-05-rejected-line.png)

## 4. Manual rejection

Tick **Is Rejected** on a line and enter a **Rejection Reason**. The reason is mandatory. Choose a **Rejection Code** if you want a classification: R01 Failed Alcohol Test, R02 Adulteration Detected, R03 High Acidity, R04 Abnormal Organoleptic, R05 Temperature Exceeded, R06 Below Minimum Quality or R99 Other. The code is a manual choice; the plan rules do not set it.

Rejected litres are excluded from the settlement and from the stock receipt, and are counted in **Total Rejected (Litres)** and the **Rejection Rate (%)** of the header.

## 5. Added-water estimate

When both **Lactometer Reading** and **Butterfat (%)** are above 0, the line's **Added Water (%)** is estimated from a corrected lactometer reading:

`CLR = 0.25 x lactometer + 0.2 x butterfat + 0.36`

If CLR is below 8.5 (the reference value for pure milk), added water = `(1 - CLR / 8.5) x 100`, rounded to two decimals; otherwise 0. The estimate is informational and does not reject a line by itself. Example: lactometer 24 and butterfat 4.2 give CLR 7.2, so added water is 15.29%.

## Verify

Save the collection and read the **Quality Grade**, **Quality Status**, **Rate** and **Rejection Reason** columns of each line. The header shows the rejected litres and rate.

## Common errors

| Message | Fix |
|---|---|
| Rejection Reason is required for rejected line {0}. | Enter a reason when you tick **Is Rejected**. |
