---
title: eTIMS Z Daily Report
order: 90
---

# eTIMS Z Daily Report

The end-of-day (Z) report for one date: totals by receipt type, tax code and payment method, plus discounts and the number of items sold. The code comment cites TIS Specification section 16. Run it at close of business and keep a printed or exported copy.

**Access:** System Manager, eTIMS Administrator, eTIMS Auditor.

![eTIMS Z Daily Report](../images/etims-z-daily-report-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **Date** | Date | Yes | Today | Trading day (Sales Invoice `posting_date`) |
| **Branch** | Link → Tax Branch Office | No | — | Restrict to invoices whose **Tax Branch Office** (`custom_tax_branch_office`) is this branch. Also adds the TIS Designation header row |
| **Company** | Link → Company | No | User default company | Restrict to one company. Also selects the company shown in the header |

## Which invoices are included

Submitted Sales Invoices (`docstatus = 1`) posted on the date, with **Update Invoice In TIMS** (`custom_update_invoice_in_tims`) ticked. The report does not check **Registered In TIMs** (`custom_update_sales_to_etims`). Invoices that KRA has not accepted yet are therefore included. Check the [invoice queue](../workflows/invoice-queue-and-retry.md) before you rely on the Z report.

## Columns

| Column | Field | Description |
|---|---|---|
| **Category** | `category` | Row label |
| **Description** | `description` | Value or sub-label |
| **Count** | `count` | Number of invoices (or items) for the row |
| **Amount** | `amount` | Amount in company currency |

## Report sections

### Header

| Category | Description |
|---|---|
| Report Type | `Z (End-of-Day)` |
| Report Date | The selected date |
| Generated At | Current date and time |
| Trade Name | Company name |
| PIN | The Company's **Tax ID** (`company.tax_id`) |
| TIS Designation | `sales_control_unit_id` of the branch's active TIS Device Initialization (only with a branch) |

> **Note:** The header shows your real company PIN and control unit ID. Mask them before you share screenshots or exports outside your organisation.

### Receipt type breakdown

Invoices grouped by **Receipt Label** (`custom_receipt_label`), with count and `SUM(ABS(base_grand_total))`, followed by a `TOTAL` row. An empty label counts as `NS`. Labels: `NS` Normal Sale, `NC` Normal Credit, `CS` Copy Sale, `CC` Copy Credit, `TS` Training Sale, `TC` Training Credit, `PS` Proforma Sale. See [eTIMS X Daily Report](etims-x-daily-report.md#receipt-type-breakdown) for when each label is set.

Amounts use `ABS()`. Credit notes **add to** the gross amount instead of reducing it. Read `NC` and `CC` rows separately if you need net sales.

### Tax breakdown by rate

`Sales Taxes and Charges` rows with a non-empty **Code** (`custom_code`), grouped by code:

- `Rate {code} — Taxable`: sum of `ABS(custom_total_taxable_amount)`.
- `Rate {code} — Tax`: sum of `ABS(base_tax_amount_after_discount_amount)`.

`Total Taxable` and `Total Tax` follow. For codes A–E see [eTIMS PLU Report](etims-plu-report.md#tax-codes).

### Payment method breakdown

`Sales Invoice Payment` rows with `amount > 0`, grouped by **Mode of Payment**: the count of distinct invoices and the summed amount, largest first. Only invoices with payment rows (POS-style invoices) appear.

### Discounts

One `DISCOUNTS` row: the count of invoices with `custom_total_discount_amount > 0` and the sum of those discounts. With no discounts the row shows `None`, 0, 0.

### Total items sold

`Total Items Sold`: `SUM(ABS(qty))` over all lines of the included invoices, shown in **Count**.

## Summary cards

| Card | Value |
|---|---|
| **Transactions** | Count from the receipt type TOTAL |
| **Gross Amount** | Amount from the receipt type TOTAL |
| **Total Tax** | Total Tax from the tax breakdown |

## Chart

Bar chart (blue) of the amount per receipt label. Not shown when there are no invoices.

## Z report and the X report

Running the Z report changes nothing. In particular it does **not** set **Last Z Report Date** (`custom_last_z_report_date`) on TIS Device Initialization, the date the [X report](etims-x-daily-report.md) starts from. If you use the X report, set that date on the branch's active TIS Device Initialization yourself after each Z report.

## Related pages

- [eTIMS X Daily Report](etims-x-daily-report.md)
- [eTIMS PLU Report](etims-plu-report.md)
- [TIS Device Initialization](../reference/tis-device-initialization.md)
