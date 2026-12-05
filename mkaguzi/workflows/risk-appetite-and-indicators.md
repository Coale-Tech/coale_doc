---
title: Risk appetite and indicators
order: 30
---

The [Risk Appetite Framework](../reference/risk-appetite-framework.md) records how much risk the organisation is willing to accept, overall and per risk category, and flags audit universe entities and risk assessments whose rating goes beyond it. A [Risk Indicator](../reference/risk-indicator.md) is a measurable metric with a threshold; its status moves from Active to Alert to Critical as the value approaches the threshold, and indicators can be linked to a risk assessment. This page explains how to set both up, how the system compares ratings with appetite, and how to read the appetite status through the API.

## Goal

- Record and approve a risk appetite framework with appetite statements and exposure thresholds.
- See which Audit Universe records and Risk Assessments exceed the approved appetite.
- Track exposure against each statement and read the breach status.
- Maintain risk indicators and link them to risk assessments.

## Prerequisites

| Task | Roles |
|---|---|
| Edit the Risk Appetite Framework | Chief Audit Executive, Risk Manager, System Manager (full access); Audit Manager, Auditor and Audit Committee Member read |
| Create and edit Risk Indicators | Chief Audit Executive, Audit Manager, Risk Manager, Auditor, System Manager (the Chief Audit Executive and System Manager can also delete); Audit Committee Member reads |

- Before the framework can be Approved you need the date the board approved it, the user who approved it as Chief Audit Executive, and at least one appetite statement.
- The ratings the framework is compared with come from [Audit universe and risk assessment](audit-universe-and-risk-assessment.md).

## Part 1: Record the risk appetite framework

The framework is a single record: there is one form for the whole site, not a list.

### 1. Open the form

Open **Internal Audit** > **Risk** > **Risk Appetite Framework**.

![Risk Appetite Framework form](../images/risk-appetite-framework-02-form.png)

### 2. Fill the Identity tab

| Field | Required | Notes |
|---|---|---|
| Framework Name | Yes | Default `Enterprise Risk Appetite Framework`. |
| Version | No | Default `1.0`. |
| Effective Date | Yes | |
| Next Review Date | No | |
| Status | Yes | Draft, Approved, Under Review, Archived. Default Draft. Only **Approved** switches the appetite comparison on. |
| Approved by Board On | No | Required before Status can be Approved. |
| Approved by CEO | No | Link to User. |
| Approved by CAE | No | Link to User. Required before Status can be Approved. |

### 3. Fill the Appetite tab

| Field | Notes |
|---|---|
| Appetite Statements | Table, one row per risk category (see below). |
| Overall Appetite Level | Required. Risk Averse, Cautious, Balanced, Open, Risk Seeking. Default Balanced. Sets the highest rating that is tolerated. |
| Appetite Narrative, Key Metrics | Text editors. |

Each appetite statement row has:

| Column | Required | Notes |
|---|---|---|
| Risk Category | Yes | Strategic, Operational, Financial, Compliance, Reputational, Technology, Cyber Security, Third-Party, Legal, ESG, Human Capital |
| Appetite Level | Yes | Zero Tolerance, Risk Averse, Cautious, Balanced, Open, Risk Seeking |
| Appetite Statement | Yes | The statement in your own words |
| Acceptable Exposure Threshold | No | Currency |
| Risk Indicator Metric | No | Free text naming the measure |
| Current Exposure | No | Currency; update it as exposure changes |
| Breach Status | Calculated | Within Appetite (default), Approaching Limit, Breached |
| Last Assessed Date | No | |
| Responsible Owner | No | Link to User |
| Escalation Path | No | Free text |

### 4. Fill the remaining tabs

- **Boundaries & Governance**: **Regulatory Zero Tolerance**, **Fraud Zero Tolerance** and **Safety Zero Tolerance** check boxes (default on), **Tolerance Notes**, **Governance Structure**, **Escalation Criteria**, **Breach Response Procedure**.
- **References**: **COSO Alignment** and **ISO 31000 Alignment** check boxes (default on) and **External References**.

**Notes.** The three zero tolerance check boxes are reference information. A statement's Breach Status is shown on the form and returned by the API; send notices and start escalations yourself.

### 5. Approve it

Set **Status** to **Approved** and save. If anything is missing you see `Cannot mark Approved without: {0}`, where `{0}` lists the missing items from: Board approval date, CAE approver, At least one appetite statement.

## Part 2: How appetite is compared with ratings

When the framework is Approved, two records compare their rating with the **Overall Appetite Level** each time they are saved:

| Overall Appetite Level | Highest rating tolerated |
|---|---|
| Risk Averse | Low |
| Cautious | Medium |
| Balanced | Medium |
| Open | High |
| Risk Seeking | Very High |

The ratings are ordered Very Low, Low, Medium, High, Very High, and a Critical rating is treated as Very High. A rating above the highest tolerated rating sets **Exceeds Risk Appetite** to 1 on:

