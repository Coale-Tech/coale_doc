---
title: Daily Revenue Report
order: 110
---

The Daily Revenue Report lists submitted Sales Invoices for a period and splits each invoice into Food, Bar, Hotel, Event and Other revenue, with taxes, payments and outstanding amounts.

**Open it:** `/desk/query-report/Daily Revenue Report`. **Roles:** Accounts User, Accounts Manager, Auditor, System Manager.

## Filters

| Filter | Meaning |
|---|---|
| **From Date**, **To Date** | The period; both default to today and are required. |
| **Company** | Required. |
| **Revenue Source** | Limit to **Restaurant**, **Bar**, **Hotel**, **Event** or **Other**. |
| **POS Profile** | Limit to invoices of one POS profile. |
| **Credit Sales Only** | Show only invoices that still have an outstanding amount. |

`Please set filter: {name}` appears when a required filter is empty, and `From Date cannot be after To Date` when the dates are reversed.

## Columns

**Date**, **Invoice**, **Customer**, **Source**, **Food**, **Bar**, **Hotel**, **Event**, **Other**, **Net Total**, **Taxes**, **Grand Total**, **Paid**, **Outstanding**, **Payment Mode**, **POS Profile** and **Return**. Return invoices are shown in red.

## How the numbers are calculated

- Only submitted Sales Invoices are used.
- Each invoice line is placed in a category:
  - **Event** when the invoice belongs to an [Event Booking](../reference/event-booking.md), or the line has no item code or item group.
  - **Bar** when the item group is one of the beverage groups in Restaurant Settings, and **Food** for the food groups.
  - **Hotel** when the invoice is a reservation invoice, the line has a number of days above 0, or the item group is "Services".
  - **Other** for everything else.
- If the category amounts do not add up to the net total, the difference is added to the main source of the invoice.
- **Source** shows **Event**, **Restaurant (Billed to Room)**, **Bar**, **Restaurant**, **Hotel** or **Other**. The grand total is shared between sources in proportion to their net amounts.

**Summary cards:** Grand Total (with Net), Restaurant Food, Bar, Hotel Rooms, Events, Invoices and Returns. Below the table are a bar chart by source and a payment-mode summary.

## Export

Use **Actions > Export** or the print icon. The [Daily operations report](../workflows/daily-operations-report.md) shows the same sales by source for one date.

> **Unverified:** no screenshot is shown, because the sample site holds no submitted sample invoices for this report; the filters and columns above are taken from the report definition.

See also [Check-out and folio invoicing](../workflows/check-out-and-folio-invoicing.md) and [Events and banquets](../workflows/events-and-banquets.md).
