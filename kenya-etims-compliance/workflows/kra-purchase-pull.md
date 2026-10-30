---
title: KRA purchase pull and reconciliation
order: 20
---

# KRA purchase pull and reconciliation

## Goal

Bring purchases that suppliers have reported to KRA into ERPNext, and reconcile them against your own Purchase Invoices. The app has two independent pull paths, plus a reconciliation job:

| Path | Trigger | Creates |
|---|---|---|
| Manual search | **Search Purchases** on eTIMS Purchase Information | [eTIMS Purchase Invoice](../reference/etims-purchase-invoice.md) with items, plus a draft ERPNext Purchase Invoice |
| Scheduled pull | `tasks.fetch_purchase_transactions`, cron `*/15 * * * *` | [eTIMS Purchase Register Entry](../reference/etims-purchase-register-entry.md) (header only) |
| Reconciliation | `tasks.run_reconciliation_task` (daily), or **Run Reconciliation** on the report | Match statuses on register entries and Purchase Invoices, plus an eTIMS Reconciliation Log |

> **Unverified:** not exercised (production device). The only TIS device on the documentation site is in Production mode, so no KRA call was made for this page. All KRA-side behaviour below comes from the code.

## Prerequisites

- An active TIS device for your branch (see [eTIMS Settings](../getting-started/etims-settings.md)).
- To use the manual path: System Manager or Sales User (the only roles on eTIMS Purchase Information).

## Manual search

1. Open `/desk/etims-purchase-information/new`.

   ![eTIMS Purchase Information](../images/kra-purchase-pull-01-purchase-information.png)

2. Set **From Date and Time**. KRA returns purchases recorded after this moment (`lastReqDt`).
3. Click **Search Purchases**. The server posts `selectTrnsPurchaseSalesList` and then:
   - **Error**: shows KRA's message.
   - **Empty**: shows "No purchases found for this date range. Try an earlier date."
   - **Data**: for each purchase whose `spplrInvcNo` is not already stored as `supplier_invoice_number`, it creates or registers missing Items (`eTIMS.map_new_item`) and inserts an eTIMS Purchase Invoice. That insert creates the Supplier if needed and a **draft** Purchase Invoice flagged `custom_purchase_is_from_etims = 1` with `update_stock = 1`.
   - It saves the form with **Last Search Date and Time** = now and shows "Purchase search completed".

   The message dialog is always green, even for errors. Read the title ("Success" / "Error").
4. Click **View Purchase Invoices** (or open `/desk/etims-purchase-invoice`) to review the records.

   ![eTIMS Purchase Invoice list](../images/purchase-invoice-sync-03-etims-invoice-list.png)

5. Open each generated Purchase Invoice, check items, rates and taxes, and submit it. Because `custom_update_purchase_in_tims` is not set on these PIs, submitting them does not send them back to KRA (see [Purchase Invoice sync](purchase-invoice-sync.md)).

## Scheduled pull

`tasks.fetch_purchase_transactions` runs every 15 minutes (its docstring says "Daily"):

1. It reads `last_search_date_and_time` with `frappe.db.get_single_value("eTIMS Purchase Information", ...)`. The DocType is not actually single (its JSON uses `is_single` instead of `issingle`), so this returns nothing and the job always falls back to `20260101000000`. Nothing ever advances this value, so every run requests everything since 1 January 2026.
2. It posts `selectTrnsPurchaseSalesList`.
3. For each row it inserts a register entry, unless one with the same `supplier_pin` + `kra_invoice_number` exists, mapping these values: `spplrTin` → Supplier PIN, `spplrNm` → Supplier Name, `spplrInvcNo` → KRA Invoice Number, `salesDt` → Invoice Date, `totAmt` → Total Amount, `totTaxAmt` → Tax Amount, `totItemCnt` → Item Count. It also sets Fetch Date = now and Match Status = `Pending`. Permissions are ignored. `branch` and `etims_purchase_invoice` are never set.

Review the entries at `/desk/etims-purchase-register-entry`:

![Register entry list (one sandbox entry created by hand)](../images/kra-purchase-pull-02-register-list.png)

The entry shown was inserted by hand with a dummy PIN. On the documentation site the scheduled job last ran on 2026-10-01 and stored no entries.

## Reconciliation

`tasks.run_reconciliation_task` runs daily and calls `reconciliation.run_reconciliation(period=<previous month YYYY-MM>, branch=None)`:

1. Submitted PIs in the period with `custom_purchase_is_from_etims = 1` are set to `custom_kra_match_status = Matched`.
2. It loads register entries with `invoice_date` in the period (and `branch`, if one was given) and submitted local PIs with `posting_date` in the period (and `custom_tax_branch_office`).
3. Entries already `Matched` or `Matched (Auto-Created)` are counted as matched. For each remaining entry it looks for candidate PIs that are not yet matched, whose **`tax_id`** equals the entry's `supplier_pin`, and whose date is within 2 days. The candidate with the smallest |`base_grand_total` − `total_amount`| wins:
   - |variance| ≤ 1: the entry becomes `Matched` and the PI `Matched` (variance 0).
   - Otherwise: the entry becomes `Amount Mismatch`, the PI `Mismatched`, and the PI's `custom_kra_variance_amount` = variance.
   - No candidate: the entry becomes `Missing Locally`.
4. Local PIs left unmatched (and not already `Matched`) are set to `Not in KRA`.
5. It inserts an **eTIMS Reconciliation Log** with the period, branch, run date/user, totals, match rate and total variance, then commits.

The report [eTIMS Purchase Reconciliation](../reports/etims-purchase-reconciliation.md) has a **Run Reconciliation** button. It calls the whitelisted `run_reconciliation_manual`, which requires create permission on eTIMS Reconciliation Log, and shows "Reconciliation: {matched} matched, {mismatched} mismatched, {missing_locally} missing locally, {not_in_kra} not in KRA".

> **Warning:** Reconciliation writes `Not in KRA` onto every unmatched submitted Purchase Invoice in the period. It was not run for this page.

To accept a mismatch, tick **Variance Accepted** on the register entry and enter a reason, or call `reconciliation.accept_variance(entry_name, reason)`. The API path does not record who accepted.

`reconciliation.reconcile_credit_notes` (which matches negative KRA entries to `is_return` PIs on the same date) is not called anywhere.

## How to verify

- Manual path: new eTIMS Purchase Invoice records appear, each with **ERPNext Purchase Invoice** filled in.
- Scheduled path: new register entries with Match Status `Pending`.
- Reconciliation: a new eTIMS Reconciliation Log, and Match Status values on the entries and on PI **KRA Match Status**.

## Common errors

| Message | Cause |
|---|---|
| "No purchases found for this date range. Try an earlier date." | KRA has no purchases after **From Date and Time**. |
| "An error occurred on TIS server!" | Validation or missing-record error while processing; see the Error Log titled "eTIMS: Purchase Sales Request failed". |
| Error Log "eTIMS: Purchase Item Processing failed" | An item in KRA's data could not be created or mapped. |
| Error Log "eTIMS: Purchase invoice processing error" | The draft ERPNext PI could not be saved (for example, a missing Item or tax template). The eTIMS Purchase Invoice insert is rolled back. |
| PIs marked `Not in KRA` that suppliers did report | Matching uses PI `tax_id`, not the supplier's eTIMS PIN, plus a ±2-day date window. Make sure `tax_id` is filled in. |
