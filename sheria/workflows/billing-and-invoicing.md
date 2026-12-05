---
title: Billing and invoicing
order: 50
---

Sheria bills clients through ERPNext. It adds three ways to record what a client owes, plus a single status view per case:

| Way to bill | Record | Becomes |
|---|---|---|
| Agreed fee for the whole matter | **Sales Order** created from the case | The fee agreement; invoices are raised against it as work progresses. |
| Fixed items (filing fees, representation, documents) | **Legal Fee** | A **Sales Invoice** line per fee item. |
| Time spent | **Timesheet** rows linked to the case | A **Sales Invoice** line per billable row. |

Everything is invoiced to the case's **Client**, in the company chosen in [Sheria Settings](../getting-started/sheria-settings.md) (Billing tab, *Company*), or the site's default company when that is blank. When no company exists, billing stops with `No company is configured. Set a company in Sheria Settings to bill clients.`

Invoices use the service item `LEGAL-SERVICES`, created automatically the first time you bill. Set a different item in *Default Billing Item* in Sheria Settings to override it. When *Auto-submit Sales Invoices* is ticked, invoices from legal fees, consultations, service requests and timesheets are submitted automatically; otherwise they stay as drafts for review.

## 1. Record the agreed fee (Sales Order)

On the case choose **Create > Sales Order**. The dialog is titled **Fee Agreement (Sales Order)**.

![Fee Agreement dialog](../images/billing-and-invoicing-03-sales-order-dialog.png)

| Field | Notes |
|---|---|
| Agreed Fee | Required. Defaults to the case's *Expected Fee*. |
| Payment Stages | Optional. A Payment Terms Template that splits the fee into staged due dates. |

Pressing **Create** builds and submits a Sales Order with one line `Legal services - case <court case number>` and links it in the case's **Sales Order** field. The menu entry then disappears and **View > Sales Order** appears.

![Sales Order for a case](../images/billing-and-invoicing-04-sales-order.png)

Stops with: `Set a client on the case before creating a Sales Order.`, `Case {0} already has Sales Order {1}.`, `Enter the agreed fee amount.`

### Billing status on the case

For a case with a submitted Sales Order the case header shows indicators: **Outstanding: x of y**, **Billed** and **Paid**. The same figures are returned by `get_case_billing_status`.

![Case financials](../images/billing-and-invoicing-02-case-financials.png)

| Figure | Meaning |
|---|---|
| Agreed | Grand total of the Sales Order. |
| Billed | Total of submitted Sales Invoices raised against the order. |
| Paid | Advances taken against the order plus payments received on its invoices (advances allocated to an invoice are counted once). |
| Unbilled | Agreed minus Billed (never below zero). |
| Outstanding | Agreed minus Paid (never below zero). |

## 2. Record fixed fees (Legal Fee)

Add a fee from the case (**Create > Add Legal Fee**) or from a hearing (**Actions > Add Legal Fee**). The quick dialog asks for **Fee Type**, **Amount**, **Date** and **Description** and creates a [Legal Fee](../reference/legal-fee.md) with one item. Open the record to add more items.

![Legal Fee](../images/billing-and-invoicing-01-legal-fee-form.png)

Each item has a fee type (Court Filing, Consultation, Representation, Document Preparation, Registration, Other), a description, a quantity and a rate. Sheria computes each amount as quantity times rate and the fee's **Total Amount**.

### Invoice the unbilled fees

On the case choose **Create > Generate Invoice** and confirm *Create a Sales Invoice from all unbilled legal fees on this case?*. Sheria:

1. Marks every unbilled fee row as claimed so two people cannot invoice the same fee.
2. Creates one Sales Invoice with a line per fee item, named `Legal Fee - <fee type>`.
3. Writes the invoice number back to each Legal Fee (**Invoice Reference**).
4. Opens the invoice. The confirmation shows the invoice, the number of fees and the total.

![Sales invoice from legal fees](../images/billing-and-invoicing-05-sales-invoice.png)

Stops with `No unbilled legal fees found for this case`, `No unbilled legal fees available to invoice for this case` or `No fee items to invoice for this case`.

When the invoice is paid, each linked Legal Fee is ticked **Paid**. If the payment is cancelled the tick is removed.

## 3. Bill time (Timesheet)

Log time with the standard ERPNext **Timesheet** and set **Legal Case** on each time row. When you save, Sheria fills the row for you:

- *Billing Rate* from the **Hourly Billing Rate** on the Employee named on the Timesheet (Employee form). If that Employee has no rate, the row is left as entered.
- *Billing Amount* as hours times the rate.
- *Is Billable* ticked.

![Timesheet](../images/billing-and-invoicing-06-timesheet.png)

Submitted, billable rows that have no invoice yet are picked up by the *Case Billing Summary* report and can be invoiced through `sheria.api.generate_invoice_from_timesheets(timesheets, client)`, used by the web app. It refuses timesheets that are not submitted, rows whose case belongs to another client (`Timesheet rows belong to {0}, not {1}`) and cases without a client, and creates one line per row, `Legal Services - <activity>`, with the hours and rate. If nothing is billable it stops with `No billable unbilled entries found`.

## 4. Payments

Receive money with a normal ERPNext **Payment Entry** against the Sales Invoice. When a Payment Entry is submitted or cancelled Sheria refreshes:

| Record | What updates |
|---|---|
| Service Request | *Payment Status* becomes Paid, Partial or Pending. |
| Consultation | *Paid* is set or cleared. |
| Legal Fee | *Paid* is set or cleared. |
| Attendance Fee Note | Purchase Invoice payments mark the note Paid; see [Attendance fee notes](attendance-fee-notes.md). |

The API method `sheria.api.apply_client_payment(client, amount, payment_type, reference, description)` records a payment from outside Desk. See the [API reference](../administration/api-reference.md#trust-accounting). Client funds held in trust are described in [Trust accounting](trust-accounting.md).

## 5. Report on it

The [Case Billing Summary](../reports/case-billing-summary.md) lists, per case, the hours, fees, invoiced amount, agreed fee, payments and balance.

## Related pages

- [Matter lifecycle](matter-lifecycle.md)
- [Client intake and services](client-intake-and-services.md) (service request and consultation invoices)
- [Legal Fee](../reference/legal-fee.md)
