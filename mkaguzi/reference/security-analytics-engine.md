---
title: Security Analytics Engine
order: 440
---

Configures a security analytics engine: data sources, detection settings, alert rules, notification channels and the logs the engine writes. Security analysts and system managers maintain it, and every engine whose status is Active is run by an hourly job that turns repeated failed logins into Anomaly Alerts. The detection implemented today is the failed-login check; the other configuration sections are validated and stored.

**Module:** Security. **Kind:** tracks changes.

![Security Analytics Engine list view with a sample record](../images/security-analytics-engine-01-list.png)

![Security Analytics Engine form, Details tab with sample data](../images/security-analytics-engine-02-form.png)

## Naming

Named by the value of the `analytics_engine_id` field.

Title field: `engine_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Analytics Engine ID** | `analytics_engine_id` | Data | v |  |  | Document name; generated as SAE-<8 upper case hex> when left blank. Unique. List view. |
| **Engine Name** | `engine_name` | Data | v |  |  | List view. |
| **Engine Version** | `engine_version` | Data |  | `1.0.0` |  |  |
| **Description** | `description` | Text Editor |  |  |  |  |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Maintenance`, `Suspended`, `Retired` | Active engines are run hourly; changing to Active also queues an immediate run; Draft, Maintenance, Suspended and Retired engines are skipped. |

### Configuration - Data Sources Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Data Sources** | `security_data_sources` | JSON |  |  |  | Mandatory; each source needs type, source, frequency and retention; stored, not used for collection. |
| **Log Sources** | `log_sources` | JSON |  |  |  |  |
| **Threat Intelligence Feeds** | `threat_intelligence_feeds` | JSON |  |  |  | Reference configuration (the threat_feeds field is the one validated). |

### Configuration - Analytics Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Real-time Analytics** | `real_time_analytics` | JSON |  |  |  | Mandatory; must contain an enabled key; the hourly job does not depend on the value. |
| **Batch Analytics** | `batch_analytics` | JSON |  |  |  |  |
| **Predictive Analytics** | `predictive_analytics` | JSON |  |  |  |  |
| **Behavioral Analytics** | `behavioral_analytics` | JSON |  |  |  |  |

### Threat Detection - Threat Detection

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Anomaly Detection** | `anomaly_detection` | JSON |  |  |  | Mandatory with algorithm, threshold and sensitivity; the optional failed_login_threshold key (default 5) sets the failed login count that raises an alert. |
| **Pattern Recognition** | `pattern_recognition` | JSON |  |  |  |  |
| **Correlation Engine** | `correlation_engine` | JSON |  |  |  |  |
| **Risk Scoring** | `risk_scoring` | JSON |  |  |  |  |

### Threat Detection - Alerting & Response

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alert Rules** | `alert_rules` | JSON |  |  |  | Mandatory; rules need condition and severity; not evaluated by the hourly job. |
| **Escalation Policies** | `escalation_policies` | JSON |  |  |  |  |
| **Notification Channels** | `notification_channels` | JSON |  |  |  | Optional JSON; email.enabled and email.recipients control the alert email. |
| **Suppression Rules** | `suppression_rules` | JSON |  |  |  |  |

### Reporting - Reporting & Dashboards

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Dashboards** | `security_dashboards` | JSON |  |  |  |  |
| **Executive Reports** | `executive_reports` | JSON |  |  |  |  |
| **Compliance Reports** | `compliance_reports` | JSON |  |  |  |  |
| **Custom Reports** | `custom_reports` | JSON |  |  |  |  |

### Reporting - Performance Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Processing Throughput (events/sec)** | `processing_throughput` | Float |  |  |  | Entered value; validated as not negative and shown by run_diagnostic_check. Precision 2. |
| **Detection Accuracy (%)** | `detection_accuracy` | Float |  |  |  | Entered value between 0 and 100. Precision 2. |
| **False Positive Rate (%)** | `false_positive_rate` | Float |  |  |  | Entered value between 0 and 100. Precision 2. |
| **Average Response Time (ms)** | `response_time` | Float |  |  |  | Precision 2. |
| **Uptime Percentage (%)** | `uptime_percentage` | Float |  |  |  | Entered value between 0 and 100. Precision 2. |

### Intelligence & Models - Threat Intelligence

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Threat Feeds** | `threat_feeds` | JSON |  |  |  | Mandatory; feeds need url and format; counted by update_threat_intelligence. |
| **IoC Database** | `ioc_database` | JSON |  |  |  | Updated only by threat intelligence updates. |
| **Vulnerability Scanning** | `vulnerability_scanning` | JSON |  |  |  |  |
| **Asset Discovery** | `asset_discovery` | JSON |  |  |  |  |

### Intelligence & Models - Analytics Models

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Machine Learning Models** | `machine_learning_models` | JSON |  |  |  | Mandatory; models need name and type; listed by run_diagnostic_check only. |
| **Statistical Models** | `statistical_models` | JSON |  |  |  |  |
| **Rule-based Engines** | `rule_based_engines` | JSON |  |  |  |  |
| **Model Performance** | `model_performance` | JSON |  |  |  |  |

