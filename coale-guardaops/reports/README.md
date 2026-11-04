---
title: Reports
order: 50
---

Coale GuardaOps ships seven Script Reports in the **GuardForce Operations** module. They query Guard Deployment, Client Site, Guard Post, Employee and Sales Invoice Item directly, so no Prepared Report or background job is involved: each one runs when you open it. All are standard reports (`is_standard = Yes`), installed with the app, and are not editable from Desk.

Open them from the Desk workspace (see the [workspace screenshot](../getting-started/README.md)) or by typing the report name in the awesomebar.

## Available reports

| Report | Reference DocType | Purpose | Roles |
|---|---|---|---|
| [Billing Exceptions](billing-exceptions.md) | Guard Deployment | Posts with checked-out work but no invoice line, in a date range. | Ops Manager, Country Manager, Regional Director, Admin |
| [Contract Expiry](contract-expiry.md) | Client Site | Active contracts ending within N days (default 90). | Ops Manager, Country Manager, Regional Director, Admin |
| [Daily Reconciliation](daily-reconciliation.md) | Guard Deployment | Planned versus actual guard per post and shift, with approval state. | Site Supervisor, Ops Manager, Country Manager, Regional Director, Admin |
| [Delivered Hours Summary](delivered-hours-summary.md) | Guard Deployment | Contracted, delivered, replacement and overtime hours for one site and day. | Ops Manager, Country Manager, Regional Director, Admin |
| [Forward Deployment Plan](forward-deployment-plan.md) | Guard Deployment | Tomorrow's roster by post and shift, for the client. | Ops Manager, Country Manager, Regional Director, Admin |
| [Monthly Compliance](monthly-compliance.md) | Guard Deployment | Monthly contracted versus delivered hours and compliance percentage for one site. | Ops Manager, Country Manager, Regional Director, Admin |
| [Site Profitability](site-profitability.md) | Client Site | Estimated revenue, cost and margin per site. | Ops Manager, Country Manager, Regional Director, Admin |

Role names are prefixed `GuardForce ` (for example **GuardForce Ops Manager**). The Roles column is taken from each report's JSON; System Manager and Administrator can open any report.

## Conventions shared by all seven reports

- **Filters are required for site reports.** [Daily Reconciliation](daily-reconciliation.md), [Delivered Hours Summary](delivered-hours-summary.md), [Forward Deployment Plan](forward-deployment-plan.md) and [Monthly Compliance](monthly-compliance.md) are per site (Client Site filter). The other three cover all sites.
- **Dates default** in the filter bar (today, tomorrow, this month); the Python defaults differ for some reports, so give schedules explicit filters.
- **Status handling differs.** Billing Exceptions and Site Profitability use `Checked-Out` deployments only; Monthly Compliance uses `Checked-In` and `Checked-Out`; Delivered Hours Summary, Daily Reconciliation and Forward Deployment Plan use all statuses.
- **Export and scheduling.** Use **Menu → Export** for a file, or an **Auto Email Report** (Desk search "Auto Email Report") for a scheduled e-mail. None of the reports sends mail on its own.
- **Data comes from checked-out deployments.** Guards must check out (mobile app, web app or the Desk Check Out button) for `delivered_hours` and `overtime_hours` to exist. Missing check-outs show as zero hours.

The mobile and web apps call methods in `coale_guardaops.api.reports` with related (not always identical) logic for four of these views; each report page notes the differences. See the [API reference](../administration/api-reference.md).

## Where to go next

- [Guard Deployment](../reference/guard-deployment.md) for the fields the reports read.
- [Administration](../administration/README.md) for access control, scheduling and known issues.
