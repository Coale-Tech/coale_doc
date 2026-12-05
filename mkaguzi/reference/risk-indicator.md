---
title: Risk Indicator
order: 30
---

A Risk Indicator is a measurable metric (a KPI, risk metric, compliance score, anomaly measure or predictive measure) with a current value and a threshold. Its status moves between Active, Alert and Critical as the value approaches the threshold. Risk Managers and Auditors maintain indicators, and Risk Assessments link to them to feed the real-time risk score.

**Module:** Risk. **Kind:** tracks changes.

![Risk Indicator list](../images/risk-indicator-01-list.png)

![Risk Indicator form](../images/risk-indicator-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-RI-.YYYY.-.####`.

Title field: `indicator_name`.

Search fields: `indicator_name,module`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-RI-.YYYY.-.####` | Set once. |
| **Indicator ID** | `indicator_id` | Data |  |  |  | Read-only; not populated by any controller. Read-only. Not copied. List view. |
| **Indicator Name** | `indicator_name` | Data | v |  |  | List view. |
| **Module** | `module` | Select | v |  | `Financial`, `HR`, `Payroll`, `Inventory`, `Access Control`, `General` | List view. List filter. |
| **Indicator Type** | `indicator_type` | Select | v |  | `KPI`, `Risk Metric`, `Compliance Score`, `Anomaly Detection`, `Predictive` | Decides whether a high or a low value is treated as bad when the status is calculated. List view. List filter. |
| **Current Value** | `current_value` | Float |  |  |  | Entered manually or written by update_value; compared with the threshold on save. List view. |
| **Threshold Value** | `threshold_value` | Float |  |  |  | The reference for the Alert and Critical status rules; Critical is at 1.5 times (higher is worse) or 0.5 times (lower is worse) this value. |
| **Status** | `status` | Select |  | `Active` | `Active`, `Inactive`, `Alert`, `Critical` | Calculated on save when both value and threshold are set. List view. List filter. |

### Configuration - Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Description** | `description` | Text |  |  |  |  |
| **Calculation Method** | `calculation_method` | Select |  |  | `Count`, `Sum`, `Average`, `Percentage`, `Ratio`, `Custom Formula` | Custom Formula requires a data source; the other methods are stored for reference and are not evaluated by the form. |
| **Data Source** | `data_source` | Data |  |  |  |  |

### Scheduling - Scheduling

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Last Updated** | `last_updated` | Datetime |  |  |  |  |
| **Next Check Date** | `next_check_date` | Datetime |  |  |  | Set by update_value from the frequency. |
| **Frequency** | `frequency` | Select |  | `Daily` | `Real-time`, `Hourly`, `Daily`, `Weekly`, `Monthly` | Determines the next check date after a value update. |

### Analytics - Analytics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alert Triggers (JSON)** | `alert_triggers` | Long Text |  |  |  | Reference information; no automatic action depends on it. |
| **Historical Data (JSON)** | `historical_data` | Long Text |  |  |  | JSON list of recent values maintained by update_value; the last 30 points are kept. |
| **Trend Direction** | `trend_direction` | Select |  |  | `Improving`, `Stable`, `Declining`, `Volatile` | Calculated by update_value from the history. |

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

## Behaviour

- When `calculation_method` is Custom Formula and `data_source` is blank, the save is rejected with `Data Source is required for Custom Formula calculation method`.
- When both `current_value` and `threshold_value` are set, `status` is recalculated on save. For indicator types Risk Metric and Anomaly Detection (higher is worse): at or above the threshold is Alert, at or above 1.5 times the threshold is Critical, otherwise Active. For all other types (lower is worse): at or below the threshold is Alert, at or below 0.5 times the threshold is Critical, otherwise Active.
- `update_value(new_value)` sets `current_value`, stamps `last_updated`, recalculates the status, appends `{timestamp, value, old_value}` to `historical_data` (the last 30 points are kept), recalculates `trend_direction` and sets `next_check_date` from `frequency` (Real-time now, Hourly 1 hour, Daily 1 day, Weekly 7 days, Monthly 30 days), then saves.
- Trend direction: fewer than 3 history points is Stable. Otherwise the first-half average is compared with the second-half average. A change under 5 percent is Stable. A rise of more than 10 percent is Declining for Risk Metric and Anomaly Detection and Improving for other types; a fall of more than 10 percent is the reverse. Changes between 5 and 10 percent are Volatile.
- Whitelisted `calculate_indicator_value(indicator_name, data_source=None)` calls `update_value` with a computed value. The built-in standard and custom-formula calculators return 0, so this endpoint records 0 unless extended.
- Whitelisted `get_risk_dashboard_data(module=None)` returns the indicators with a status summary, a per-module summary (total, alerts, critical) and `total_indicators`.
- Whitelisted `bulk_update_indicators(indicator_ids, updates)` applies an `updates` dictionary keyed by indicator name to each listed indicator.
- The DocType has no form script and no custom buttons. It is listed on the Risk and Compliance workspace.

## Related pages

- [Reference index](README.md)
