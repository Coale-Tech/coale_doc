---
title: Number cards and charts
order: 30
---

Mkaguzi installs 23 Number Cards and 6 Dashboard Charts. The workspaces place most of them as the headline figures and graphs. This page defines each one, says how it is calculated, shows which workspace carries it, and explains how to add a card to your own dashboard.

## Prerequisites

- To see a card or chart, a user needs read permission on the DocType it counts. A card on a workspace appears for every user who can open the workspace; its value is calculated for the current user.
- To edit a definition: **System Manager**.

## Where the cards and charts appear

| Workspace | Number cards | Charts and quick lists |
|---|---|---|
| **Internal Audit** | Total Audit Engagements, Open Findings, Pending Reviews, Total Audit Findings, Critical Findings, High Risk Financial Findings, Agent Executions | |
| **Audit Execution** | Total Audit Engagements, Pending Reviews, Agent Executions | |
| **Findings and CAP** | Total Audit Findings, Critical Findings, Open Findings, High Risk Financial Findings | Charts Findings by Severity, Findings by Status, CAP Status; quick lists My Open Findings and My Open Corrective Actions |
| **Risk and Compliance** | Non-Compliant Checks, Overdue Compliance Checks | Charts Risk by Rating, Compliance Status |
| **Reports and Analytics** | Failed Agent Runs | |

The cards of the families below (the custom method cards) and the **Engagement Completion** chart are not placed on a workspace by the app; add them to a workspace or the standard dashboard yourself (see the end of this page).

![Internal Audit workspace with its number cards](../images/workspaces-and-navigation-01-internal-audit.png)

![Findings and CAP workspace with severity and status charts](../images/workspaces-and-navigation-04-findings-and-cap.png)

## Number cards that count a DocType

All eleven are public, standard cards in the module Mkaguzi. A zero is shown when nothing matches.

| Card | DocType | Calculation |
|---|---|---|
| Total Audit Engagements | [Audit Engagement](../reference/audit-engagement.md) | Count of all records |
| Pending Reviews | Audit Engagement | Count where **Status** is Management Review or Quality Review |
| Total Audit Findings | [Audit Finding](../reference/audit-finding.md) | Count of all records |
| Open Findings | Audit Finding | Count where **Finding Status** is Open or Action in Progress |
| Critical Findings | Audit Finding | Count where **Severity** is Critical |
| High Risk Financial Findings | Audit Finding | Count where **Risk Category** is Financial and **Severity** is High or Critical |
| Non-Compliant Checks | [Compliance Check](../reference/compliance-check.md) | Count where **Status** is Non-Compliant or Partially Compliant |
| Overdue Compliance Checks | Compliance Check | Count where **Status** is neither Compliant nor Not Applicable; the figure is all checks that are not yet compliant, whatever their due date |
| Agent Executions | [Agent Execution Log](../reference/agent-execution-log.md) | Count of all logs, with daily statistics and a percentage change shown |
| Failed Agent Runs | Agent Execution Log | Count where **Status** is Failed or Timeout. The built-in executor only writes Failed, and the card shows no percentage change |
| Budget Variance Average | Audit Engagement | Average over engagements with **Status** Issued. The aggregate field is not set in the definition, so a figure appears only if the card is edited to name one |

## Number cards that call a method

Twelve cards call a Python method of the app and show the number it returns. They return 0 when there is no data. The methods are `mkaguzi.api.audit_kpis`, `mkaguzi.api.auditor_utilization` and `mkaguzi.api.plan_variance`.

### Audit KPIs

| Card | Calculation |
|---|---|
| Audit Plan Completion Rate | Engagements with **Status** Finalized or Issued, as a percentage of engagements whose **Period Start** is in the last 12 months |
| Finding Closure Rate | Findings created in the last 90 days that are Closed or Accepted as Risk, as a percentage of all findings created in the last 90 days |
| CAP On-Time Rate | Completed [Corrective Action Plans](../reference/corrective-action-plan.md) whose actual completion date is on or before the target date, as a percentage of all Completed plans |
| Repeat Findings Rate | Findings with **Repeat Finding** ticked as a percentage of all findings. When no finding has the box ticked, findings whose title contains `repeat` are used |
| Average Engagement Cycle Time | Mean number of days from **Period Start** to **Actual Completion Date** for Finalized or Issued engagements |
| Findings per Engagement | All findings divided by the number of Finalized or Issued engagements |
| Risk Coverage Percentage | Active [Audit Universe](../reference/audit-universe.md) records whose **Last Audit Date** is within the last 24 months, as a percentage of all active records |

