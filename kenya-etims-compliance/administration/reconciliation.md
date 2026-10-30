---
title: Reconciliation
order: 70
---

# Reconciliation

Purchase reconciliation compares two sets of records:

- KRA's view of your purchases: [eTIMS Purchase Register Entry](../reference/etims-purchase-register-entry.md) records, pulled every 15 minutes by `fetch_purchase_transactions`.
- Your submitted Purchase Invoices.

It marks both sides with a match status and writes one [eTIMS Reconciliation Log](../reference/etims-reconciliation-log.md) per run. The code is in `custom_methods/reconciliation.py`.

![eTIMS Reconciliation Log list](../images/etims-reconciliation-log-01-list.png)

## When it runs

| How | Period | Branch | Permission check |
|---|---|---|---|
| Daily scheduler job `tasks.run_reconciliation_task` | Previous calendar month | All | None (runs as scheduler) |
| **Run Reconciliation** button on the [eTIMS Purchase Reconciliation](../reports/etims-purchase-reconciliation.md) report | Previous calendar month (the button passes no arguments) | All | `create` on eTIMS Reconciliation Log |
| `bench --site <site> execute kenya_etims_compliance.custom_methods.reconciliation.run_reconciliation --kwargs "{'period': '2026-04', 'branch': '00'}"` | Any `YYYY-MM` | Optional | None |

The button calls `run_reconciliation_manual`. It shows "Reconciliation: {matched} matched, {mismatched} mismatched, {missing_locally} missing locally, {not_in_kra} not in KRA" and refreshes the report.

Every run inserts a new log; earlier logs are not updated. Because the daily job always processes the previous month, you get one log per day for the same period until the month changes.

## Matching algorithm

`run_reconciliation(period=None, branch=None)`:

1. **Period.** If no period is given, uses last month. The date range runs from the first to the last day of the month.
2. **Pre-match auto-created invoices.** Submitted Purchase Invoices in the range with `custom_purchase_is_from_etims = 1` (created from KRA data) get `custom_kra_match_status = Matched`. Their register entries are not counted at this point, so they are not counted twice.
3. **Load KRA entries.** Loads all register entries with `invoice_date` in the range, filtered by `branch` when one is given.
4. **Load local invoices.** Loads submitted Purchase Invoices with `posting_date` in the range, filtered by `custom_tax_branch_office` when a branch is given.
5. **Match each KRA entry.**
   - An entry already `Matched` or `Matched (Auto-Created)` is counted as matched. Its `matched_purchase_invoice` is reserved and the entry is skipped.
   - Otherwise the candidates are local invoices not yet reserved whose **Tax ID** (`tax_id`) equals the entry's `supplier_pin` and whose `posting_date` is within 2 days of `invoice_date`.
   - No candidates: the entry becomes `Missing Locally`.
   - Otherwise the candidate with the smallest absolute difference `base_grand_total − total_amount` wins. The list is first sorted by date difference, but it is then re-sorted by amount only, so amount decides.
   - Difference of 1 or less: the entry becomes `Matched`, its `variance_amount` is 0, and the invoice becomes `Matched`.
   - Difference greater than 1: the entry becomes `Amount Mismatch` with `variance_amount` set to the signed difference. The invoice becomes `Mismatched` with `custom_kra_variance_amount` set.
   - In both cases the entry's `matched_purchase_invoice` is set and the invoice is reserved.
6. **Invoices not in KRA.** Any loaded invoice that was not reserved and is not already `Matched` gets `custom_kra_match_status = Not in KRA`.
7. **Log.** Inserts the eTIMS Reconciliation Log:
   - `match_rate = matched / total_kra_entries × 100`, rounded to 1 decimal.
   - `total_variance` is the sum of absolute mismatch differences.
   - `run_by` is the session user (the scheduler user for the daily job).

The supplier is matched on the Purchase Invoice **Tax ID** field, not on the Supplier's `custom_supplier_pin`. ERPNext fills Tax ID from the Supplier's own **Tax ID**. Make sure each Supplier's Tax ID holds the KRA PIN, or every entry ends up `Missing Locally`.

Amounts are compared in company currency (`base_grand_total`) against KRA's `totAmt`.

## Match status values

On the eTIMS Purchase Register Entry (`match_status`):

| Status | Set by | Meaning |
|---|---|---|
| `Pending` | `fetch_purchase_transactions` on insert | Not reconciled yet |
| `Matched` | Matching step | A local invoice agrees on Tax ID, date within 2 days, and amount within 1 |
| `Matched (Auto-Created)` | Not set by any code in the app | Counted as matched wherever it appears |
| `Amount Mismatch` | Matching step | Best candidate found, but the amount differs by more than 1 |
| `Missing Locally` | Matching step | No local invoice with the same Tax ID within 2 days |
| `Review Required` | Not set by any code in the app | Available for manual use |

On the Purchase Invoice (`custom_kra_match_status`, read-only, options `Pending`, `Matched`, `Mismatched`, `Not in KRA`):

| Status | Set by |
|---|---|
| `Matched` | Pre-match of auto-created invoices, or the matching step |
| `Mismatched` | Matching step, for an `Amount Mismatch` entry |
| `Not in KRA` | Step 6 |

Entries in `Amount Mismatch` or `Missing Locally` are matched again on every run, so they can move to `Matched` once you fix the invoice. Only `Matched` entries are skipped.

## Accepting a variance

`accept_variance(entry_name, reason)` is a whitelisted method. No button calls it, so you call it yourself, e.g. from the browser console on a Desk page:

```javascript
frappe.call({
  method: "kenya_etims_compliance.custom_methods.reconciliation.accept_variance",
  args: { entry_name: "<eTIMS Purchase Register Entry name>", reason: "Rounding difference confirmed with supplier" }
})
```

It requires `write` permission on eTIMS Purchase Register Entry. It sets only `variance_accepted = 1` and `variance_reason` on the entry. It does **not** change `match_status`, so the entry still counts as a mismatch in the next log and in the report. The `accepted_by` and `accepted_on` fields on the entry are not filled.

## Credit notes

`reconcile_credit_notes(period=None, branch=None)` matches KRA entries with a negative `total_amount` against submitted return Purchase Invoices (`is_return = 1`). A pair matches when the Tax ID is equal, the date is the same day, and the absolute amounts differ by 1 or less. It returns `matched`, `orphaned_kra` and `orphaned_local` counts. No scheduler job, button or other code calls it. Run it with `bench execute` if you need it. See [Credit notes and returns](../workflows/credit-notes-and-returns.md).

## Related pages

- [eTIMS Reconciliation Log reference](../reference/etims-reconciliation-log.md)
- [eTIMS Purchase Reconciliation report](../reports/etims-purchase-reconciliation.md)
- [KRA purchase pull](../workflows/kra-purchase-pull.md)
- [Compliance score](compliance-score.md): the reconciliation component uses the same match statuses
