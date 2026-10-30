---
title: eTIMS Payment Reconciliation
order: 20
---

# eTIMS Payment Reconciliation

Lists submitted Payment Entries, one row per invoice reference, with whether the referenced invoice is backed by eTIMS. A Sales Invoice is backed when KRA accepted it. A Purchase Invoice is backed when reconciliation matched it to a KRA record. Use it to see which payments rest on invoices KRA knows about.

**Access:** System Manager, Accounts Manager.

![eTIMS Payment Reconciliation report](../images/etims-payment-reconciliation-01-report.png)

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Today − 1 month | Start of the Payment Entry posting-date range |
| **To Date** | Date | Yes | Today | End of the Payment Entry posting-date range |
| **Company** | Link → Company | No | — | Restrict to one company |
| **Payment Channel** | Link → Mode of Payment | No | — | Restrict to one payment mode (e.g. Cash, M-Pesa) |

## Columns

| Column | Field | Description |
|---|---|---|
| **Payment Entry** | `payment_entry` | Link to the Payment Entry document |
| **Date** | `posting_date` | Payment Entry posting date |
| **Amount** | `paid_amount` | For linked invoices: the `allocated_amount` from the Payment Entry Reference child row; for unlinked payments, the full `paid_amount` |
| **Channel** | `mode_of_payment` | Payment mode from the Payment Entry |
| **Party** | `party` | Customer or supplier |
| **Linked Invoice** | `linked_invoice` | Name of the linked Sales Invoice or Purchase Invoice; "No linked invoice" when the payment has no references |
| **Type** | `invoice_type` | `reference_doctype` of the Payment Entry Reference row (`Sales Invoice`, `Purchase Invoice`, or another type such as `Journal Entry` or `Sales Order`); empty for unlinked payments |
| **eTIMS Status** | `etims_status` | See logic below |
| **Backed** | `backed` | `Yes` or `No` |

## Status logic

The report reads every `Payment Entry Reference` row of each Payment Entry:

| Reference | eTIMS Status | Backed |
|---|---|---|
| Sales Invoice, **Registered In TIMs** (`custom_update_sales_to_etims`) ticked | `Transmitted` | Yes |
| Sales Invoice, not registered | `Not Transmitted` | No |
| Purchase Invoice, `custom_kra_match_status` = `Matched` | `Matched` | Yes |
| Purchase Invoice, other match status | the status value: `Pending`, `Mismatched` or `Not in KRA` | No |
| Purchase Invoice, empty match status | `Unknown` | No |
| Any other document type (Journal Entry, Sales Order, Purchase Order, …) | `N/A` | No |
| Payment Entry with no references | `Unbacked` (Linked Invoice = `No linked invoice`) | No |

Rows are sorted by posting date, newest first. The report runs one extra query per Payment Entry and one per reference, so long date ranges with many payments are slow.

> **Note:** For unlinked payments, **Amount** is `paid_amount` (in the paid-from account currency). For linked rows it is `allocated_amount` (in the invoice currency). With foreign-currency payments the totals mix currencies.

## Summary cards

| Card | Value |
|---|---|
| Total Payments | Sum of `paid_amount` across all rows |
| Backed by eTIMS | Sum of `paid_amount` where `backed = Yes` |
| Unbacked | Sum of `paid_amount` where `backed = No` |

## Chart

Donut chart comparing the total value of backed payments vs unbacked payments.

## Related pages

- [eTIMS Income/Expense Validation](etims-income-expense-validation.md)
- [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md)