### Audit Trail - Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Events** | `security_events` | JSON |  |  |  |  |
| **Analytics Logs** | `analytics_logs` | JSON |  |  |  | Rolling log of configuration changes and run results, capped at 1000 entries. |
| **Model Predictions** | `model_predictions` | JSON |  |  |  |  |
| **Alert History** | `alert_history` | JSON |  |  |  | Rolling list of alerts raised by the engine, capped at 1000 entries. |
| **Performance Logs** | `performance_logs` | JSON |  |  |  |  |
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only user link; reference information only. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` |  |
| **Approval Date** | `approval_date` | Datetime |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Security Analyst | v | v |  |  | v | v | v |
| SOC Analyst | v |  |  |  |  |  |  |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `created_by`, `approved_by`

## Behaviour

- Naming is By fieldname on `analytics_engine_id`. If the ID is blank the controller's `autoname` generates `SAE-` followed by 8 upper case hex characters, so the ID may be left empty.
- Six JSON fields are mandatory and checked on every save. `security_data_sources` must hold a `sources` list in which every entry has `type`, `source`, `frequency` and `retention`. `real_time_analytics` must contain an `enabled` key. `anomaly_detection` must contain `algorithm`, `threshold` and `sensitivity`. `alert_rules` may hold a `rules` list in which every rule has `condition` and `severity`. `threat_feeds` may hold a `feeds` list in which every feed has `url` and `format`. `machine_learning_models` may hold a `models` list in which every model has `name` and `type`.
- Messages: `Security Data Sources are required`, `Missing required field '<name>' in data sources`, `Invalid JSON format for Security Data Sources`; `Real-time Analytics configuration is required`, `Real-time Analytics must specify 'enabled' status`, `Invalid JSON format for Real-time Analytics`; `Anomaly Detection configuration is required`, `Missing required field '<name>' in Anomaly Detection`, `Invalid JSON format for Anomaly Detection`; `Alert Rules are required`, `Alert rules must have 'condition' and 'severity' fields`, `Invalid JSON format for Alert Rules`; `Threat Feeds are required`, `Threat feeds must have 'url' and 'format' fields`, `Invalid JSON format for Threat Feeds`; `Machine Learning Models are required`, `ML models must have 'name' and 'type' fields`, `Invalid JSON format for Machine Learning Models`.
- Performance figures are range checked: `Processing Throughput cannot be negative`; `Detection Accuracy must be between 0 and 100`; `False Positive Rate must be between 0 and 100`; `Uptime Percentage must be between 0 and 100`. A value of 0 is treated as not set.
- After every save (`on_update`) a configuration entry is appended to `analytics_logs` (timestamp, user, action `configuration_update`, engine ID and a summary of changed `status` and `engine_version`). The log keeps the last 1000 entries.
- When `status` changes to `Active` (including a new record saved as Active) a background job `process_real_time_analytics` is queued on the long queue with a 3600 second timeout, so the first run happens immediately instead of waiting for the next hour.
- Hourly job `run_active_engines` (scheduler event `hourly`) loads every engine with `status` = `Active` and runs `process_real_time_analytics` for each.
- One run collects `Login` entries from the Activity Log with status `Failed` in the last hour, counts them per user, and flags every user whose count reaches `failed_login_threshold` read from the `anomaly_detection` JSON (default 5 when absent or not a number).
- For each flagged user the engine raises an Anomaly Alert of type `Access Anomaly`, severity `High`, description `Repeated failed logins for <user> in the last hour`. No new alert is raised while an Open or Investigating alert with the same description already exists. For each new alert it sends an email when `notification_channels` has `email.enabled` true (recipients from `email.recipients`, subject `Security Alert: HIGH`, header `Security Analytics Alert`) and appends the alert (severity, message, timestamp) to `alert_history`, keeping the last 1000.
- Every run appends `events_processed`, `anomalies_detected` and `alerts_generated` with a timestamp to `analytics_logs`. Failures are written to the Error Log under `Security Analytics Engine`.
- Controller methods `start_engine` (sets `status` to Active) and `stop_engine` (sets an Active engine to Suspended) are whitelisted; `run_diagnostic_check` returns the configured data sources, models and feeds with fixed status text (`healthy`, `operational` with accuracy 95.5, `active`) and the stored performance figures; it reports the stored configuration and does not contact any source. The form has no custom buttons because there is no client script.
- `update_threat_intelligence(engine_id)` is a whitelisted module function; it counts the configured feeds, adds no indicators and records `new_indicators` 0 and the number of feeds in `threat_feeds` in `analytics_logs`.
- Role permissions: System Manager full access, Security Analyst read and write, SOC Analyst read.

## Related pages

- [Reference index](README.md)
