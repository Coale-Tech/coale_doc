---
title: Compliance Score
order: 60
---

# Compliance Score

The `eTIMS Compliance Score` DocType stores a monthly composite score for each branch that quantifies how well the business is meeting its eTIMS obligations. The monthly scheduler task `tasks.generate_compliance_score` creates the score for the **previous month**. You can also run it from the console (see [Running manually](#running-manually)). The computation is in `custom_methods/compliance_scoring.py` (`generate_monthly_score`).

The scheduler task calls `generate_monthly_score()` without a branch, so scheduled scores are always company-wide (branch empty). Per-branch scores exist only if you call the function with a `branch`. The site has six company-wide scores, all grade A, shown below.

![eTIMS Compliance Score list view](../images/etims-compliance-score-01-list.png)

## Score formula

The overall score is a weighted average of five component scores (each 0–100):

| Component | Weight | Measures |
|---|---|---|
| Transmission | 35% | % of flagged Sales and Purchase Invoices successfully transmitted to eTIMS |
| Reconciliation | 25% | % of KRA purchase register entries matched to local invoices |
| Filing Timeliness | 15% | Whether scoring is running before the 20th of the month (proxy for filing discipline) |
| Supplier Health | 15% | Average `custom_etims_compliance_score` of all active suppliers with a PIN |
| Error Rate | 10% | % of eTIMS Invoice Queue entries that succeeded on the first try (no retry) |

```
overall = transmission*0.35 + reconciliation*0.25 + supplier_health*0.15 + error_rate*0.10 + filing*0.15
```

## Grade thresholds

| Grade | Score |
|---|---|
| A | ≥ 90 |
| B | ≥ 75 |
| C | ≥ 60 |
| D | < 60 |

## Component logic

### Transmission (35%)

Counts all submitted SIs with `custom_update_invoice_in_tims = 1` (flagged for eTIMS) for the period. Divides the count where `custom_update_sales_to_etims = 1` by the total. Same logic for Purchase Invoices using `custom_update_purchase_in_tims = 1` and `custom_invoice_number > 0`. Returns 100 if no flagged invoices exist.

### Reconciliation (25%)

Counts `eTIMS Purchase Register Entry` records in the period. Divides the count where `match_status IN ('Matched', 'Matched (Auto-Created)')` by the total. Returns 100 if no register entries exist.

### Filing Timeliness (15%)

Returns 100 if `today.day <= 20`, else 70. The check uses the date the job runs, not the scored period, and reads no filing data. The scheduler runs on the first day of the month, so a scheduled score always gets 100 here.

> **Known issue:** Filing Timeliness is a stub (`_filing_timeliness_score`). It does not measure actual VAT filing.

### Supplier Health (15%)

Averages `custom_etims_compliance_score` for all active Suppliers with `custom_supplier_pin IS SET` and `custom_etims_compliance_score > 0`. Returns 50 if no such suppliers exist. Supplier Health does not filter by period or branch.

> **Known issue:** the weekly supplier-scoring job that fills `custom_etims_compliance_score` reads a Supplier field (`custom_etims_registered`) that does not exist on the site. Expect this component to stay at 50. See [Supplier compliance report](../reports/etims-supplier-compliance.md).

### Error Rate (10%)

Counts `eTIMS Invoice Queue` entries created in the period. Divides the count where `status = 'Sent'` AND `retry_count ≤ 1` (succeeded on first or second attempt, i.e. without significant retry) by the total. Returns 100 if no queue entries exist. Error Rate is not filtered by branch.

## Fields

| Field | Fieldname | Type | Description |
|---|---|---|---|
| **Period** | `period` | Data | `YYYY-MM` format, required |
| **Branch** | `branch` | Link → Tax Branch Office | Optional; blank for company-wide |
| **Generated On** | `generated_on` | Datetime | When the score was computed, read-only |
| **Grade** | `grade` | Select (A/B/C/D) | Computed grade, read-only |
| **Overall Score** | `overall_score` | Percent | Weighted total, read-only |
| **Transmission (35%)** | `transmission_score` | Percent | Read-only |
| **Reconciliation (25%)** | `reconciliation_score` | Percent | Read-only |
| **Filing Timeliness (15%)** | `filing_timeliness_score` | Percent | Read-only |
| **Supplier Health (15%)** | `supplier_health_score` | Percent | Read-only |
| **Error Rate (10%)** | `error_rate_score` | Percent | Read-only |
| **Description** | `description` | Small Text | Auto-generated human-readable summary, read-only |

## Naming

`format:{period}-{branch}`. With branch `00` the name is `2026-10-00`. Without a branch it is `2026-10-` (trailing dash). If a record with that name already exists, `generate_monthly_score` overwrites its values with `frappe.db.set_value` instead of creating a second record. So re-running for the same period updates the score in place.

## Permissions

| Role | Read | Write | Create | Delete | Report / Export / Print |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | No | No |
| eTIMS Auditor | Yes | No | No | No | Yes |

## Running manually

```bash
bench --site <site> execute kenya_etims_compliance.tasks.generate_compliance_score
```

To score a specific past month:

```python
from kenya_etims_compliance.custom_methods.compliance_scoring import generate_monthly_score
generate_monthly_score(period="2026-09", branch=None)
```

> **Unverified:** not run in this documentation pass (the scheduler is disabled on the site). The scoring reads only local data and calls no KRA endpoint.

## Related pages

- [eTIMS Compliance Score reference](../reference/etims-compliance-score.md)
- [Scheduled Jobs](scheduled-jobs.md) — monthly trigger
- [eTIMS Supplier Compliance report](../reports/etims-supplier-compliance.md) — supplier-level view
