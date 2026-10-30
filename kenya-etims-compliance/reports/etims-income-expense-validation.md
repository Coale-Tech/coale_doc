---
title: eTIMS Income/Expense Validation
order: 10
---

# eTIMS Income/Expense Validation

Lists every submitted Sales Invoice and Purchase Invoice in a date range, with an eTIMS status and a **Backed** flag. The summary cards compare total income and expenses with the "backed" amounts.

**Access:** System Manager, Accounts Manager.

> **Important:** "Backed" and the eTIMS invoice number do **not** prove KRA acceptance. `custom_invoice_number` is the local eTIMS invoice sequence number (`invcNo`). The app assigns it in the `on_update` hook (`insert_invoice_number`) the first time the document is saved, before anything is sent to KRA. For Sales Invoices that happens only when **Update Invoice In TIMS** is ticked. For Purchase Invoices it happens on every save, whether the eTIMS flag is ticked or not. For KRA acceptance of sales, use **eTIMS Status** = `Success` on Sales Invoice rows.

![eTIMS Income/Expense Validation report with filter bar and summary cards](../images/etims-income-expense-validation-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Today − 1 month | Start of the posting-date range |
| **To Date** | Date | Yes | Today | End of the posting-date range |
| **Company** | Link → Company | No | — | Restrict to one company; leaves all companies when blank |
| **Branch** | Link → Tax Branch Office | No | — | Restrict to one branch (matches `custom_tax_branch_office` on the invoice) |
| **eTIMS Status** | Select | No | All | `All`, `Success`, `Pending`, `Not Required`. Applied as database filters (see below) |

## Columns

| Column | Field | Description |
|---|---|---|
| **Type** | `document_type` | `Sales Invoice` or `Purchase Invoice` |
| **Document** | `document` | Dynamic link to the source document |
| **Date** | `posting_date` | Posting date of the document |
| **Party** | `party` | Customer (sales) or Supplier (purchases) |
| **Amount** | `amount` | `base_grand_total` — total including taxes in company currency |
| **Tax** | `tax_amount` | `base_total_taxes_and_charges` — total tax in company currency |
| **eTIMS Status** | `etims_status` | `Not Required`, `Pending`, or `Success` (see logic below) |
| **eTIMS Invoice #** | `invoice_number` | `custom_invoice_number`: the eTIMS invoice sequence number assigned on first save |
| **Backed** | `backed` | `Yes` if `custom_invoice_number` is set and non-zero, otherwise `No` |

## Status calculation logic

The status comes from `_get_status(flag_in, flag_out)`: `Not Required` when `flag_in` is not set, `Success` when both are set, `Pending` otherwise.

| Document | `flag_in` | `flag_out` |
|---|---|---|
| Sales Invoice | **Update Invoice In TIMS** (`custom_update_invoice_in_tims`) | **Registered In TIMs** (`custom_update_sales_to_etims`), ticked after KRA accepts the invoice |
| Purchase Invoice | `custom_update_purchase_in_tims` | `custom_invoice_number > 0` |

Because a Purchase Invoice gets its invoice number on first save, a flagged Purchase Invoice shows `Success` even if KRA rejected it or it was never sent. The purchase status therefore does not reflect transmission. Use [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md) for KRA-backed purchases.

### How the eTIMS Status filter is applied

| Filter value | Sales Invoice condition | Purchase Invoice condition |
|---|---|---|
| `All` or empty | none | none |
| `Success` | flag in = 1 and registered = 1 | flag in = 1 and `custom_invoice_number > 0` |
| `Pending` | flag in = 1 and registered = 0 | flag in = 1 and `custom_invoice_number` in (0, empty) |
| `Not Required` | flag in = 0 | flag in = 0 or empty |

The Python code also handles a `Failed` value, with the same conditions as `Pending`. The filter's options do not include `Failed`, so you cannot select it.

## Summary cards

| Card | Value |
|---|---|
| Total Income | Sum of `base_grand_total` for all Sales Invoice rows |
| Backed Income | Sum of `base_grand_total` for Sales Invoice rows where `backed = Yes` |
| Total Expenses | Sum of `base_grand_total` for all Purchase Invoice rows |
| Backed Expenses | Sum of `base_grand_total` for Purchase Invoice rows where `backed = Yes` |
| Compliance % | `(backed_income + backed_expenses) / (total_income + total_expenses) × 100`, red below 70%, orange 70–90%, green ≥ 90% |

## Chart

Donut chart of the row count by **Backed** (`Backed`, `Not Backed`).

## Row limit

Each document type is limited to 5,000 rows, newest posting date first. Older rows beyond that limit are dropped silently and are missing from the totals. Narrow the date range for large periods.

## Sample output

The screenshot comes from the documentation site, with customer names masked. Note these rows:

- **Row 7:** a sale accepted by KRA (`Success`) but with invoice number 0, so **Backed** is `No`.
- **Row 8:** a Purchase Invoice that is not flagged for eTIMS (`Not Required`) but already has invoice number 1, so **Backed** is `Yes`.

Both rows show that **Backed** does not track KRA acceptance.

## Related pages

- [eTIMS VAT Return Preview](etims-vat-return-preview.md) — monthly tax summary using similar data
- [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md) — deeper view of purchase invoice matching
- [Scheduled Jobs](../administration/scheduled-jobs.md) — how failed transmissions are retried
