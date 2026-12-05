---
title: Workspaces and navigation
order: 60
---

Mkaguzi adds one workspace, **Internal Audit**, with five child workspaces, and a sidebar that groups the DocTypes and reports by stage of the audit lifecycle. This page describes what each workspace shows, where each DocType and report is reached, and where the Risk Heatmap page is.

All six workspaces are public and have no role restriction. What a user can open from a card or shortcut is still decided by that user's [roles and permissions](roles-and-permissions.md).

## The sidebar

The sidebar named **Internal Audit** starts with a link to the Internal Audit workspace and continues with these sections:

| Section | Contents |
|---------|----------|
| Plan | Audit Planning workspace, Annual Audit Plan, Audit Universe, Audit Charter, Audit Calendar, Auditor Competency Profile, Stakeholder Survey |
| Execute | Audit Execution workspace, Audit Engagement, Audit Program, Working Paper, Environmental Audit, Quality Assessment, External Auditor Coordination |
| Findings | Findings and CAP workspace, Audit Finding, Corrective Action Plan, Follow-up Tracker, Whistleblower Report |
| Risk | Risk and Compliance workspace, Risk Assessment, Risk Indicator, Anomaly Alert, Security Analytics Engine, Continuous Monitoring Rule, Monitoring Exception, Risk Appetite Framework |
| Compliance | Risk and Compliance workspace, Compliance Requirement, Compliance Checklist, Tax Compliance Tracker, Regulatory Framework Manager, Data Privacy Framework, Compliance Check |
| Reports | Reports and Analytics workspace, Audit Report, Board Report, Management Dashboard, Audit Committee Briefing, Audit Committee Meeting, and the ten script reports |
| Templates | Finding Template, Report Template, Audit Test Template |
| Logs & Monitoring | Agent Execution Log, Compliance Alert, Mkaguzi Alert, Audit Time Log, Whistleblower Investigation Log |
| Setup | Mkaguzi Settings, Agent Configuration, Audit Doctype Catalog, Module Sync Status, Audit Trail Entry |

The Risk Heatmap page is not in the sidebar or on any workspace. Open it at `/desk/risk-heatmap`; see [Risk heatmap](../reports/risk-heatmap.md).

## Internal Audit workspace

The home workspace of the app. Open it at `/desk/internal-audit` or from the **Internal Audit** entry in the sidebar.

![Internal Audit workspace with number cards, Quick Access shortcuts and link cards](../images/workspaces-and-navigation-01-internal-audit.png)

**Number cards:** Total Audit Engagements, Open Findings, Pending Reviews, Total Audit Findings, Critical Findings, High Risk Financial Findings, Agent Executions.

**Quick Access shortcuts:** Audit Engagement, Audit Finding, Risk Assessment, Annual Audit Plan, Audit Report, Compliance Requirement, Audit Universe, Agent Execution Log, Mkaguzi Settings, Audit Trail Entry.

**Link cards:**

| Card | Links |
|------|-------|
| Audit Planning | Annual Audit Plan, Audit Universe, Audit Charter, Audit Calendar |
| Audit Execution | Audit Engagement, Audit Program, Working Paper, Agent Execution Log, Environmental Audit, Audit Archive |
| Findings & Reporting | Audit Finding, Audit Report, Corrective Action Plan, Follow-up Tracker, Board Report, Finding Template, Report Template |
| Risk Management | Risk Assessment, Risk Indicator, Anomaly Alert, Security Analytics Engine |
| Compliance | Compliance Requirement, Compliance Checklist, Tax Compliance Tracker, Regulatory Framework Manager, Data Privacy Framework |
| Integration | Audit Trail Entry |
| Settings | Mkaguzi Settings, Audit Test Template, Audit Doctype Catalog, Module Sync Status, Management Dashboard, Agent Configuration, Advanced Security Framework, Audit Integrity Report, Advanced Reporting Engine |
| Reports | The ten script reports |
| Logs & Monitoring | Compliance Alert, Mkaguzi Alert, Audit Time Log, Whistleblower Investigation Log |

## Audit Planning workspace

Header **PLAN**. Shortcuts: Annual Audit Plan (opens a new document), Audit Universe, Audit Charter, Audit Calendar. Cards: **Plan Documents** (Annual Audit Plan, Audit Universe), **Standards** (Audit Charter) and **Schedule** (Audit Calendar).

![Audit Planning workspace with shortcuts and the Plan Documents, Standards and Schedule cards](../images/workspaces-and-navigation-02-audit-planning.png)

