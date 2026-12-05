---
title: Dashboards and number cards
order: 40
---

The **Sheria** workspace is the home screen of the application: number cards across the top, charts for case and client-intake trends, and shortcut cards to every area. Open it from **Home** in the Sheria sidebar.

![Sheria workspace](../images/dashboards-and-number-cards-01-workspace.png)

## Number cards

Each card counts records in real time with a fixed filter. Click a card to open the filtered list.

| Card | What it counts |
|---|---|
| Active Cases | Legal Cases whose status is Open, In Progress or Hearing Scheduled. |
| Overdue Cases | Legal Cases whose status is not Closed, Archived or Judgement Delivered. The card filters on status only; it does not compare the Deadline Date with today. |
| Upcoming Hearings | Case Hearings with status Scheduled and a hearing date of today or later. |
| Scheduled Consultations | Consultations with status Scheduled. |
| Open Service Requests | Service Requests that are Received, Under Review, Approved or In Progress. |
| Pending Approvals | Service Requests with status Received. |
| Closed Cases | Legal Cases with status Closed. |
| Total Clients | Customers that are not disabled. |

## Charts

| Chart | Type | Shows |
|---|---|---|
| Case Intake Trend | Line, monthly, last year | Legal Cases created per month. |
| Hearings Trend | Bar, monthly, last year | Case Hearings by hearing date, per month. |
| Cases by Status | Donut | Legal Cases grouped by status. |
| Cases by Practice Area | Bar | Legal Cases grouped by practice area. |
| Cases by Case Type | Donut | Legal Cases grouped by case type. |
| Service Requests by Status | Donut | Service Requests grouped by status. |
| Consultations Trend | Bar, monthly, last year | Consultations by date, per month. |

Use the filter and time-range controls on a chart to change it for your session. Cases without a practice area appear as `null` in the practice-area chart; set a [Practice Area](../reference/practice-area.md) on each case to keep it meaningful.

## Shortcuts and cards below the charts

- **Quick Access:** Legal Case, Service Request and Consultation, with live counts.
- **Operations:** Case Management (Legal Case, Case Hearing, Legal Fee), Client Services (Legal Service, Service Category, Service Request, Consultation, Client Feedback, Legal Resource) and Trust Accounting (Trust Account Transaction, Trust Account Ledger).
- **Documents & Reports**, **Reference Data** and **Settings** cards.

The same data is available in the web app's dashboard through `sheria.api.get_dashboard_data`; see the [API reference](../administration/api-reference.md).

## Related pages

- [Case Status Report](case-status-report.md)
- [Sheria workspace records](../reference/sheria-workspace-doctypes.md)
