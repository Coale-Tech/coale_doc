---
title: Reports
order: 50
---

Journey Management ships seven Script Reports. Each is a plain SQL report: it reads the live tables, nothing is pre-computed or cached (`prepared_report` is `0` on all of them), so every run shows the current data. Open a report from the **Journey Management** workspace or by URL: `/desk/query-report/<Report Name>`.

## Available reports

| Report | Reference DocType | Roles allowed | Purpose |
|---|---|---|---|
| [Journey Risk Summary](./journey-risk-summary.md) | [Journey Plan](../reference/journey-plan.md) | TRM Manager, Journey Executive, System Manager | One row per Journey Plan with status, risk rating, risk score, dates and destinations. |
| [Overdue Check-ins](./overdue-check-ins.md) | [Journey Plan](../reference/journey-plan.md) | TRM Manager, Journey Security Officer | Live journeys whose last check-in is older than the expected interval, most overdue first. |
| [Destination Risk Trends](./destination-risk-trends.md) | [Destination Risk Profile](../reference/destination-risk-profile.md) | TRM Manager, Journey Security Officer | Average sub-score per destination with the number of active journeys going there. |
| [Incident Analysis](./incident-analysis.md) | [Incident Report](../reference/incident-report.md) | TRM Manager, Journey Security Officer, System Manager | Incident list by type, severity and status with affected headcount. |
| [Traveler Exposure](./traveler-exposure.md) | [Traveler Profile](../reference/traveler-profile.md) | TRM Manager, Journey Executive | Journeys per traveller: total, active, high-risk, last departure. |
| [Vendor Performance](./vendor-performance.md) | [Approved Vendor](../reference/approved-vendor.md) | TRM Manager | Usage and incident counts per approved vendor. |
| [Training Compliance](./training-compliance.md) | Employee (HRMS) | Journey HR Manager, TRM Manager | Employees enrolled in travel, security or risk training events. |

The "Roles allowed" column is the `roles` list in each report's JSON. Frappe additionally requires the **Report** permission on the reference DocType (`frappe/desk/query_report.py`, `run()`: `frappe.has_permission(report.ref_doctype, "report")`). A user who has the role but not the DocType permission gets a permission error. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Common behaviour

- **Filters** sit above the table. Filters are optional unless a page says otherwise; an empty filter is ignored.
- **Date filters on datetime fields.** `Journey Plan.departure_date`, `Journey Plan.return_date` and `Incident Report.incident_date` are Datetime fields. A filter value such as `2026-11-06` is compared as `2026-11-06 00:00:00`, so a record on that day after midnight is **not** matched by a `<=` upper bound. Use the next day as *To Date* when you want to include the whole last day.
- **Total row.** Only [Journey Risk Summary](./journey-risk-summary.md) and [Incident Analysis](./incident-analysis.md) have `add_total_row` switched on. The other five show no total.
- **Export and scheduling.** Use the standard Frappe **Actions** menu on the report (Export to Excel/CSV, Print, PDF). To e-mail a report on a schedule use **Auto Email Report** (Desk → Auto Email Report → New), select the report, set the filters and frequency, and add recipients. These are stock Frappe features; the app adds nothing to them. The report definitions are `Script Report` records with no `letter_head`.
- **Two status fields.** Reports that filter on a Journey Plan *status* read the `status` field (`Draft`, `Approved`, `In Progress`, `Completed`, `Cancelled`), not `journey_status` or `approval_status`. The three fields are independent; see [Journey Plan](../reference/journey-plan.md) and [Troubleshooting](../administration/troubleshooting.md#a-journey-is-in-progress-in-one-place-and-not-in-another).

## Sandbox data in the screenshots

All screenshots come from the documentation sandbox. Records named `DOCS ...` are the sandbox journeys, vendors and training events created for these pages; other rows are the sample data set that ships in `demo/setup_demo_data.py`. Company names are masked.
