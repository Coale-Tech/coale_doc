---
title: eTIMS PLU Report
order: 30
---

# eTIMS PLU Report

Totals the lines of submitted Sales Invoices that have **Update Invoice In TIMS** (`custom_update_invoice_in_tims`) ticked, grouped by item and KRA tax code. PLU means Price Look-Up. The report is a per-item sales summary for the period; it does not send anything to KRA.

**Access:** System Manager, eTIMS Administrator, eTIMS Auditor.

> **Unverified:** Whether KRA requires a PLU register in this exact form is not stated anywhere in the app code.

![eTIMS PLU Report](../images/etims-plu-report-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Month start | Start of the posting-date range |
| **To Date** | Date | Yes | Today | End of the posting-date range |
| **Company** | Link → Company | No | User default company | Restrict to one company |
| **Branch** | Link → Tax Branch Office | No | — | Restrict to one branch (matches **Tax Branch Office**, `custom_tax_branch_office`, on the Sales Invoice) |

## Columns

| Column | Field | Description |
|---|---|---|
| **Item Code** | `item_code` | ERPNext Item code (link to Item) |
| **Item Name** | `item_name` | Item description from the Sales Invoice Item row |
| **Qty Sold** | `qty_sold` | Sum of `ABS(qty)` for all matching invoice lines; absolute value because credit note lines are negative |
| **Total Amount** | `total_amount` | Sum of `ABS(base_amount)` — gross line amount in company currency |
| **Tax Code** | `tax_code` | **Tax Code** (`custom_tax_code`) on the Sales Invoice Item. It is fetched from the line's Item Tax Template field **Code** (`custom_code`) |
| **Tax Amount** | `tax_amount` | Sum of `ABS(base_amount) − ABS(base_net_amount)`. This is the same formula the app uses for `taxAmt` in the KRA sales payload. It is non-zero only when taxes are included in the item rate, or when an invoice-level discount separates net from gross |
| **Net Amount** | `net_amount` | Sum of `ABS(base_net_amount)` — amount before tax |
| **Transaction Count** | `trx_count` | Count of distinct Sales Invoice parents containing this item+tax code combination |

## Tax codes

KRA's eTIMS tax types are A = Exempt, B = 16% VAT, C = 0% (zero rated), D = Non-VAT, E = 8% VAT. The Item Tax Templates on the documentation site follow this mapping:

| Item Tax Template | Code | Code Name |
|---|---|---|
| VAT-A-Exempt - CSL | A | A-Exempt |
| VAT-B-16% - CSL | B | B-16.00% |
| VAT-C-0% - CSL | C | C-0% |
| VAT-D-Non-VAT - CSL | D | D-Non-VAT |
| VAT-E-8% - CSL | E | E-8% |

The sales code agrees with this mapping: when it builds the stock movement totals, it treats `B` and `E` as the taxable codes.

> **Warning:** The setup wizard's **Create Tax Templates** step (`setup_wizard.py`) uses a different mapping: A = "VAT 16%" (rate 16), B = "Zero Rated", C = "Exempt", D = "Non-VAT", E = "Excise Duty". It creates a template only for a code that has none yet. On a fresh site where the wizard creates the templates, the codes sent to KRA will not match KRA's meaning. Check your Item Tax Templates against the KRA mapping above. See [Setup wizard](../getting-started/setup-wizard.md).

## Calculation logic

The report runs one SQL query on `tabSales Invoice Item` joined to `tabSales Invoice`, filtered to `si.docstatus = 1` and `si.custom_update_invoice_in_tims = 1`, plus the filters above. The query does not check whether KRA actually accepted the invoice (**Registered In TIMs**, `custom_update_sales_to_etims`).

Rows are grouped by `(item_code, custom_tax_code)` and sorted by **Qty Sold**, highest first. All amounts use `ABS()`, so credit-note lines (negative quantities) are **added** to sales, not netted off. A sale of 10 followed by a return of 2 shows **Qty Sold** 12.

## No chart or summary

The report returns only columns and data. Use **Export** to download it.

## Related pages

- [eTIMS Z Daily Report](etims-z-daily-report.md) — daily summary that also groups by tax code
- [Item Registration](../workflows/item-registration.md) — how items get their tax code assigned
