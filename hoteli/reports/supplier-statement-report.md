---
title: Supplier Statement Report
order: 170
---

The Supplier Statement Report lists every posting on one supplier's payable account for a period, with an opening balance, a running balance and a closing balance, so that the statement can be agreed with the supplier. It also lists the supplier's invoices with their items, or only paid or only outstanding invoices, and a **Payable Summary** button shows how much is owed to every supplier by age. Accounts staff use it to reconcile supplier accounts and to decide which invoices to pay, including from petty cash (see [Petty cash](../workflows/petty-cash.md)). Open it from the Desk search bar (`Supplier Statement Report`) or at `/desk/query-report/Supplier Statement Report`.

![Supplier Statement Report for one supplier with opening balance, two invoices, one payment and closing balance](../images/supplier-statement-report-01-report.png)

## Roles

Accounts User, Accounts Manager, Auditor. The report reads General Ledger entries (reference DocType **GL Entry**) and is a script report.

## Filters

| Filter | Fieldname | Type | Default | Mandatory | Description |
|---|---|---|---|---|---|
| Supplier | `supplier` | Link (Supplier) | none | Yes | The supplier to report on. |
| From Date | `from_date` | Date | Today minus 3 months | Yes | First posting date included. Earlier postings form the opening balance. |
| To Date | `to_date` | Date | Today | Yes | Last posting date included. Also the date from which ageing is counted. |
| Company | `company` | Link (Company) | The user's default company | Yes | Company whose payable account is used. |
| Show Invoice Details | `show_item_details` | Check | Unticked | No | Adds the item lines under each invoice. |
| Invoice Status | `invoice_status` | Select | blank | No | Options: blank (all postings), `Paid`, `Outstanding`. See below. |

There are no dependent filters. The report stops with `Please set filter: {0}` (the filter name) when a mandatory filter is empty and with `Default payable account not set for company {0}` when the company has no default payable account.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Date | `date` | Date | Posting date. |
| Reference No. | `reference_no` | Dynamic Link | The voucher (Purchase Invoice, Payment Entry or Journal Entry). Opening and closing rows show the text `Opening Balance` and `Closing Balance`. With item details, item rows show `item code - item name`. |
| Voucher Type | `voucher_type` | Data | `Invoice`, `Payment` or `Journal Entry`. On item rows it shows the item rate. |
| Due Date | `due_date` | Date | Due date of the Purchase Invoice. Empty for other vouchers. |
| Debit | `debit` | Currency | Amount that reduces what is owed (payments). |
| Credit | `credit` | Currency | Amount that increases what is owed (invoices). On item rows it shows the line amount. |
| Balance | `balance` | Currency | Running balance owed to the supplier. |

## How the numbers are calculated

- **Payable account** is the company's default payable account. Only non-cancelled General Ledger entries of that supplier on that account count.
- **Opening Balance** is the total credit minus the total debit of the entries dated before **From Date**.
- **Balance** on each row is the previous balance plus credit minus debit. A positive balance is an amount owed to the supplier. **Closing Balance** is the balance after the last row.
- **Voucher Type**: a Purchase Invoice posting with a credit is `Invoice`; a Purchase Invoice posting with a debit (a payment taken on the invoice) and a Payment Entry are `Payment`; a Journal Entry is `Journal Entry`.
- **Invoice Status** `Paid` or `Outstanding` switches the report to the supplier's submitted Purchase Invoices in the period (`Paid`: nothing outstanding; `Outstanding`: an amount still outstanding). Opening and closing rows are not shown and the balance column adds up each invoice's outstanding amount.
- **Ageing** (printed with the statement): each posting up to **To Date** is placed in a bucket by the number of days between its posting date and **To Date**: 0-30, 31-60, 61-90 or 91+ days. Credit minus debit of each posting is added to its bucket, and **Total Outstanding** is the sum of the buckets.

With **Show Invoice Details** ticked, each invoice row can be expanded to show its items:

![Supplier Statement Report with invoice details expanded to show item lines, rates and amounts](../images/supplier-statement-report-02-invoice-details.png)

## Payable Summary

The **Payable Summary** button replaces the statement with a table of every supplier that has a balance at **To Date** for the selected company. The columns are Supplier, 0-30 Days, 31-60 Days, 61-90 Days, 91+ Days and Total, with a grand total row. Type in the search box to find a supplier, choose a bucket in the filter list to show only suppliers with an amount in it, and click a column heading to sort. Click a supplier to load that supplier's statement. The same button then reads **Supplier Statement** and returns to the statement.

## Export and print

- **Actions > Export** downloads the table as CSV or Excel. **Print** (printer icon) uses the report's own layout: the heading `Supplier Statement`, the supplier, the from and to dates, the table of Date, Reference, Voucher Type, Debit, Credit and Balance, and an `Aging Summary` table with the four buckets and the total outstanding.
- The amounts in this report are text formatted with the company currency, so sort and filter the table by date or reference rather than by amount.

## Related pages

- [Petty cash](../workflows/petty-cash.md), [Petty Cash Settings](../reference/petty-cash-settings.md).
- [Negative Stock Report](negative-stock-report.md), [Staff Account Balance](staff-account-balance.md).
