---
title: Laboratory samples
order: 60
---

A [Milk Lab Sample](../reference/milk-lab-sample.md) records the laboratory results for a supplier, route, tanker or product sample. Each test row is compared with the acceptable range of its [Milk Quality Parameter](../reference/milk-quality-parameter.md) and the sample gets an overall Pass or Fail. Samples are a record of laboratory findings; they do not change the grade or price of a collection.

## Prerequisites

- Quality parameters with their acceptable ranges (below).
- Optionally the [Milk Collection](milk-collection-and-quality.md) and supplier the sample came from.

## 1. Define parameters

Open `/desk/milk-quality-parameter` and add one row per test: **Parameter Name**, **Unit of Measure**, **Category**, **Test Method**, **KEBS Minimum** and **KEBS Maximum**. A limit of 0 means no limit on that side.

![Milk Quality Parameter list](../images/milk-quality-parameter-01-list.png)

![Milk Quality Parameter form](../images/milk-quality-parameter-02-form.png)

The sample set has Butterfat (min 3.25), Solids-Not-Fat (min 8.25), Titratable Acidity (0.13 to 0.18), Alcohol Stability (68%) (min 1, unit `pass=1`) and Antibiotic Residue.

## 2. Record the sample

Open `/desk/milk-lab-sample` and choose **Add Milk Lab Sample**.

1. Choose the **Sample Type** (Individual Supplier, Composite Route, Tanker or Product), the **Collection Center**, the **Sample Date** and, optionally, the **Source Collection**, **Source Supplier Profile** and **Analyst**.
2. In **Tests**, add a row per test: pick the **Test Parameter**; the method and acceptable range are fetched from it. Enter the **Result Value**.
3. Save. Each row's result becomes Pass or Fail and the **Overall Result** is set.
4. Submit when the results are final. The status becomes **Results Received**.

![Milk Lab Sample list](../images/milk-lab-sample-02-list.png)

![Submitted Milk Lab Sample](../images/milk-lab-sample-01-form.png)

## How results are evaluated

- A row with no result stays blank, and the overall result is Pending.
- A value below **Min Acceptable** or above **Max Acceptable** is Fail; otherwise Pass. A limit of 0 is not applied.
- Overall result: Pending if there are no rows or any row has no result; Fail if any row fails; otherwise Pass.

Sample `MLS-2026-0001` (Kipchoge Mutai, collection `MCL-2026-0004`): butterfat 4.15 Pass, SNF 7.6 Fail (minimum 8.25), acidity 0.15 Pass, alcohol stability 1 Pass, so the overall result is Fail.

## Cancel

**Cancel** sets the status to **Cancelled**. The Quality Lab User role can create and submit samples; cancelling needs a role with the cancel right (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
