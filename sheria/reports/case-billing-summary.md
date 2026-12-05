---
title: Case Billing Summary
order: 20
---

The **Case Billing Summary** shows, per case, how much time and fees have been recorded, how much has been invoiced and how much of the agreed fee has been paid. It answers "what can we still bill?" and "who owes us?".

![Case Billing Summary filtered to one lawyer](../images/case-billing-summary-01-report.png)

## Columns

| Column | How it is worked out |
|---|---|
| Case, Client, Lawyer, Billing Type | From the Legal Case. |
| Billable Hours | Hours on submitted, billable Timesheet rows linked to the case. |
| Timesheet Amount | Billing amount of those rows. |
| Legal Fees | Sum of the **Total Amount** of the case's [Legal Fees](../reference/legal-fee.md). |
| Total Billed | Timesheet Amount plus Legal Fees. |
| Invoiced | Total of submitted Sales Invoices that were created from those fees or timesheet rows. |
| Not Yet Invoiced | Total Billed minus Invoiced, never below zero. |
| Agreed Fee (Sales Order) | Grand total of the case's submitted Sales Order, if any. |
| Paid | Advances plus payments received on the case's invoices. |
| Balance Due | Agreed Fee minus Paid. |

The last three come from the same calculation as the status shown on the case (see [Billing and invoicing](../workflows/billing-and-invoicing.md#billing-status-on-the-case)) and are empty for a case without a Sales Order.

## Filters

| Filter | Notes |
|---|---|
| Case | One Legal Case. |
| Client | A Customer. |
| Lawyer | An Employee. |
| Status | Open, In Progress, Hearing Scheduled, Ready for Review or Closed. |
| Billing Type | Fixed, Hourly, Retainer, Contingency or Pro Bono. |

Results are ordered by case ID and capped at 200 rows. Access follows the Legal Case permission rules, so lawyers see only their own cases.

## Related pages

- [Billing and invoicing](../workflows/billing-and-invoicing.md)
- [Case Status Report](case-status-report.md)