- the **Audit Universe** record, compared with its **Residual Risk Rating**;
- the **Risk Assessment**, compared with its **Overall Risk Rating**, and the form also shows `Overall rating {0} exceeds the approved risk appetite ({1}). Escalate per the Framework.`

Example: with Overall Appetite Level **Cautious** (tolerates Medium), an Audit Universe record with a Residual Risk Rating of High is flagged and one rated Medium is not. While the framework is Draft, Under Review or Archived, nothing is flagged.

The flag is recalculated when the record is saved, not when the framework changes. After you approve or change the framework, existing records keep their old flag until they are saved again. See the save-twice note for the Audit Universe in [Audit universe and risk assessment](audit-universe-and-risk-assessment.md).

### Breach status of each statement

On every save of the framework, when both **Acceptable Exposure Threshold** and **Current Exposure** are non-zero, **Breach Status** is set from current exposure divided by the threshold:

| Ratio | Breach Status |
|---|---|
| 1.0 or more | Breached |
| 0.8 or more, below 1.0 | Approaching Limit |
| Below 0.8 | Within Appetite |

Example: threshold 500,000 and current exposure 420,000 give 0.84, so the statement is Approaching Limit. With exposure 510,000 the ratio is 1.02 and it is Breached. If either value is 0 the status is left unchanged.

To update exposure without opening the form, call `mkaguzi.api.risk.update_current_exposure` with `category` and `exposure`. It sets **Current Exposure** on the first statement of that category, saves the framework, which recalculates the breach status, and returns `updated`, or `not_found` when no statement has that category. The caller needs write permission on the framework. An empty category returns `category is required`.

## Part 3: Read the appetite status

`mkaguzi.api.risk.get_appetite_status` returns the current picture. It takes no arguments and applies no permission check of its own beyond a logged-in session.

```
GET /api/method/mkaguzi.api.risk.get_appetite_status
```

The response `message` has this shape:

| Key | Content |
|---|---|
| `framework_status` | The framework's Status. |
| `overall_appetite` | The Overall Appetite Level. |
| `summary` | Counts of statements for `Within Appetite`, `Approaching Limit` and `Breached`. |
| `statements` | One entry per statement: `category`, `appetite_level`, `statement`, `threshold`, `current`, `breach_status`, `owner`. |
| `total_statements` | Number of statements. |

Statements with no stored Breach Status count as Within Appetite. See the [API reference](../developer/api-reference.md).

## Part 4: Maintain risk indicators

### 1. Open the list

Open **Internal Audit** > **Risk** > **Risk Indicator**. The **Risk and Compliance** workspace lists it as well.

![Risk Indicator list](../images/risk-indicator-01-list.png)

### 2. Create an indicator

Choose **Add Risk Indicator**.

| Field | Required | Notes |
|---|---|---|
| Series | No | `IIA-RI-.YYYY.-.####`. |
| Indicator ID | No | Read-only. Not filled by the system. |
| Indicator Name | Yes | |
| Module | Yes | Financial, HR, Payroll, Inventory, Access Control, General. |
| Indicator Type | Yes | KPI, Risk Metric, Compliance Score, Anomaly Detection, Predictive. Decides whether a high or a low value is bad (see below). |
| Current Value | No | Float. Enter it by hand. |
| Threshold Value | No | Float. The reference for Alert and Critical. |
| Status | No | Active, Inactive, Alert, Critical. Default Active. |

![Risk Indicator form](../images/risk-indicator-02-form.png)

The **Configuration** tab:

| Field | Notes |
|---|---|
| Description | Text. |
| Calculation Method | Count, Sum, Average, Percentage, Ratio, Custom Formula. Custom Formula requires a **Data Source**: saving without one shows `Data Source is required for Custom Formula calculation method`. The other methods are stored for reference and are not evaluated by the form. |
| Data Source | Free text. |

The **Scheduling** tab holds **Last Updated**, **Next Check Date** and **Frequency** (Real-time, Hourly, Daily, Weekly, Monthly; default Daily). The **Analytics** tab holds **Alert Triggers (JSON)**, **Historical Data (JSON)** and **Trend Direction** (Improving, Stable, Declining, Volatile).

### 3. How the status is calculated

Each time you save, the status is recalculated from **Current Value** and **Threshold Value** when both have a value. A manually chosen status such as Inactive is replaced by the calculated one.

| Indicator Type | A high value is | Alert when | Critical when |
|---|---|---|---|
| Risk Metric, Anomaly Detection | worse | value at or above the threshold | value at or above 1.5 times the threshold |
| KPI, Compliance Score, Predictive | better | value at or below the threshold | value at or below 0.5 times the threshold |

Otherwise the status is Active. Examples: a Risk Metric with threshold 10 is Active at 9, Alert at 12 and Critical at 15. A KPI with threshold 80 is Active at 85, Alert at 75 and Critical at 40.

### 4. Values, history and trend

