---
title: Customer Statement
order: 10
---

The Customer Statement is the ledger you send a customer to ask for payment: opening balance, every invoice and payment in the period, closing balance and an ageing summary. It is a script report on `GL Entry` and a PDF print format fed by one function, so the grid and the PDF agree.

![Customer Statement report](../images/customer-statement-01-report.png)

## Open it

- Selling sidebar, **Customer Statement**.
- On a Customer, **View** then **Customer Statement**, which opens the report filtered to that customer.

Roles: System Manager, Accounts Manager, Accounts User.

## Filters

| Filter | Notes |
|---|---|
| Customer | Required. |
| Company | Defaults to the user's default company, then the Global Defaults company. |
| From Date | Defaults to three months before the to-date. Must not be after the to-date. |
| To Date | Defaults to today. |

## Columns

Date, Type, Reference (a link to the voucher), Due Date, Debit, Credit and Balance. Above the table are four figures: Opening Balance, Invoiced, Received and Balance Due (red when positive).

## Calculation

- Opening balance is the sum of debits minus credits on the customer's non-cancelled GL entries before the from-date.
- Rows are ordered by date, charges before credits within a day, then creation.
- A Sales Invoice debit is labelled Invoice, a credit on it Payment, a return Credit Note. Payment Entry rows are labelled Payment.
- Ageing comes from ERPNext's Accounts Receivable Summary, aged by due date as at the to-date, with buckets Not due, 0-30, 31-60, 61-90, 91-120 and 120+. "Not due" is outstanding minus the overdue buckets. Unallocated payments are shown as credits on account, as a negative.

## PDF

Choose **Statement PDF** to print the **Customer Statement** print format, with the customer's address, tax ID and the ageing table.

![Statement PDF](../images/customer-statement-02-pdf.png)

## Export

Use the report's standard menu for CSV or Excel. The call `get_statement` is also available to Jinja templates.
