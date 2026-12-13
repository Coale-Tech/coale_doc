---
title: Executive reports
order: 90
---

An executive report is a stored PDF and data snapshot that summarises the business for management: a daily, weekly or monthly rollup built from the live dashboards. You generate it on demand from the **Executive reports** page, or let Flow generate and email it on a schedule. Reports are stored as `Executive Report` records, so you can reopen what was sent last Monday even after the dashboards have moved on.

## Before you start

| Need | Detail |
|---|---|
| Permission | Read on `Executive Report`. The DocType grants read to `Nakhoda Intelligence` and `Insights User`, and full access to `System Manager` |
| Recipients | One address per line or comma-separated in `executive_report_recipients` (see [Finance and report settings](finance-and-report-settings.md)). With none set, a report is stored and nothing is emailed |
| Flow Model | The scheduled run is a Flow agent run, so it needs an enabled model |

## Report types

The page's dialog describes the three types:

| Type | Period | Contents (as the dialog states) |
|---|---|---|
| Daily | Month to date | Key metrics, alerts and actions |
| Weekly | Quarter to date | Performance, trends and recommendations |
| Monthly | Year to date | Finance, operations, risks and outlook |

"Each report is built from the live dashboards for the period shown in its name."

## Generate a report

1. In the sidebar choose **Overview**, then click **Executive reports** at the top (or open `/nakhoda/executive-reports`).
2. Click **Generate executive report** and choose the type.
3. Tick **Send email after generation** if you want it mailed to the recipients.
4. Confirm. The new report appears under **Latest reports**.

The list shows type, date and status. **Failed** appears in red when generation raised an error; the `error_message` field holds the reason.

For a finished report:

| Control | Does |
|---|---|
| **Preview report** | Shows the executive summary, key metrics with **Change on target** and **Change on prior year**, **Alerts and exceptions** and the **Modules with data** |
| **Download report** | Returns the URL of the attached PDF |
| **Send report by email** | Generates a fresh report and emails it to the recipients in settings |

Footnotes in the preview: "Target is the threshold or budget the app already holds for that metric." and "Prior year is the same days one year earlier; a dash means it cannot be recomputed."

## What the system does

`nakhoda.api.intelligence.executive.generate_executive_report` (POST) runs `ExecutiveReports.generate_<type>_executive_report`. It collects the executive rollup, sales, financial, HR, manufacturing and marketing data for the period, renders a PDF and inserts an `Executive Report` with these fields: `report_type`, `report_date`, `status` (Generated or Failed), `period_covered`, `generated_at`, `report_data`, `pdf_file`, `error_message`. Names follow `EXECRPT-.YYYY.-.#####`.

A domain that raises while collecting is left empty rather than failing the report, so a report can be generated with fewer sections than the dashboards show. The **Modules with data** list tells you which sections arrived.

The email is sent by `send_executive_report` / `send_executive_report_email`. The caller never supplies addresses: a client-supplied list would let any report reader mail the rollup anywhere.

## Schedule

The schedule is three Flow Triggers owned by the agent `nakhoda/Executive Reporter` (one tool, `send_executive_report(report_type)`, which requires confirmation and runs in the background). They run as `Administrator`:

| Title | Cron (server time) | Meaning |
|---|---|---|
| Daily executive report | `0 7 * * *` | Every day at 07:00 |
| Weekly executive report | `0 7 * * 1` | Mondays at 07:00 |
| Monthly executive report | `0 7 1 * *` | The 1st at 07:00 |

The **Report schedule** card on the page shows the schedule read from the Flow Triggers (`get_executive_reports_status`), and the latest report date. If no Flow Trigger rows exist, the triggers were not created: they are made at `bench migrate` and only when a Flow Model is enabled. There is no scheduler fallback.

Messages: with no recipients "Report stored; no recipients set, nothing sent."; unknown type "Unknown report type: {0}"; failure "Report generation failed".

## Verify

- Generate a daily report with email off. A row appears with status **Generated** and **Download report** returns a PDF.
- Open `/app/executive-report` and check `report_data` against the dashboard figures.
- For the schedule, check `Flow Trigger` for the three titles and their `last_fired_at`, and Flow Run, Error Log and Email Queue for the outcome.

## Errors

| Message | Fix |
|---|---|
| Report {0} not found | The record was deleted |
| No PDF is attached to this report | Generation failed before the PDF step; check `error_message` |
| Unknown report type: {0} | Use `daily`, `weekly` or `monthly` |
