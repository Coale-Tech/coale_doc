---
title: Daily operations report
order: 350
---

The [Daily Operations Report](../reference/daily-operations-report.md) is the end-of-day summary of the whole hotel for one date. The system generates it every night, you can regenerate it at any time, and it can be e-mailed to a list of recipients each morning.

**Goal:** give the manager one page showing occupancy, sales, collections, shifts, events, housekeeping and stock for a day.

**Who can do it:** Hotel Manager can generate (create and write) and read reports; Front Desk User can read them. Sending the e-mail needs read access to the report. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- To e-mail the report, open [Hotel Settings](../reference/hotel-settings.md), tick **Send Daily Report Email** (on by default) and add one row per recipient in **Daily Report Recipients**.
- Close the day's front desk and restaurant shifts first so that their totals are included (see [Front desk shifts and handover](front-desk-shifts-and-handover.md)).

## Steps

### 1. Open the report

Open **Reports > Daily Operations** (`/Hotel/reports/daily`). Pick the date in the date picker. A **Generated** badge shows when a report exists for the date; otherwise the page offers **Generate Report**.

![Daily Operations Report page with KPI strip and sales summary](../images/daily-operations-report-02-web.png)

### 2. Generate or regenerate

Click **Generate Report** (or **Regenerate** when one exists). The system reads the day's data and saves the report. Regenerating overwrites the stored figures for that date with current data.

### 3. Read it

- The KPI strip shows **Occupancy**, **Revenue**, **Check-ins**, **Check-outs** and **Housekeeping**.
- The tabs are **Summary**, **Front Desk Shifts**, **Restaurant & Bar**, **Events**, **Kitchen & Bar**, **Breakfast** and **Purchases & Stock**. A **Shift Notes** section lists the handover notes of the day.
- **Summary** shows the **Sales Summary** (Grand Total, Net Total, VAT Tax and Catering Levy for Restaurant, Bar, Event, Frontdesk and Total), the **Payment Summary** (Expected Payments, Closing Payments and Difference) and the **Mode of Payments** reconciliation.

### 4. Print or e-mail

- **Print** prints the page.
- **Send Email** e-mails the report for the selected date to every recipient in Hotel Settings, with the subject `Daily Operations Report - {Weekday, Month DD, YYYY}`.

### 5. Look at the stored record in Desk

The report is stored as a record named `DOR-{date}` (`/desk/daily-operations-report`). It holds the counts for reservations, rooms, housekeeping, restaurant, POS sessions, events, maintenance, finance, collections, breakfast, kitchen and stock, and the review fields **Report Notes**, **Reviewed By** and **Reviewed At**.

![Daily Operations Report record in Desk](../images/daily-operations-report-01-form.png)

## What the system does

- **Every night at 23:00** the system generates the report for that day.
- **Every morning at 04:00**, when **Send Daily Report Email** is on and recipients are listed, it e-mails the report for the **previous day**.
- There is one report per date. Generating again updates the same record.
- The e-mail uses the "Daily Operations Report" print format.

## Verify

- The date shows the **Generated** badge and a generation time and user.
- The totals match the shift reports and the [Daily Revenue Report](../reports/daily-revenue-report.md) for the same date.
- The recipients receive the e-mail with the subject for the right date.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `No report found for this date` | No report has been generated for the date; click **Generate Report**. |
| `No recipients configured. Add emails in Hotel Settings > Daily Report Recipients.` | Add at least one recipient row in Hotel Settings. |
| `No Daily Operations Report found for {date}. Generate the report first.` | Generate the report, then send. |
| A permission error when generating | Your user needs Create or Write permission on Daily Operations Report. |

See also [Daily Operations Report](../reference/daily-operations-report.md), [Hotel Settings](../reference/hotel-settings.md), [Scheduled jobs](../administration/scheduled-jobs.md) and [Hotel Analytics](../reports/hotel-analytics.md).