The form does not keep a history of values. The history and trend are written by the system routine `update_value`, which sets **Current Value**, stamps **Last Updated**, recalculates the status, adds `{timestamp, value, old_value}` to **Historical Data (JSON)** (the last 30 points are kept), recalculates **Trend Direction** and sets **Next Check Date** from the **Frequency** (Real-time now, Hourly 1 hour, Daily 1 day, Weekly 7 days, Monthly 30 days). Trend Direction compares the average of the first half of the history with the second half: fewer than three points gives Stable; a change under 5 percent is Stable; a rise of more than 10 percent is Declining for Risk Metric and Anomaly Detection and Improving for the other types (a fall is the reverse); changes between 5 and 10 percent are Volatile.

The whitelisted methods around indicators are:

| Method | Behaviour |
|---|---|
| `mkaguzi.risk.doctype.risk_indicator.risk_indicator.get_risk_dashboard_data` | Optional `module`. Returns the indicators with a status summary, a summary per module (total, alerts, critical) and `total_indicators`. |
| `mkaguzi.risk.doctype.risk_indicator.risk_indicator.bulk_update_indicators` | `indicator_ids` (JSON list) and `updates` (JSON object keyed by indicator name, each a dictionary of field values). Sets the fields and saves each listed indicator; returns `updated_count`. A failure shows `Failed to update indicators`. |
| `mkaguzi.risk.doctype.risk_indicator.risk_indicator.calculate_indicator_value` | `indicator_name`, `data_source`. Calls `update_value` with a calculated value. |

**Notes.** The built-in calculators behind `calculate_indicator_value` return 0, so that method records the value 0 unless you extend it. `bulk_update_indicators` saves the values you pass without adding history points. **Indicator ID** and **Alert Triggers (JSON)** are reference information. The hourly and daily **Frequency** values set **Next Check Date**; maintain **Current Value** by hand or through the API. The batch routine that the synchronisation manager would use to recalculate Count, Sum and Average indicators reads a source DocType, filter and value field that the Risk Indicator form does not have, so it finds no indicators. See [Extending Mkaguzi](../developer/extending-mkaguzi.md).

### 5. Link indicators to an assessment

On a [Risk Assessment](audit-universe-and-risk-assessment.md) of type Real-time, Predictive or Hybrid, open the **Risk Indicators** tab and add a row per indicator:

| Column | Notes |
|---|---|
| Link ID | Required. Your identifier. |
| Risk Indicator | Required. Link to the indicator. |
| Indicator Name, Current Value, Threshold Status (Normal, Warning, Critical, Unknown), Last Updated | Read-only. |
| Weight | Default 1.0. Stored with the link. |
| Monitoring Active | Default on. Stored with the link. |

The real-time score of the assessment is meant to include the average distance of each linked indicator from its threshold (the lesser of twice the distance and 25). **Notes.** That part of the calculation reads an upper threshold value that a Risk Indicator does not store, so a linked indicator contributes 0 to the real-time score; **Weight** and **Monitoring Active** are reference settings. See [Audit universe and risk assessment](audit-universe-and-risk-assessment.md) for the full real-time score.

## How to verify

1. Set the framework to **Approved** with Overall Appetite Level **Risk Averse** (tolerates Low) and an appetite statement, then open an Audit Universe record rated Medium or higher and save it: **Exceeds Risk Appetite** is ticked. Save a second time if the residual rating was only just calculated.
2. On a statement, enter an Acceptable Exposure Threshold and a Current Exposure of 90 percent of it and save: the row shows **Approaching Limit**.
3. Call `get_appetite_status` and check that `summary` counts match the rows.
4. Create a Risk Metric indicator with threshold 10 and current value 12 and save: **Status** becomes **Alert**; change the value to 15 and save: **Critical**.

## Common errors

| Message or symptom | Cause and fix |
|---|---|
| `Cannot mark Approved without: {0}` | Fill the listed items: Board approval date (**Approved by Board On**), CAE approver (**Approved by CAE**), at least one appetite statement. |
| `category is required` | `update_current_exposure` was called with an empty category. |
| `not_found` returned by `update_current_exposure` | No appetite statement has that **Risk Category**. Check the spelling against the Risk Category options. |
| Nothing is ever flagged as exceeding appetite | The framework Status is not Approved, or the **Overall Appetite Level** tolerates the rating (see the table in Part 2). |
| `Data Source is required for Custom Formula calculation method` | Calculation Method is Custom Formula and **Data Source** is blank. |
| Breach Status does not change | Either the threshold or the current exposure is 0. |
| Indicator status reverts after you set it by hand | The status is recalculated on save when both values are present. |

## Related pages

- [Risk Appetite Framework](../reference/risk-appetite-framework.md), including the Risk Appetite Statement table
- [Risk Indicator](../reference/risk-indicator.md), including the Risk Indicator Link table
- [Audit universe and risk assessment](audit-universe-and-risk-assessment.md)
- [Continuous monitoring](continuous-monitoring.md)
- [Risk Heatmap](../reports/risk-heatmap.md)
- [API reference](../developer/api-reference.md)
