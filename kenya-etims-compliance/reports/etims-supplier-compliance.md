---
title: eTIMS Supplier Compliance
order: 60
---

# eTIMS Supplier Compliance

Lists each enabled supplier with a KRA PIN, showing:

- the compliance status and score stored on the Supplier by the weekly scoring job,
- the PIN verification flag and the transmission rate,
- the count and value of submitted Purchase Invoices whose KRA match status is not `Matched`.

Use it to find suppliers whose purchases are not backed by KRA records.

**Access:** System Manager, Accounts Manager, Purchase Manager.

![eTIMS Supplier Compliance report](../images/etims-supplier-compliance-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **Status** | Select | No | — | Filter to `Compliant`, `At Risk`, `Non-Compliant`, or `Unknown` |

There is no date filter. The report reflects the values currently stored on enabled Suppliers that have `custom_supplier_pin` set. Rows are ordered by score, lowest first.

## Columns

| Column | Field | Description |
|---|---|---|
| **Supplier** | `supplier` | Link to Supplier |
| **PIN** | `supplier_pin` | Supplier KRA Tax PIN (`custom_supplier_pin`) |
| **Status** | `status` | `custom_etims_compliance_status`: `Compliant`, `At Risk`, `Non-Compliant`, or `Unknown` |
| **Score** | `score` | `custom_etims_compliance_score` (0–100) as last written by the weekly scoring job; 0 when empty |
| **PIN Verified** | `pin_verified` | `custom_kra_pin_verified`, set by the weekly `verify_supplier_pins` job or the **Verify KRA PIN** button |
| **Transmission %** | `transmission_rate` | `custom_etims_transmission_rate`, written by the scoring job: the share of the supplier's submitted Purchase Invoices whose `custom_kra_match_status` is `Matched` or `Mismatched` |
| **Open PIs** | `open_invoices` | Count of the supplier's submitted Purchase Invoices whose `custom_kra_match_status` is not `Matched` and not empty |
| **Exposure (KES)** | `total_exposure` | Sum of `base_grand_total` of those invoices |

Invoices whose match status is still empty (never reconciled) are not counted as open. Invoices with `Pending`, `Mismatched` or `Not in KRA` are counted.

## Where the status and score come from

The report does not calculate the score. It reads the values that `custom_methods/supplier_scoring.py` `calculate_supplier_scores(limit=200)` writes every week (see [Scheduled jobs](../administration/scheduled-jobs.md) and [Supplier scoring](../workflows/supplier-scoring.md)). The score is the sum of:

| Component | Points |
|---|---|
| PIN verified | 30 if `custom_kra_pin_verified_date` is within 30 days; 15 if within 90 days; 15 if verified with no date; 0 otherwise |
| eTIMS registered | 25 if the Supplier's `custom_etims_registered` is set |
| Transmission rate | `round(rate × 0.25)`. The rate is 50 when the supplier has no submitted Purchase Invoices |
| Credit-note ratio | `round(s × 0.10)`, where s = 100 if returns ≤ 5% of invoices, 70 if ≤ 15%, 40 if ≤ 30%, else 10. s = 100 when there are no invoices |
| Payment history | `round(s × 0.10)`, where s = 100 if the supplier has any submitted Payment Entry, else 50 |

The total is capped at 100. The status is derived from the score:

| Score | Status |
|---|---|
| 75 or more | `Compliant` |
| 50 to 74 | `At Risk` |
| 1 to 49 | `Non-Compliant` |
| 0 | `Unknown` |

The report shows `Unknown` for suppliers whose status field is empty, i.e. never scored.

> **Known issue:** The scoring job reads a Supplier field `custom_etims_registered`, which the app never creates. On the documentation site, `frappe.db.has_column("Supplier", "custom_etims_registered")` returns false. The checkbox the app actually has is `custom_registered_in_etims`. As a result the weekly job is expected to fail with a database error before scoring any supplier, and status and score stay empty, shown as `Unknown` and 0. **Unverified:** the scheduler is disabled on the documentation site, so the failure was not observed in a job log.

## Summary cards

| Card | Value |
|---|---|
| Total Suppliers | Total rows returned |
| Compliant | Count with status `Compliant` |
| At Risk | Count with status `At Risk` |
| Non-Compliant | Count with status `Non-Compliant` |
| Total Exposure | Sum of `total_exposure` across all suppliers |

## Chart

Donut chart of Compliant, At Risk, Non-Compliant and Unknown counts.

## Sample output

The screenshot was taken on the documentation site. No scored suppliers exist there, so the report shows its empty state.

## Related pages

- [Supplier PIN Verification](../workflows/supplier-pin-verification.md) — how PINs are verified
- [Supplier Scoring](../workflows/supplier-scoring.md) — how the score is calculated
- [Compliance Score](../administration/compliance-score.md) — overall monthly compliance score