## Audit Execution workspace

Header **EXECUTE**. Number cards: Total Audit Engagements, Pending Reviews, Agent Executions. Shortcuts: Audit Engagement (opens a new document), Audit Program, Working Paper, Agent Execution Log. Cards: **Engagements** (Audit Engagement, Audit Program) and **Workpapers** (Working Paper).

![Audit Execution workspace with number cards and shortcuts](../images/workspaces-and-navigation-03-audit-execution.png)

## Findings and CAP workspace

Header **FINDINGS & CORRECTIVE ACTIONS**.

- Number cards: Total Audit Findings, Critical Findings, Open Findings, High Risk Financial Findings.
- Quick lists: **My Open Findings** and **My Open Corrective Actions**.
- Shortcuts: Audit Finding, Corrective Action Plan, Follow-up Tracker, Audit Report.
- Charts: Findings by Severity (donut), Findings by Status (bar), CAP Status (bar).
- Cards: **Findings** (Audit Finding, Detailed Finding), **Corrective Actions** (Corrective Action Plan, Follow-up Tracker) and **Templates** (Finding Template).

![Findings and CAP workspace with number cards, quick lists and charts](../images/workspaces-and-navigation-04-findings-and-cap.png)

## Risk and Compliance workspace

Header **RISK & COMPLIANCE**.

- Shortcuts: Risk Assessment, Risk Indicator, Compliance Requirement, Compliance Checklist, Anomaly Alert.
- Number cards: Non-Compliant Checks, Overdue Compliance Checks.
- Charts: Risk by Rating (donut) and Compliance Status (pie).
- Cards: **Risk** (Risk Assessment, Risk Indicator, Audit Universe, Anomaly Alert) and **Compliance** (Compliance Requirement, Compliance Check, Compliance Checklist, Tax Compliance Tracker, Regulatory Framework Manager, Data Privacy Framework).

![Risk and Compliance workspace with number cards and charts](../images/workspaces-and-navigation-05-risk-and-compliance.png)

## Reports and Analytics workspace

Header **REPORTS & ANALYTICS**. Number card: Failed Agent Runs. Shortcuts: Audit Report, Board Report, Management Dashboard. Cards: **Reports** (Audit Report, Board Report), **Dashboards** (Management Dashboard) and **Templates** (Report Template).

![Reports and Analytics workspace with shortcuts and cards](../images/workspaces-and-navigation-06-reports-and-analytics.png)

The script reports are listed on the Internal Audit workspace card **Reports** and in the sidebar section **Reports**. See [Reports](../reports/README.md).

## Number cards and charts

The cards count live records; click one to open the filtered list.

| Number card | What it counts |
|-------------|----------------|
| Total Audit Engagements | All Audit Engagement records |
| Pending Reviews | Engagements with Status Management Review or Quality Review |
| Total Audit Findings | All Audit Finding records |
| Open Findings | Findings with Finding Status Open or Action in Progress |
| Critical Findings | Findings with Severity Critical |
| High Risk Financial Findings | Findings with Risk Category Financial and Severity High or Critical |
| Non-Compliant Checks | Compliance Checks with Compliance Status Non-Compliant or Partially Compliant |
| Overdue Compliance Checks | Compliance Checks filtered by status only; the card does not test the due date |
| Agent Executions | All Agent Execution Log records |
| Failed Agent Runs | Agent Execution Log records with Status Failed or Timeout |

The app also defines Budget Variance Average and 12 rate and hour cards computed by code, such as Audit Plan Completion Rate and Finding Closure Rate. They are listed on [Number cards and charts](../administration/number-cards-and-charts.md) and can be added to a workspace through **Edit**. The six dashboard charts are Findings by Severity, Findings by Status, CAP Status, Risk by Rating, Compliance Status and Engagement Completion; the last one is not placed on a workspace.

## Find any record quickly

- Press `Ctrl+K` (or `Cmd+K`) and type a DocType name, for example `Audit Finding`.
- Use the **Quick Access** shortcuts on the Internal Audit workspace for the ten DocTypes used most.
- Use the **Quick Lists** on the Findings and CAP workspace for the records assigned to you.
- For reports, open the sidebar section **Reports**.

## Related pages

- [First-run setup](first-run-setup.md)
- [Roles and permissions](roles-and-permissions.md)
- [Reports](../reports/README.md)
- [Number cards and charts](../administration/number-cards-and-charts.md)
