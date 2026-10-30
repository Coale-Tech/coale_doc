---
title: eTIMS X Daily Report
order: 80
---

# eTIMS X Daily Report

The interim (X) report: sales totals from the day after the last Z report up to today, by receipt type, tax code and payment method. The code comment cites TIS Specification section 15. Running it changes nothing.

**Access:** System Manager, eTIMS Administrator, eTIMS Auditor.

![eTIMS X Daily Report](../images/etims-x-daily-report-01-report.png)

> **Important:** Nothing in the app writes **Last Z Report Date** (`custom_last_z_report_date`) on TIS Device Initialization. The report also reads it only when you pick a **Branch**. In practice the header therefore shows "No previous Z Report", and the X report covers **every** eTIMS-flagged invoice up to today, not just the current day. To limit it, set **Last Z Report Date** on the branch's active TIS Device Initialization yourself after each Z report, and run the X report with that branch selected.

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **Branch** | Link → Tax Branch Office | No | — | Restrict to invoices whose **Tax Branch Office** (`custom_tax_branch_office`) is this branch. Also enables the last-Z-date lookup and the TIS Designation header row |
| **Company** | Link → Company | No | User default company | Restrict to one company. Also selects the company shown in the header |

There is no date filter. The range is:

- **From:** posting date after **Last Z Report Date** of the active TIS Device Initialization whose `branch_id` equals the branch. With no branch, or no date set, there is no lower limit.
- **To:** today, inclusive.

## Which invoices are included

Submitted Sales Invoices (`docstatus = 1`) with **Update Invoice In TIMS** (`custom_update_invoice_in_tims`) ticked. The report does not check **Registered In TIMs** (`custom_update_sales_to_etims`), so invoices that KRA has not accepted yet are included.

## Columns

The X report reuses the Z report's columns:

| Column | Field | Description |
|---|---|---|
| **Category** | `category` | Row label |
| **Description** | `description` | Value or sub-label |
| **Count** | `count` | Number of invoices for the row |
| **Amount** | `amount` | Amount in company currency |

## Report sections

### Header

| Category | Description |
|---|---|
| Report Type | `X (Interim)` |
| Since Last Z Report | The last Z report date, or `No previous Z Report` |
| Up To | Today |
| Generated At | Current date and time |
| Trade Name | Company name (shown when a company is resolved) |
| PIN | The Company's **Tax ID** (`company.tax_id`) |
| TIS Designation | `sales_control_unit_id` of the branch's active TIS Device Initialization (only with a branch) |

### Receipt type breakdown

Invoices grouped by **Receipt Label** (`custom_receipt_label`), with count and `SUM(ABS(base_grand_total))`, followed by a `TOTAL` row. An empty label is counted as `NS`.

The label is written when the app builds the KRA sales payload (`get_receipt_label` in `custom_methods/receipt_labels.py`):

| Label | Name | When |
|---|---|---|
| `PS` | Proforma Sale | Invoice still a draft |
| `TS` / `TC` | Training Sale / Training Credit | eTIMS Settings training mode on |
| `CS` / `CC` | Copy Sale / Copy Credit | `custom_receipt_copy_count` > 0 |
| `NS` / `NC` | Normal Sale / Normal Credit | Otherwise. Credit = return invoice |

Because amounts use `ABS()`, credit notes **add to** the total instead of reducing it.

### Tax breakdown by rate

`Sales Taxes and Charges` rows of the included invoices with a non-empty **Code** (`custom_code`), grouped by code. Two rows per code:

- `Rate {code} — Taxable`: sum of `ABS(custom_total_taxable_amount)`, the taxable base the app stores on each tax row.
- `Rate {code} — Tax`: sum of `ABS(base_tax_amount_after_discount_amount)`.

`Total Taxable` and `Total Tax` follow. For the meaning of codes A–E see [eTIMS PLU Report](etims-plu-report.md#tax-codes).

### Payment method breakdown

`Sales Invoice Payment` rows with `amount > 0`, grouped by **Mode of Payment**: the count of distinct invoices and the summed amount, largest first. Only invoices with payment rows (POS-style invoices) appear. Refund rows with negative amounts are excluded.

The X report has no Discounts or Item Count section; those are in the [Z report](etims-z-daily-report.md).

## Summary cards

| Card | Value |
|---|---|
| **Transactions** | Count from the receipt type TOTAL |
| **Gross Amount** | Amount from the receipt type TOTAL |
| **Total Tax** | Total Tax from the tax breakdown |

## Chart

Bar chart (orange) of the amount per receipt label. Not shown when there are no invoices.

## Related pages

- [eTIMS Z Daily Report](etims-z-daily-report.md)
- [TIS Device Initialization](../reference/tis-device-initialization.md), where **Last Z Report Date** lives
- [Receipts and QR codes](../workflows/receipts-and-qr-codes.md)
