---
title: Risk Assessment
order: 20
---

A Risk Assessment is a periodic or continuous evaluation of the organisation's risks for a fiscal year. It holds a risk register, an action plan, and optional risk indicators, anomaly alerts and triggers, and it calculates an overall risk score and rating. Risk Managers prepare it, Audit Managers review and approve it through the Risk Assessment Approval workflow, and the approved results feed the audit plan, the Risk Heatmap page and the dashboards.

**Module:** Risk. **Kind:** tracks changes.

![Risk Assessment list](../images/risk-assessment-01-list.png)

![Risk Assessment form](../images/risk-assessment-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-RSK-.YYYY.-.#####`.

Title field: `assessment_name`.

Search fields: `assessment_name,assessment_type,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-RSK-.YYYY.-.#####` | Set once. |
| **Assessment ID** | `assessment_id` | Data |  |  |  | Read-only; generated as RA-year-number when blank. Read-only. Not copied. List view. |
| **Assessment Name** | `assessment_name` | Data | v |  |  | List view. |
| **Assessment Date** | `assessment_date` | Date | v |  |  | List view. List filter. |
| **Fiscal Year** | `fiscal_year` | Link | v |  | -> `Fiscal Year` | Selects the year used for trend analysis and for filtering on the Risk Heatmap page. List filter. |
| **Assessment Period** | `assessment_period` | Select | v |  | `Annual`, `Mid-Year`, `Quarterly`, `Ad-hoc`, `Continuous` |  |
| **Assessment Type** | `assessment_type` | Select |  | `Traditional` | `Traditional`, `Real-time`, `Predictive`, `Hybrid` | Traditional is calculated from the register only; Real-time, Predictive and Hybrid also calculate the real-time score, trend and linked alerts; Predictive and Hybrid also calculate ML insights and the forecast. List view. List filter. |
| **Assessment Team** | `assessment_team` | Table |  |  | -> `Assessment Team Member` (child table) |  |
| **Assessment Scope** | `assessment_scope` | Text Editor |  |  |  |  |
| **Methodology** | `methodology` | Small Text |  |  |  |  |
| **Status** | `status` | Select |  | `Planning` | `Planning`, `In Progress`, `Review`, `Finalized`, `Approved`, `Continuous Monitoring` | Controlled by the Risk Assessment Approval workflow; hooks log every change as a comment. List view. List filter. |

### Monitoring - Real-time Monitoring

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Automated Triggers** | `automated_triggers` | Table |  |  | -> `Assessment Trigger` (child table) | Stored for reference; no code evaluates the Assessment Trigger rows. |

### Risk Indicators - Risk Indicators Integration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Indicators** | `risk_indicators` | Table |  |  | -> `Risk Indicator Link` (child table) | Rows feed the indicator component of the real-time score. |

### Anomaly Detection - Anomaly Detection

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Anomaly Alerts** | `anomaly_alerts` | Table |  |  | -> `Anomaly Alert Link` (child table) | Replaced on save with recent open alerts for Real-time, Predictive and Hybrid types. |

### Analytics & Results - Predictive Analytics

![Risk Assessment form, Analytics & Results tab with the risk register, action plan and overall risk score](../images/risk-assessment-06-tab-analytics-and-results.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **ML Insights** | `ml_insights` | JSON |  |  |  | JSON written only for Predictive and Hybrid assessments. Read-only. |
| **Risk Forecasting** | `risk_forecasting` | JSON |  |  |  | JSON six-period forecast written only for Predictive and Hybrid assessments with at least 3 historical scores. Read-only. |
| **Risk Register** | `risk_register` | Table | v |  | -> `Risk Assessment Register` (child table) |  |
| **Action Plan** | `action_plan` | Table |  |  | -> `Risk Assessment Action` (child table) |  |
| **Overall Risk Score** | `overall_risk_score` | Float |  |  |  | Rounded average of the register rows' inherent risk scores. Read-only. |
| **Overall Risk Rating** | `overall_risk_rating` | Select |  |  | `Very Low`, `Low`, `Medium`, `High`, `Very High` | Calculated on save from the register ratings and the average score. Read-only. |
| **Exceeds Risk Appetite** | `exceeds_risk_appetite` | Check |  |  |  | Set when the overall rating is above what the approved Risk Appetite Framework tolerates. Set from the approved Risk Appetite Framework; 0 when the framework is not Approved. Read-only. |
| **Real-time Risk Score** | `real_time_risk_score` | Float |  |  |  | Weighted blend of the overall score, indicator deviation and open alert weights; only calculated for Real-time, Predictive and Hybrid types. Read-only. |
| **Risk Trend Direction** | `risk_trend_direction` | Select |  |  | `Improving`, `Stable`, `Deteriorating`, `Unknown` | Slope of the last six approved assessments of the same fiscal year; Unknown with fewer than three. Read-only. |
| **Risk Heat Map Data** | `risk_heat_map_data` | JSON |  |  |  | JSON grid rebuilt on every save; not used by the Risk Heatmap page. Read-only. |
| **Top Risks** | `top_risks` | Table |  |  | -> `Top Risk Summary` (child table) | Stored for reference; no code fills the Top Risk Summary table. Read-only. |
| **Assessment Summary** | `assessment_summary` | Text Editor |  |  |  |  |
| **Recommendations** | `recommendations` | Text Editor |  |  |  |  |
| **Prepared By** | `prepared_by` | Link |  |  | -> `User` |  |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` |  |
| **Approved By** | `approved_by` | Link |  |  | -> `User` | Must be filled before the status can become Approved; the workflow does not fill it. |
| **Approval Date** | `approval_date` | Date |  |  |  | Set to today when Approved is saved with the field blank. |

## Child tables

### Assessment Team Member

Child table in field `assessment_team` (**Assessment Team**).

A row on [Risk Assessment](risk-assessment.md) naming a user on the assessment team and their role (Lead, Member, Subject Matter Expert or Observer).

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Team Member** | `team_member` | Link | v |  | -> `User` | List view. |
| **Role** | `role` | Select | v |  | `Lead`, `Member`, `Subject Matter Expert`, `Observer` | List view. |

### Assessment Trigger

Child table in field `automated_triggers` (**Automated Triggers**).

A row on [Risk Assessment](risk-assessment.md) describing a condition that should prompt a re-assessment (a threshold breach, an anomaly, a schedule, an event or an indicator).

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Trigger ID** | `trigger_id` | Data |  |  |  | Read-only. Not copied. List view. |
| **Trigger Name** | `trigger_name` | Data | v |  |  | List view. |
| **Trigger Type** | `trigger_type` | Select | v |  | `Threshold Breach`, `Anomaly Detection`, `Schedule-based`, `Event-based`, `Indicator-based` | Stored for reference; no code evaluates assessment triggers. List view. List filter. |
| **Condition Field** | `condition_field` | Data |  |  |  |  |
| **Condition Operator** | `condition_operator` | Select |  |  | `Equals`, `Not Equals`, `Greater Than`, `Less Than`, `Greater Than or Equal`, `Less Than or Equal`, `Contains`, `Not Contains`, `In`, `Not In` |  |
| **Condition Value** | `condition_value` | Data |  |  |  |  |
| **Frequency** | `frequency` | Select |  |  | `Real-time`, `Hourly`, `Daily`, `Weekly`, `Monthly`, `Quarterly` | List view. |
| **Active** | `active` | Check |  | `1` |  | Stored for reference; no code evaluates assessment triggers. |
| **Last Triggered** | `last_triggered` | Datetime |  |  |  | Read-only. |
| **Next Trigger** | `next_trigger` | Datetime |  |  |  | Read-only. |
| **Notification Settings** | `notification_settings` | JSON |  |  |  | JSON Reference information; no automatic action depends on it. |

### Risk Indicator Link

Child table in field `risk_indicators` (**Risk Indicators**).

A row on [Risk Assessment](risk-assessment.md) linking a [Risk Indicator](risk-indicator.md) with a weight, so that the indicator contributes to the assessment's real-time risk score.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Link ID** | `link_id` | Data | v |  |  | Unique. List view. |
| **Risk Indicator** | `risk_indicator` | Link | v |  | -> [Risk Indicator](risk-indicator.md) |  |
| **Indicator Name** | `indicator_name` | Data |  |  |  | Read-only. |
| **Current Value** | `current_value` | Float |  |  |  | Read-only. |
| **Threshold Status** | `threshold_status` | Select |  |  | `Normal`, `Warning`, `Critical`, `Unknown` | Read-only. |
| **Weight** | `weight` | Float |  | `1.0` |  | Weight factor for risk calculation (0.1 to 5.0) Stored with the link (default 1.0, range 0.1 to 5.0); the real-time score calculation does not apply it. |
| **Last Updated** | `last_updated` | Datetime |  |  |  | Read-only. |
| **Monitoring Active** | `monitoring_active` | Check |  | `1` |  | Reference information; no automatic action depends on it. |

- The parent reads the linked indicator's current value and threshold when calculating `real_time_risk_score`. The calculation reads an `upper_threshold` value from the indicator; a Risk Indicator stores its threshold in `threshold_value`, so a link that cannot supply the value is skipped and contributes 0.

### Anomaly Alert Link

Child table in field `anomaly_alerts` (**Anomaly Alerts**).

A row on [Risk Assessment](risk-assessment.md) that links an [Anomaly Alert](anomaly-alert.md) to the assessment. The parent fills this table automatically for Real-time, Predictive and Hybrid assessments.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Link ID** | `link_id` | Data | v |  |  | Unique. List view. |
| **Anomaly Alert** | `anomaly_alert` | Link | v |  | -> [Anomaly Alert](anomaly-alert.md) |  |
| **Alert Type** | `alert_type` | Data |  |  |  | Read-only. |
| **Severity** | `severity` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Read-only. |
| **Confidence Score** | `confidence_score` | Float |  |  |  | Read-only. |
| **Alert Status** | `alert_status` | Select |  |  | `Open`, `Investigating`, `Resolved`, `False Positive` | Read-only. |
| **Detected Date** | `detected_date` | Date |  |  |  | Read-only. |
| **Included in Assessment** | `included_in_assessment` | Check |  | `1` |  | Stored with the link; the score calculation does not read it. |

- The parent replaces the table on save with up to 10 Open or Investigating alerts detected in the last 30 days, and the open alerts in it contribute to the real-time score by severity (Low 5, Medium 10, High 20, Critical 25, capped at 25 in total).

### Risk Assessment Register

Child table in field `risk_register` (**Risk Register**).

A row on [Risk Assessment](risk-assessment.md) describing one identified risk: its category, likelihood and impact scores, existing controls, owner and response. The parent aggregates these rows into the overall score, the Risk Heatmap page and the audit candidate ratings.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk ID** | `risk_id` | Data | v |  |  | List view. |
| **Auditable Entity** | `auditable_entity` | Link |  |  | -> [Audit Universe](audit-universe.md) | Links the risk to an Audit Universe record; the nightly refresh uses the highest inherent rating of rows pointing at an entity. |
| **Risk Title** | `risk_title` | Data | v |  |  | List view. |
| **Risk Description** | `risk_description` | Text | v |  |  | List view. |
| **Risk Category** | `risk_category` | Select | v |  | `Strategic`, `Financial`, `Operational`, `Compliance`, `IT`, `Reputational`, `Legal` | List view. List filter. |
| **Risk Subcategory** | `risk_subcategory` | Data |  |  |  |  |
| **Threat Source** | `threat_source` | Small Text |  |  |  |  |
| **Vulnerability** | `vulnerability` | Small Text |  |  |  |  |
| **Existing Controls** | `existing_controls` | Text |  |  |  |  |
| **Likelihood Score** | `likelihood_score` | Int | v |  |  | Used by the Risk Heatmap page, which expects a whole number from 1 to 5; rows outside that range are skipped. List view. |
| **Likelihood Rationale** | `likelihood_rationale` | Text |  |  |  |  |
| **Impact Score** | `impact_score` | Int | v |  |  | Used by the Risk Heatmap page, which expects a whole number from 1 to 5; rows outside that range are skipped. List view. |
| **Impact Rationale** | `impact_rationale` | Text |  |  |  |  |
| **Inherent Risk Score** | `inherent_risk_score` | Int |  |  |  | Read-only. List view. |
| **Inherent Risk Rating** | `inherent_risk_rating` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Read by the Risk Assessment overall rating calculation and by the nightly Audit Universe refresh. Read-only. List view. |
| **Control Effectiveness** | `control_effectiveness` | Select |  |  | `Strong`, `Adequate`, `Weak`, `None` |  |
| **Control Effectiveness Score** | `control_effectiveness_score` | Int |  |  |  | Read-only. |
| **Residual Risk Score** | `residual_risk_score` | Int |  |  |  | Used by the top risks and entity aggregation APIs for ordering and averaging. Read-only. |
| **Residual Risk Rating** | `residual_risk_rating` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Read-only. |
| **Risk Owner** | `risk_owner` | Link |  |  | -> `User` |  |
| **Risk Response** | `risk_response` | Select |  |  | `Avoid`, `Mitigate`, `Transfer`, `Accept` |  |
| **Action Plan** | `action_plan` | Text |  |  |  |  |
| **Target Risk Score** | `target_risk_score` | Int |  |  |  |  |
| **Priority Rank** | `priority_rank` | Int |  |  |  | Reference information; no automatic action depends on it. Read-only. |

- Enter **Inherent Risk Score** and the ratings on the register rows yourself, or create the assessment through `mkaguzi.api.risk.create_risk_assessment`, which writes the impact and likelihood scores on each row.
- Row formulas as written: inherent score = impact x likelihood; ratings 16 or more Very High, 12 or more High, 8 or more Medium, 4 or more Low, otherwise Very Low. Residual score = inherent score x control multiplier (Very Effective 0.2, Effective 0.4, Partially Effective 0.7, otherwise 1.0); residual ratings 12 or more Very High, 8 or more High, 4 or more Medium, 2 or more Low, otherwise Very Low.
- The rating fields on this row offer the options Low, Medium, High and Critical, and the control effectiveness field offers Strong, Adequate, Weak and None.

### Risk Assessment Action

Child table in field `action_plan` (**Action Plan**).

A row on [Risk Assessment](risk-assessment.md) in the Action Plan table: a planned response with an owner, a priority, a target date and a status.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action ID** | `action_id` | Data | v |  |  | List view. |
| **Action Description** | `action_description` | Text | v |  |  | List view. |
| **Action Type** | `action_type` | Select | v |  | `Control Enhancement`, `Process Improvement`, `Training`, `Monitoring`, `Policy Change`, `System Enhancement`, `Other` |  |
| **Priority** | `priority` | Select | v |  | `Critical`, `High`, `Medium`, `Low` | List view. |
| **Responsible Party** | `responsible_party` | Link | v |  | -> `User` |  |
| **Target Completion Date** | `target_completion_date` | Date | v |  |  | Required; not used for reminders by any controller. |
| **Estimated Cost** | `estimated_cost` | Currency |  |  |  |  |
| **Resource Required** | `resource_required` | Text |  |  |  |  |
| **Status** | `status` | Select |  | `Not Started` | `Not Started`, `In Progress`, `Completed`, `Cancelled`, `On Hold` | Not Started by default; maintained manually. List view. |
| **Actual Completion Date** | `actual_completion_date` | Date |  |  |  |  |
| **Effectiveness Review Date** | `effectiveness_review_date` | Date |  |  |  |  |
| **Review Notes** | `review_notes` | Text |  |  |  |  |

### Top Risk Summary

Child table in field `top_risks` (**Top Risks**).

A row on [Risk Assessment](risk-assessment.md) intended to summarise the highest-ranked risks (rank, title, residual score and rating).

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Rank** | `rank` | Int | v |  |  | Entered manually; no code fills this table. List view. |
| **Risk Title** | `risk_title` | Data | v |  |  | List view. |
| **Residual Risk Score** | `residual_risk_score` | Int | v |  |  | List view. |
| **Risk Rating** | `risk_rating` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | List view. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Risk Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- `Fiscal Year` (stock Frappe/ERPNext DocType): via `fiscal_year`
- `User` (stock Frappe/ERPNext DocType): via `prepared_by`, `reviewed_by`, `approved_by`, `Assessment Team Member.team_member`, `Risk Assessment Register.risk_owner`, `Risk Assessment Action.responsible_party`
- [Risk Indicator](risk-indicator.md): via `Risk Indicator Link.risk_indicator`
- [Anomaly Alert](anomaly-alert.md): via `Anomaly Alert Link.anomaly_alert`
- [Audit Universe](audit-universe.md): via `Risk Assessment Register.auditable_entity`

## Behaviour

- If `assessment_id` is blank it is set to `RA-<year>-<NNN>`, where `NNN` is a running number padded to three digits.
- The overall score is calculated from the Risk Register rows that have an `inherent_risk_score`: `overall_risk_score` is the rounded average. `overall_risk_rating` is Very High when any row is rated Very High; otherwise High when any row is rated High or the average is 12 or more; otherwise Medium when the average is 8 or more; otherwise Low. When no row has an inherent score the overall fields are not changed.
- `exceeds_risk_appetite` is set from the approved [Risk Appetite Framework](risk-appetite-framework.md). When the overall rating exceeds the approved appetite the form shows the message `Overall rating {0} exceeds the approved risk appetite ({1}). Escalate per the Framework.` with the rating and the framework's overall appetite level.
- Saving with status Approved and no Approved By is rejected with `Approved By is required when status is Approved`. When Approved is saved, `approval_date` is set to today if blank. The controller also rejects a status of Rejected without Approved By (`Rejected By is required when status is Rejected`); Rejected is not one of the status options.
- For assessment types Real-time, Predictive and Hybrid, `real_time_risk_score` is calculated as round(base score x 0.4 + indicator score x 0.4 + anomaly score x 0.2). The base score is `overall_risk_score`. The indicator score is the average over the Risk Indicator Link rows of min(2 x |current value - threshold|, 25). The anomaly score adds the weights of linked Open or Investigating alerts (Low 5, Medium 10, High 20, Critical 25) and is capped at 25.
- For the same three types, `risk_trend_direction` is calculated from the last six Approved assessments of the same fiscal year in date order, using the slope of a least-squares line through their overall scores. A slope above 0.5 is Deteriorating, below -0.5 is Improving, otherwise Stable. Fewer than three scores gives Unknown.
- `risk_heat_map_data` is rebuilt on save as JSON: a 5 by 5 grid (Very Low to Very High) counting register rows by inherent rating and by a likelihood band derived from `likelihood_score`. Cell colours come from impact x likelihood: 16 or more `#dc3545`, 12 or more `#fd7e14`, 6 or more `#ffc107`, otherwise `#28a745`. The Risk Heatmap page does not read this field.
- For Real-time, Predictive and Hybrid types, the Anomaly Alerts table is replaced on save with up to 10 of the most recent Open or Investigating [Anomaly Alert](anomaly-alert.md) records detected in the last 30 days. Rows you add by hand to that table are overwritten.
- For Predictive and Hybrid types, `ml_insights` (distribution analysis, 2-sigma outliers, indicator correlations, alert clusters and a confidence level) and `risk_forecasting` (a six-period linear forecast in 30-day steps, bounded 1 to 25, with a plus or minus 15 percent interval) are rebuilt on save when enough history exists. Distribution analysis needs at least 5 register scores, outlier detection needs 4, and the forecast needs 3 historical scores.
- Status changes are logged: when `status` changes on an existing record, an Info comment `Status changed from <old> to <new>` is added.
- The Risk Register table is mandatory; the scores you see on rows are those you enter or the API writes.
- Whitelisted methods in this module: `get_risk_heat_map(assessment_id)`, `get_risk_trends(limit=12)`, `get_ml_insights`, `get_risk_forecasting`, `trigger_real_time_assessment` (recalculates and saves, returning `success`, `real_time_score`, `trend_direction`) and `get_assessment_dashboard_data`. See the API reference.
- The Risk Agent creates Real-time assessments named `<module> Risk Assessment <date>` with type Real-time and period Continuous.
- There is no form script: the form has no custom buttons. Status transitions are performed with the workflow action buttons.

## Related pages

- [Reference index](README.md)
