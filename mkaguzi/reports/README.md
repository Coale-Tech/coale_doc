---
title: Reports
order: 50
---

Mkaguzi has ten script reports, one Desk page (the Risk Heatmap) and two report DocTypes. The script reports run on live data and are available from the Internal Audit workspace card **Reports** and the sidebar section **Reports**. Each report page states who can run it, the filters, every column, how the figures are calculated, and what to check when the result looks wrong.

## Script reports

| Report | What it shows | Roles |
|--------|---------------|-------|
| [Audit Coverage by Risk Area](audit-coverage-by-risk-area.md) | Active audit universe entities with their risk, number of issued audits and time since the last audit | Audit Manager, Chief Audit Executive, Internal Auditor |
| [Auditor Utilization](auditor-utilization.md) | Hours each auditor logged against a pro-rated 1,720-hour annual target, split by billable and phase | Audit Manager, Chief Audit Executive |
| [CAP Aging Report](cap-aging-report.md) | Corrective action plans with days past target date and aging bucket | Audit Manager, Chief Audit Executive, Internal Auditor |
| [Compliance Status Summary](compliance-status-summary.md) | Compliance requirements with an indicative review schedule | Audit Manager, Chief Audit Executive, Internal Auditor |
| [Engagement Hours Variance](engagement-hours-variance.md) | Budgeted against actual hours per engagement | Audit Manager, Chief Audit Executive, Internal Auditor |
| [GL Sample Review](gl-sample-review.md) | General ledger entries sampled for one engagement; the Engagement filter is required | Audit Manager, Auditor, Chief Audit Executive |
| [Open Findings by Severity](open-findings-by-severity.md) | Unresolved findings, most severe first, with owner and overdue days | Audit Manager, Chief Audit Executive, Internal Auditor |
| [Plan vs Execution Variance](plan-vs-execution-variance.md) | Planned audits compared with the engagements actually carried out | Audit Manager, Chief Audit Executive, Auditor |
| [Risk Based Audit Candidates](risk-based-audit-candidates.md) | Entities ranked by a composite risk score, with the **Suggest Annual Plan Items** button | Chief Audit Executive, Audit Manager, Risk Manager, Auditor |
| [Time Tracking Summary](time-tracking-summary.md) | Audit time log entries for a date range, engagement or auditor | Audit Manager, Chief Audit Executive, Auditor |

The role `Internal Auditor` is not created by the install; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Risk Heatmap page

The [Risk Heatmap](risk-heatmap.md) plots risk assessments on a 5 by 5 grid of impact against likelihood, with a Fiscal Year filter. Open it at `/desk/risk-heatmap`. It is not in the sidebar. Roles: Audit Manager, Chief Audit Executive, Risk Manager, Auditor and Audit Committee Member.

## Report documents

Two DocTypes produce stored reports rather than live ones:

| DocType | Use |
|---------|-----|
| [Audit Integrity Report](../reference/audit-integrity-report.md) | Result of an audit trail integrity check, kept as a record. See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md) |
| [Board Report](../reference/board-report.md) | Report prepared for the board. See [Audit reports and board reporting](../workflows/audit-reports-and-board-reporting.md) |

Audit Report, the formal engagement report, is covered in [Audit reports and board reporting](../workflows/audit-reports-and-board-reporting.md).

## Related pages

- [Workspaces and navigation](../getting-started/workspaces-and-navigation.md)
- [Number cards and charts](../administration/number-cards-and-charts.md)
