---
title: Customer Statement Report
order: 120
---

The Customer Statement Report shows what one customer was invoiced, what they paid and what they still owe, with a running balance and an aging summary. Use it for corporate accounts and event customers.

**Open it:** `/desk/query-report/Customer Statement Report`. **Roles:** Accounts User, Accounts Manager, Auditor.

## Filters

| Filter | Meaning |
|---|---|
| **Customer** | Required. |
| **From Date** | Start of the statement (default: three months back). |
| **To Date** | End of the statement (default: today). |
| **Company** | Default is your user's company. |
| **Show Invoice Details** | Adds the item lines under each invoice (default off). |
| **Invoice Status** | Empty (all entries), **Paid** or **Outstanding**. |

`Please set filter: {name}` appears when the customer is empty. `Receivable account not found for company {company}` appears when the company has no receivable account.

## Columns

**Date**, **Reference No.** (a link to the document), **CU Invoice No.**, **Voucher Type** (Invoice, Payment or Credit Note), **Due Date**, **Debit**, **Credit** and **Balance**.

## How the numbers are calculated

- With **Invoice Status** empty, the first row is **Opening Balance** (everything posted before **From Date**), followed by each General Ledger entry on the customer's receivable account with a running **Balance**, and a last row **Closing Balance**.
- With **Paid** or **Outstanding**, the rows are the customer's submitted Sales Invoices that are fully paid (outstanding 0) or still have an outstanding amount, with a running total of the outstanding amount. There are no opening or closing rows.
- **Show Invoice Details** adds indented rows for each item with quantity, rate and amount.
- The summary shows the outstanding amount in the aging buckets **0-30**, **31-60**, **61-90** and **91+ Days**, and **Total Outstanding**.

## Export

Use **Actions > Export** or the print icon to send the statement to the customer.

> **Unverified:** no populated screenshot is shown; the sample customers have no posted invoices. The columns and calculation above are taken from the report definition. The report's **Debt Summary** button was not run.

See also [Check-out and folio invoicing](../workflows/check-out-and-folio-invoicing.md), [Events and banquets](../workflows/events-and-banquets.md) and [Daily Revenue Report](daily-revenue-report.md).