### Auditor utilization

| Card | Calculation |
|---|---|
| Avg Auditor Utilization | Billable hours divided by a pro-rata target of 1,720 hours a year, year to date |
| Billable Hours Rate | Billable hours as a percentage of all hours, year to date |
| Total Audit Hours YTD | Sum of hours on [Audit Time Log](../reference/audit-time-log.md) records since 1 January |

See [Time tracking and utilization](../workflows/time-tracking-and-utilization.md) and the [Auditor utilization report](../reports/auditor-utilization.md).

### Plan variance

| Card | Calculation |
|---|---|
| Plan Executed Rate | Plan items whose matching engagement is Finalized or Issued, as a percentage of plan items that are Executed, Planned, In Progress, Cancelled or Delayed |
| Unplanned Audits | Engagements that match no plan item |

Matching is by the engagement's **Planned Audit Reference**, otherwise by a shared Audit Universe entity. Engagement status maps to plan status as: Issued and Finalized to Executed; Planning, Fieldwork, Reporting, Management Review and Quality Review to In Progress; Cancelled to Cancelled; On Hold to Delayed. See the [Plan vs execution variance report](../reports/plan-vs-execution-variance.md).

## Dashboard charts

Six public Group By charts count records grouped by one field. Each is stored with the time interval Yearly and the timespan Last Year.

| Chart | DocType | Grouped by | Type |
|---|---|---|---|
| CAP Status | Corrective Action Plan | **Status** | Bar |
| Compliance Status | Compliance Check | **Status** | Pie |
| Engagement Completion | Audit Engagement | **Status** | Bar |
| Findings by Status | Audit Finding | **Finding Status** | Bar |
| Findings by Severity | Audit Finding | **Severity** | Donut |
| Risk by Rating | [Risk Assessment](../reference/risk-assessment.md) | **Overall Risk Rating** | Donut |

## Add a card or chart to a dashboard

1. Open the workspace you want to change (for example **Internal Audit**) and press **Edit**.
2. Choose **Add Block**, then **Number Card** or **Chart**.
3. Select the card or chart by name and press **Save**.

Or use the standard Frappe dashboard: **Dashboard** > **Add Chart** / **Add Card**. A workspace you edit is saved as your own change; the app's own workspace definitions are re-imported by a migrate.

To create a card of your own, open **Number Card** > **New**, choose **Document Type** and a function (Count, Sum, Average), add filters, tick **Is Public** and save.

## Background behaviour

- Document Type cards are standard Frappe cards, evaluated by the framework when the workspace loads.
- Method cards call the Python method named in the card each time the card is evaluated.
- Installation imports the cards (module Mkaguzi) with the app; a migrate re-imports them, so edit a copy rather than the shipped card.

## How to verify

1. Open the **Internal Audit** workspace and compare **Open Findings** with the count in the **Audit Finding** list filtered by **Finding Status** in Open or Action in Progress.
2. Open **Number Card** and search `Mkaguzi` to see all cards, or filter **Module** by Mkaguzi.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| A card shows 0 | No matching records, or you lack read permission on the DocType. | Check permissions and filters. |
| A method card shows 0 although data exists | The card's date window or status condition (see the tables above) excludes the records. | Compare with the definition on this page. |
| **Budget Variance Average** is 0 | No aggregate field is set on the card. | Edit a copy of the card and set the aggregate field. |
| **Overdue Compliance Checks** looks too high | The card counts every check that is not yet compliant, whatever its due date. | Use the Compliance Check list filtered by due date for an overdue count. |
| **Failed Agent Runs** stays 0 after a run that went wrong | The agent returned an error result, so the log status is Completed. | Open **Output Data** on the log. |
| A chart is missing on the workspace | **Engagement Completion** is not placed by the app. | Add it from **Add Block**. |

## Related pages

- [Workspaces and navigation](../getting-started/workspaces-and-navigation.md)
- [Audit coverage by risk area](../reports/audit-coverage-by-risk-area.md)
- [Open findings by severity](../reports/open-findings-by-severity.md)
- [Troubleshooting](troubleshooting.md)
