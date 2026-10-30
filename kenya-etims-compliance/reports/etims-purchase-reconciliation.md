---
title: eTIMS Purchase Reconciliation
order: 40
---

# eTIMS Purchase Reconciliation

Shows the purchases KRA holds for you (`eTIMS Purchase Register Entry`, pulled by the `fetch_purchase_transactions` job) next to your local Purchase Invoices, using the statuses that the reconciliation engine wrote. The report itself only reads. Matching is done by the engine, which you start with the **Run Reconciliation** button or which runs daily.

**Access:** System Manager, Accounts Manager.

![eTIMS Purchase Reconciliation report](../images/etims-purchase-reconciliation-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Today − 1 month | Start of the range: `invoice_date` on KRA entries, `posting_date` on local Purchase Invoices |
| **To Date** | Date | Yes | Today | End of the date range |
| **Status** | Select | No | — | `Pending`, `Matched`, `Matched (Auto-Created)`, `Amount Mismatch`, `Missing Locally`, `Not in KRA`, `Review Required` |
| **Branch** | Link → Tax Branch Office | No | — | Restrict to one branch (`branch` on the entry, `custom_tax_branch_office` on the invoice) |

### How the Status filter behaves

- **Empty:** you get all KRA entries in the range, plus local Purchase Invoices whose `custom_kra_match_status` is `Not in KRA`.
- **Any value:** you get only KRA entries with that `match_status`. Local rows are left out.
- **`Not in KRA`:** returns **no rows**. No register entry has that status, and local rows are left out whenever a status is selected. To see local-only invoices, clear the filter and look at rows with **Source** = `Local`.
- **`Matched (Auto-Created)`** and **`Review Required`:** no code in the app sets these on an entry, so they return rows only if someone set the status by hand.

## Columns

| Column | Field | Description |
|---|---|---|
| **Source** | `source` | `KRA` for register entries; `Local` for Purchase Invoices marked `Not in KRA` |
| **KRA Invoice #** | `kra_invoice_number` | Supplier's invoice number as reported by KRA; empty for Local rows |
| **Supplier PIN** | `supplier_pin` | PIN from KRA (KRA rows) or the invoice **Tax ID** (Local rows) |
| **Supplier** | `supplier_name` | Supplier name from KRA (KRA rows) or the Supplier link (Local rows) |
| **Date** | `invoice_date` | KRA invoice date (KRA rows) or posting date (Local rows) |
| **KRA Amount** | `kra_amount` | `total_amount` of the entry; 0 for Local rows |
| **Local PI** | `local_pi` | `matched_purchase_invoice` of the entry, or the invoice itself for Local rows |
| **Local Amount** | `local_amount` | `base_grand_total` of that invoice; 0 when the entry has no matched invoice |
| **Variance** | `variance` | KRA rows: the entry's `variance_amount` (local − KRA when the status is `Amount Mismatch`, 0 when matched). Local rows: the invoice total |
| **Status** | `match_status` | Entry `match_status`, or `Not in KRA` for Local rows |

Limits: 5,000 KRA rows and 2,000 Local rows, newest first.

## Match status values

These are the entry statuses. See [Reconciliation](../administration/reconciliation.md) for who sets each one.

| Status | Meaning |
|---|---|
| `Pending` | Fetched from KRA, not reconciled yet |
| `Matched` | A local invoice has the same Tax ID, a posting date within 2 days, and an amount within 1 |
| `Matched (Auto-Created)` | Not set by app code; counted as matched |
| `Amount Mismatch` | Closest candidate differs by more than 1 |
| `Missing Locally` | No local invoice with the same Tax ID within 2 days |
| `Not in KRA` | Local rows only: invoices the engine could not pair with any KRA entry |
| `Review Required` | Not set by app code |

## Matching algorithm

The matching rules (Tax ID equal to the KRA supplier PIN, date within 2 days, closest amount wins, tolerance 1) are described step by step in [Reconciliation](../administration/reconciliation.md#matching-algorithm). The engine always works on whole calendar months. The report's date range only filters what you see.

## Run Reconciliation button

The report's toolbar button **Run Reconciliation** calls `kenya_etims_compliance.custom_methods.reconciliation.run_reconciliation_manual` without arguments. It reconciles the **previous calendar month** for all branches, whatever filters you have set. It needs `create` permission on eTIMS Reconciliation Log (System Manager or eTIMS Administrator). When the run finishes, a message shows the counts and the report refreshes. The daily job `run_reconciliation_task` does the same. Each run inserts a new [eTIMS Reconciliation Log](../reference/etims-reconciliation-log.md).

> **Unverified:** The button was not clicked on the documentation site. The engine only works on local records and makes no KRA call.

## Summary cards

| Card | Value |
|---|---|
| Total Entries | Total rows in the result |
| Matched | Count of `Matched` or `Matched (Auto-Created)` rows |
| Amount Mismatch | Count of `Amount Mismatch` rows |
| Missing Locally | Count of `Missing Locally` rows |
| Not in KRA | Count of `Not in KRA` rows |
| Total Variance | Sum of absolute variance values |

## Related pages

- [eTIMS Reconciliation Log](../reference/etims-reconciliation-log.md) — each run writes a log record
- [Reconciliation](../administration/reconciliation.md) — how the engine works and how to run it manually
- [KRA Purchase Pull](../workflows/kra-purchase-pull.md) — how purchase data arrives from KRA
