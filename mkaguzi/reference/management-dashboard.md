---
title: Management Dashboard
order: 280
---

A Management Dashboard stores a set of audit KPIs (engagements, findings, compliance and corrective actions) for a chosen time period, together with chart settings. The KPI values are calculated each time the dashboard is saved or refreshed. Audit managers use it to give management a snapshot of engagement progress, findings by risk, compliance and corrective action status.

**Module:** Reporting. **Kind:** standard.

![Management Dashboard list view with a sample record](../images/management-dashboard-01-list.png)

## Naming

Naming rule `default`.

Title field: `dashboard_title`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Dashboard ID** | `dashboard_id` | Data | v |  |  | Generated as MD-<year>-<NNNN> when empty. Unique. List view. |
| **Dashboard Title** | `dashboard_title` | Data | v |  |  | List view. |
| **Dashboard Type** | `dashboard_type` | Select | v |  | `Management Overview`, `Compliance Dashboard`, `Risk Dashboard`, `Operational Dashboard`, `Executive Summary` | List view. |
| **Description** | `description` | Small Text |  |  |  |  |
| **Is Default Dashboard** | `is_default` | Check |  |  |  | Only one default per dashboard type; ticking it clears the flag on the others. |
| **Is Active** | `is_active` | Check |  | `1` |  |  |

### Time Period Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Time Period** | `time_period` | Select | v | `Current Month` | `Current Month`, `Last Month`, `Current Quarter`, `Last Quarter`, `Current Year`, `Last Year`, `Custom Range`, `All Time` | Selects the date window used for every KPI; Custom Range uses Start Date and End Date. |
| **Start Date** | `start_date` | Date |  |  |  | Shown when `doc.time_period == 'Custom Range'`. |
| **End Date** | `end_date` | Date |  |  |  | Shown when `doc.time_period == 'Custom Range'`. |
| **Auto Refresh** | `auto_refresh` | Check |  | `1` |  | Reference setting; KPIs refresh when the dashboard is saved or through `refresh_dashboard`. |
| **Refresh Interval** | `refresh_interval` | Select |  | `30 minutes` | `5 minutes`, `15 minutes`, `30 minutes`, `1 hour`, `4 hours`, `Daily` | Reference setting; no job depends on it. Shown when `doc.auto_refresh == 1`. |
| **Last Updated** | `last_updated` | Datetime |  |  |  | Set to the time of the last KPI calculation. Read-only. |

### Key Performance Indicators (KPIs)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable KPI Section** | `kpi_section` | Check |  | `1` |  | When unchecked, KPIs are not recalculated on save. |
| **Total Engagements** | `total_engagements` | Int |  |  |  | Read-only. |
| **Completed Engagements** | `completed_engagements` | Int |  |  |  | Read-only. |
| **In Progress Engagements** | `in_progress_engagements` | Int |  |  |  | Read-only. |
| **Overdue Engagements** | `overdue_engagements` | Int |  |  |  | Read-only. |
| **Total Findings** | `total_findings` | Int |  |  |  | Count of findings in the engagements that fall in the period. Read-only. |
| **Critical Findings** | `critical_findings` | Int |  |  |  | Counted from `risk_rating`, not `severity`. Read-only. |
| **High Findings** | `high_findings` | Int |  |  |  | Read-only. |
| **Medium Findings** | `medium_findings` | Int |  |  |  | Read-only. |
| **Low Findings** | `low_findings` | Int |  |  |  | Read-only. |

### Compliance Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Compliance Section** | `compliance_section` | Check |  | `1` |  | When unchecked, the compliance KPIs are not recalculated. |
| **Overall Compliance Score** | `compliance_score` | Percent |  |  |  | Percentage of Compliance Checks created in the period with status Compliant. Read-only. |
| **Compliant Items** | `compliant_items` | Int |  |  |  | Read-only. |
| **Non-Compliant Items** | `non_compliant_items` | Int |  |  |  | Read-only. |
| **Pending Reviews** | `pending_reviews` | Int |  |  |  | Count of Compliance Checks in the period that are still drafts. Read-only. |
| **Overdue Actions** | `overdue_actions` | Int |  |  |  | Corrective Action Plans created in the period, past target date and not Completed or Cancelled. Read-only. |
| **Completed Actions** | `completed_actions` | Int |  |  |  | Read-only. |
| **In Progress Actions** | `in_progress_actions` | Int |  |  |  | Read-only. |

