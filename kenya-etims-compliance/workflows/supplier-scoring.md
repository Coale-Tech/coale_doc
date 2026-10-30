---
title: Supplier Scoring
order: 40
---

# Supplier Scoring

The app gives each supplier a 0–100 eTIMS compliance score and a status. The score combines PIN verification, eTIMS registration, how many of the supplier's invoices KRA has on record, the share of returns, and whether you have paid the supplier. The weekly job `calculate_supplier_scores` writes the result to three read-only Supplier fields: **Compliance Score**, **eTIMS Compliance Status** and **Transmission Rate** ([Supplier custom fields](../reference/supplier-custom-fields.md)).

> **Defect, verified on this site:** the job crashes before it scores any supplier, so every supplier stays at `Unknown` / 0 / 0%. See [Known defect](#known-defect-the-job-fails) below.

## Goal

Rank suppliers by input-VAT risk so purchasing staff can spot those whose invoices may not be accepted by KRA.

## Prerequisites

- Suppliers are enabled and have a **Supplier Pin**. Suppliers without one are not scored.
- [Supplier PIN Verification](./supplier-pin-verification.md) and [reconciliation](./kra-purchase-pull.md#reconciliation) have populated **KRA PIN Verified** and the Purchase Invoice **KRA Match Status**. The score is only as good as these inputs.
- The Frappe scheduler is enabled.

## Steps

There is no button or page for scoring. The process is entirely scheduled.

1. The scheduler runs `kenya_etims_compliance.tasks.calculate_supplier_scores` **weekly** (`scheduler_events["weekly"]` in `hooks.py`).
2. The task calls `custom_methods.supplier_scoring.calculate_supplier_scores(limit=200)`. That function reads up to 200 Suppliers with `disabled = 0` and a Supplier Pin set, in no particular order.
3. For each supplier it computes the score below and writes **Compliance Score** and **eTIMS Compliance Status** with `update_modified=False`. **Transmission Rate** is written while the score is computed.
4. It commits, and the task logs "Supplier scoring: {'processed': n}" to the Frappe logger.
5. Open the supplier list (`/desk/supplier`) and filter on **eTIMS Compliance Status**, which is a standard filter. Or open the [eTIMS Supplier Compliance](../reports/etims-supplier-compliance.md) report.

![Supplier form showing eTIMS Compliance Status Unknown, Compliance Score 0 and Transmission Rate 0% (job has never succeeded)](../images/supplier-custom-fields-02-form.png)

## How the score is calculated

All counts use submitted (`docstatus = 1`) documents for the supplier.

| Component | Points | Rule (from `supplier_scoring.py`) |
|---|---|---|
| PIN verified | 0, 15 or 30 | If **KRA PIN Verified** is ticked: 30 when **PIN Verified Date** is no more than 30 days old, 15 when it is 31–90 days old, 0 when it is older, and 15 when there is no date. If **KRA PIN Verified** is not ticked: 0. |
| eTIMS registered | 0 or 25 | 25 if the supplier is registered (see the defect below). |
| Transmission rate | 0–25 | `round(rate × 0.25)`. The rate is the share of the supplier's Purchase Invoices whose **KRA Match Status** is `Matched` or `Mismatched`, as a percentage. With no invoices the rate is treated as 50 (no data, neutral), and **Transmission Rate** is not written. With invoices, the rate is stored in **Transmission Rate**. |
| Credit-note ratio | 1–10 | `round(score × 0.10)`. The ratio is return invoices / all invoices. A ratio up to 5% scores 100, up to 15% scores 70, up to 30% scores 40, and anything higher scores 10. With no invoices it scores 100. |
| Payment history | 5 or 10 | `round(score × 0.10)`. The score is 100 if any submitted Payment Entry exists with party type Supplier for this supplier, otherwise 50. |

The total is capped at 100 and mapped to a status:

| Score | eTIMS Compliance Status |
|---|---|
| 75 or more | Compliant |
| 50–74 | At Risk |
| 1–49 | Non-Compliant |
| 0 | Unknown |

Example: a new supplier with no invoices, no payments, PIN not verified and not registered scores 0 + 0 + 12 + 10 + 5 = 27, which gives **Non-Compliant**. The transmission component is `round(50 × 0.25)` = `round(12.5)`, which Python rounds half-to-even to 12.

## Known defect: the job fails

`calculate_supplier_scores` asks for the field `custom_etims_registered`. No such field exists on the Supplier; the real field is `custom_registered_in_etims`. Running the function on the documentation site raises:

```
OperationalError (1054, "Unknown column 'custom_etims_registered' in 'SELECT'")
```

The whole run aborts before the first supplier is written. On this site the Scheduled Job Type for the task has `last_execution` empty. Every Supplier therefore keeps the default **Unknown**, 0 and 0%. The [eTIMS Supplier Compliance](../reports/etims-supplier-compliance.md) report and any filter on **eTIMS Compliance Status** show the same values.

Two further effects follow from code once the column name is fixed:

- The eTIMS-registered component would read the correct flag, which you set by hand.
- The weekly [PIN re-verification job](./supplier-pin-verification.md#background-job-weekly-pin-re-verification) resets **KRA PIN Verified** to 0, so the PIN component would almost always be 0.

## How to verify

- In **Scheduled Job Log** (`/desk/scheduled-job-log`), filter **Scheduled Job Type** on `calculate_supplier_scores` and check the status is Complete, not Failed.
- On a supplier, **Compliance Score** is non-zero and **eTIMS Compliance Status** is not `Unknown`.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Every supplier shows `Unknown` / 0 | The job fails on the unknown column `custom_etims_registered` | Code fix in `supplier_scoring.py`: use `custom_registered_in_etims`. |
| A supplier is never scored | No Supplier Pin, or the supplier is disabled, or it falls outside the 200-supplier limit | Set the PIN. With more than 200 suppliers, some may be skipped each week, because the query has no ordering. |
| Transmission Rate stays 0% for a supplier with invoices | Reconciliation has not matched any of its invoices (**KRA Match Status** `Pending`/`Not in KRA`) | See [KRA Purchase Pull](./kra-purchase-pull.md). |

## Related pages

- [Supplier custom fields](../reference/supplier-custom-fields.md)
- [Supplier PIN Verification](./supplier-pin-verification.md)
- [eTIMS Supplier Compliance report](../reports/etims-supplier-compliance.md)
- [Compliance Score](../administration/compliance-score.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
