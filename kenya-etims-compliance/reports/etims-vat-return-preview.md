---
title: eTIMS VAT Return Preview
order: 70
---

# eTIMS VAT Return Preview

A four-row summary for a VAT period:

- output VAT on Sales Invoices that KRA accepted,
- input VAT on Purchase Invoices that reconciliation matched to KRA records ("supported"),
- input VAT on all other Purchase Invoices ("at risk"),
- the net of output and supported input.

Use it before filing on iTax to see how much input VAT is backed by KRA data. It is a preview built from document totals, not a VAT return.

**Access:** System Manager, Accounts Manager. The eTIMS roles have no access.

![eTIMS VAT Return Preview report](../images/etims-vat-return-preview-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Month start | Beginning of the VAT period (usually the 1st of the month) |
| **To Date** | Date | Yes | Month end | End of the VAT period (usually the last day of the month) |
| **Company** | Link → Company | No | — | Restrict to one company. Without it, all companies are added together |

If either date is missing, the report returns no rows.

## Columns

| Column | Field | Description |
|---|---|---|
| **Category** | `category` | One of: `OUTPUT VAT (Sales)`, `INPUT VAT (Supported)`, `INPUT VAT (At Risk)`, `NET VAT PAYABLE` |
| **Tax Code** | `tax_code` | Always empty |
| **Taxable Amount** | `taxable_amount` | `base_grand_total − base_total_taxes_and_charges`, summed |
| **Rate %** | `tax_rate` | Fixed at 16 for the first three rows and empty for the net row. It is a label only; nothing is calculated from it |
| **Tax Amount** | `tax_amount` | `base_total_taxes_and_charges`, summed: all taxes and charges on the document, not only VAT |
| **Status** | `status` | `Transmitted` or `N pending` (output row), `KRA Matched`, `Not matched — may be rejected`, `Due by 20th` |
| **Invoices** | `count` | Number of invoices in the category; blank for the net row |

## Rows produced

The report always returns these four rows when both dates are set:

1. **OUTPUT VAT (Sales).** Submitted Sales Invoices in the period with **Update Invoice In TIMS** (`custom_update_invoice_in_tims`) ticked. Only those with **Registered In TIMs** (`custom_update_sales_to_etims`) ticked, i.e. accepted by KRA, count in the amounts and in **Invoices**. If any are not yet registered, **Status** shows `N pending`. Their VAT is **not** included, so the output VAT is understated until they are sent.

2. **INPUT VAT (Supported).** Submitted Purchase Invoices in the period whose `custom_kra_match_status` is `Matched`.

3. **INPUT VAT (At Risk).** Every other submitted Purchase Invoice in the period: `Pending`, `Mismatched`, `Not in KRA`, **and invoices never reconciled** (empty status). Purchase Invoices are not filtered on their eTIMS flag, so purchases you never sent to eTIMS are included.

4. **NET VAT PAYABLE.** Tax amount = output tax − supported input tax. Taxable amount = output taxable − supported taxable.

Credit notes and debit notes are included with their own (negative) totals, so they net off.

## VAT calculation

```
output_taxable = sum(base_grand_total − base_total_taxes_and_charges) for transmitted SIs
output_tax     = sum(base_total_taxes_and_charges) for transmitted SIs

supported_input_taxable = sum(base_grand_total − base_total_taxes_and_charges) for matched PIs
supported_input_tax     = sum(base_total_taxes_and_charges) for matched PIs

net_vat = output_tax − supported_input_tax
```

At-risk input VAT does not reduce the net figure.

## Summary cards

| Card | Value | Indicator |
|---|---|---|
| **Output VAT** | Tax amount of row 1 | none |
| **Supported Input VAT** | Tax amount of row 2 | green |
| **At-Risk Input VAT** | Tax amount of row 3 | red |
| **Net VAT Payable** | Tax amount of row 4 | blue |

## Chart

Bar chart with three bars: **Output VAT**, **Supported Input** and **At-Risk Input** (tax amounts of rows 1–3).

## Limitations

- The tax amount is the document's total taxes and charges. Withholding or other non-VAT charges in the taxes table are counted as VAT.
- Zero-rated, exempt and 8% sales are not separated. The fixed 16 in **Rate %** does not reflect them.
- The report does not look at the eTIMS tax codes (A–E); see [eTIMS PLU Report](etims-plu-report.md) for a per-code view of sales.

## Related pages

- [eTIMS Income/Expense Validation](etims-income-expense-validation.md)
- [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md) — `send_deadline_reminders` emails a reminder 5 and 1 days before the 20th