### Chart Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Charts** | `chart_configuration` | Check |  | `1` |  |  |
| **Chart 1 Type** | `chart_1_type` | Select |  | `Bar Chart` | `Bar Chart`, `Line Chart`, `Pie Chart`, `Doughnut Chart`, `Area Chart`, `Scatter Plot` | Shown when `doc.chart_configuration == 1`. |
| **Chart 1 Title** | `chart_1_title` | Data |  | `Engagement Status Overview` |  | Shown when `doc.chart_configuration == 1`. |
| **Chart 1 Data Source** | `chart_1_data_source` | Select |  | `Engagement Status` | `Engagement Status`, `Findings by Risk`, `Compliance Status`, `Actions Status`, `Department Performance` | Only the Engagement Status source produces output in slot 1. Shown when `doc.chart_configuration == 1`. |
| **Chart 2 Type** | `chart_2_type` | Select |  | `Pie Chart` | `Bar Chart`, `Line Chart`, `Pie Chart`, `Doughnut Chart`, `Area Chart`, `Scatter Plot` | Shown when `doc.chart_configuration == 1`. |
| **Chart 2 Title** | `chart_2_title` | Data |  | `Findings Distribution` |  | Shown when `doc.chart_configuration == 1`. |
| **Chart 2 Data Source** | `chart_2_data_source` | Select |  | `Findings by Risk` | `Engagement Status`, `Findings by Risk`, `Compliance Status`, `Actions Status`, `Department Performance` | Only the Findings by Risk source produces output in slot 2. Shown when `doc.chart_configuration == 1`. |

### Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Chart 3 Type** | `chart_3_type` | Select |  | `Line Chart` | `Bar Chart`, `Line Chart`, `Pie Chart`, `Doughnut Chart`, `Area Chart`, `Scatter Plot` | Shown when `doc.chart_configuration == 1`. |
| **Chart 3 Title** | `chart_3_title` | Data |  | `Compliance Trend` |  | Shown when `doc.chart_configuration == 1`. |
| **Chart 3 Data Source** | `chart_3_data_source` | Select |  | `Compliance Status` | `Engagement Status`, `Findings by Risk`, `Compliance Status`, `Actions Status`, `Department Performance` | Only the Compliance Status source produces output in slot 3. Shown when `doc.chart_configuration == 1`. |
| **Chart 4 Type** | `chart_4_type` | Select |  | `Bar Chart` | `Bar Chart`, `Line Chart`, `Pie Chart`, `Doughnut Chart`, `Area Chart`, `Scatter Plot` | Shown when `doc.chart_configuration == 1`. |
| **Chart 4 Title** | `chart_4_title` | Data |  | `Action Items Status` |  | Shown when `doc.chart_configuration == 1`. |
| **Chart 4 Data Source** | `chart_4_data_source` | Select |  | `Actions Status` | `Engagement Status`, `Findings by Risk`, `Compliance Status`, `Actions Status`, `Department Performance` | Only the Actions Status source produces output in slot 4. Shown when `doc.chart_configuration == 1`. |

### Dashboard Filters

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Filters** | `filters_section` | Check |  | `1` |  |  |
| **Department Filter** | `department_filter` | Check |  | `1` |  | Shown when `doc.filters_section == 1`. |
| **Risk Level Filter** | `risk_level_filter` | Check |  | `1` |  | Shown when `doc.filters_section == 1`. |
| **Status Filter** | `status_filter` | Check |  | `1` |  | Shown when `doc.filters_section == 1`. |
| **Audit Type Filter** | `audit_type_filter` | Check |  | `1` |  | Shown when `doc.filters_section == 1`. |
| **Period Filter** | `period_filter` | Check |  | `1` |  | Shown when `doc.filters_section == 1`. |
| **Custom Filters** | `custom_filters` | Small Text |  |  |  | Shown when `doc.filters_section == 1`. |

### Permissions & Access

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Permissions** | `dashboard_permissions` | Check |  | `1` |  |  |
| **Allowed Roles** | `allowed_roles` | Small Text |  | `System Manager, Internal Auditor, Audit Manager` |  | Stored; dashboard access is governed by the DocType permissions. Shown when `doc.dashboard_permissions == 1`. |
| **Allowed Users** | `allowed_users` | Small Text |  |  |  | Shown when `doc.dashboard_permissions == 1`. |
| **Public Access** | `public_access` | Check |  |  |  | Reference setting; no controller depends on it. Shown when `doc.dashboard_permissions == 1`. |
| **Password Protected** | `password_protected` | Check |  |  |  | Shown when `doc.dashboard_permissions == 1`. |

### Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Audit Trail** | `audit_trail` | Check |  | `1` |  |  |
| **Created By** | `created_by` | Data |  |  |  | Read-only. |
| **Creation Date** | `creation_date` | Date |  |  |  | Read-only. |
| **Modified By** | `modified_by` | Data |  |  |  | Read-only. |
| **Last Modified** | `last_modified` | Datetime |  |  |  | Read-only. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Internal Auditor | v | v | v | v | v | v | v |
| Audit Manager | v |  |  |  | v | v | v |

## Behaviour

- The `dashboard_id` is generated as `MD-<year>-<NNNN>`; the document gets a system-generated name and `title_field` is `dashboard_title`.
- Validation: `A default dashboard already exists for {0}. Please uncheck 'Is Default Dashboard' for the existing dashboard first.` (error, `{0}` is the dashboard type) when you tick Is Default Dashboard and another dashboard of the same type is already default. When `is_default` becomes checked on update, the flag is cleared on the other dashboards of that type.
- On save, `created_by` and `creation_date` are set once and `modified_by` and `last_modified` every time.
- KPIs are calculated in `validate` when `kpi_section` is checked: engagement, findings and action KPIs always, and compliance KPIs only when `compliance_section` is also checked; `last_updated` is then set to now. With `kpi_section` unchecked no KPI is recalculated.
- Time period: Current Month, Last Month, Current Quarter, Last Quarter, Current Year and Last Year use calendar boundaries based on today; Custom Range uses `start_date` and `end_date`; All Time applies no date filter.
- Engagement KPIs: `total_engagements` counts Audit Engagements whose Period Start is on or after the start and Period End on or before the end; `completed_engagements` counts those with status Finalized or Issued; `in_progress_engagements` counts Fieldwork, Reporting, Management Review or Quality Review; `overdue_engagements` counts those with Period End before today and status not Finalized, Issued or Cancelled.
- Findings KPIs: findings of the engagements counted above (`total_findings`) and, per `risk_rating`, `critical_findings`, `high_findings`, `medium_findings` and `low_findings`. When no engagement is in range all five are 0.
- Compliance KPIs: from Compliance Check records (cancelled excluded) created in the period: `compliant_items` (status Compliant), `non_compliant_items` (status Non-Compliant), `pending_reviews` (draft documents) and `compliance_score` = compliant / all x 100; all four are 0 when there are no checks.
- Action KPIs: from Corrective Action Plans created in the period: `overdue_actions` (target completion date before today and status not Completed or Cancelled), `completed_actions` (status Completed) and `in_progress_actions` (status In Progress).
- Whitelisted `mkaguzi.reporting.doctype.management_dashboard.management_dashboard.refresh_dashboard(dashboard_name)` recalculates the KPIs, saves the dashboard and returns `{message: 'Dashboard refreshed successfully', last_updated}`.
- Whitelisted `get_dashboard_data(dashboard_name)` returns the stored KPI values, `last_updated` and, when `chart_configuration` is checked, chart data for the sources that are selected.
- Chart data: chart 1 to 4 are returned only when their data source is Engagement Status (Completed, In Progress, Overdue), Findings by Risk (Critical, High, Medium, Low), Compliance Status (Compliant, Non-Compliant, Under Review) or Actions Status (Completed, In Progress, Overdue) respectively and in that fixed pairing: chart 1 shows Engagement Status, chart 2 Findings by Risk, chart 3 Compliance Status and chart 4 Actions Status. Choosing Department Performance, or choosing a source in a slot other than its own, returns no chart for that slot. Each chart carries the type, title and colours.
- `generate_chart_data(dashboard)` is whitelisted but takes a dashboard document object and is used internally by `get_dashboard_data`.
- Whitelisted `create_default_dashboards()` creates a `Default <type>` dashboard for each of the five types that has no default, with Current Month, auto refresh on and a 30 minute interval, and shows `Created default dashboard: {0}`.
- `auto_refresh`, `refresh_interval`, the filter check boxes, `custom_filters`, `allowed_roles`, `allowed_users`, `public_access`, `password_protected` and `audit_trail` are stored settings; no controller or scheduled job reads them. KPIs are refreshed only on save or through `refresh_dashboard`.
- The dashboard has no form script; it is reached from the Reports and Analytics workspace.

## Related pages

- [Reference index](README.md)
