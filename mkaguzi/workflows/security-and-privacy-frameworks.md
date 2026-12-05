---
title: Security and privacy frameworks
order: 30
---

Three configuration records describe your security and data protection posture inside Mkaguzi: the [Advanced Security Framework](../reference/advanced-security-framework.md), the [Data Privacy Framework](../reference/data-privacy-framework.md) and the [Security Analytics Engine](../reference/security-analytics-engine.md). They are JSON-driven records. This page explains what you enter, which JSON keys are required and what error you get when one is missing, what the system calculates for you, and what each helper action does.

## Goal

- Record a security framework and see a score measured from live site settings.
- Record a privacy programme and its applicable laws, and see a privacy score.
- Configure a Security Analytics Engine so that repeated failed logins raise an [Anomaly Alert](../reference/anomaly-alert.md).

## Prerequisites

| DocType | Roles and rights |
|---|---|
| Advanced Security Framework | **System Manager** full; **Security Manager** read and write; **Auditor** read |
| Data Privacy Framework | **System Manager** full; **Data Protection Officer** read and write; **Privacy Auditor** read |
| Security Analytics Engine | **System Manager** full; **Security Analyst** read and write; **SOC Analyst** read |

The roles Security Manager, Data Protection Officer, Privacy Auditor, Security Analyst and SOC Analyst are not among the nine roles that installation creates (see [Roles and permissions](../getting-started/roles-and-permissions.md)); create the ones you need under **Role** and assign them to users.

Where to find them in the **Internal Audit** workspace: **Settings** > **Advanced Security Framework**, **Risk Management** > **Security Analytics Engine**, and **Compliance** > **Data Privacy Framework** (the **Risk and Compliance** workspace also links to Data Privacy Framework).

All three forms have no custom buttons. The actions described below are server methods that you call through the API or from a custom script.

## 1. Advanced Security Framework

### Create a framework

1. Open **Advanced Security Framework** and press **New**.
2. Enter **Security Framework ID** (required; it becomes the record name) and **Framework Name** (required). **Framework Version** defaults to `1.0.0` and **Status** to `Draft`.
3. On the **Configuration** tab fill, or leave blank, the five layer fields. Blank layer fields are filled with the defaults below on save.
4. Save. The **Metrics** tab then shows **Security Score** and **Threat Level**.

**Status** options: `Draft`, `Active`, `Under Review`, `Deprecated`, `Suspended`.

### Layer fields: required JSON shapes

Each layer must be valid JSON and must contain the keys listed. A missing key stops the save with `Required key '<key>' missing in <fieldname>`, for example `Required key 'algorithm' missing in encryption_layer`. Text that is not JSON stops the save with `<Layer Label> must be valid JSON`, for example `Encryption Layer must be valid JSON`.

| Field label | Required keys | Default when blank |
|---|---|---|
| **Encryption Layer** | `algorithm`, `key_rotation_days` | `{"enabled": false, "algorithm": "AES-256-GCM", "key_rotation_days": 90, "encrypted_fields": [], "last_rotation": null}` |
| **Access Control Layer** | `model`, `password_policy` | `{"enabled": false, "model": "RBAC", "multi_factor_auth": false, "session_timeout": 3600, "password_policy": {"min_length": 8, "require_uppercase": true, "require_lowercase": true, "require_numbers": true, "require_special_chars": true}}` |
| **Threat Detection Layer** | `rules` | `{"enabled": false, "real_time_monitoring": false, "anomaly_detection": false, "intrusion_detection": false, "rules": []}` |
| **Monitoring Layer** | `log_level`, `retention_days` | `{"enabled": false, "log_level": "INFO", "audit_trail": true, "real_time_alerts": false, "retention_days": 365}` |
| **Compliance Layer** | `standards` | `{"enabled": false, "standards": ["GDPR", "SOX", "PCI-DSS"], "auto_reporting": false, "audit_frequency": "quarterly"}` |

Other values in these layer fields are stored, not enforced. The one exception is `data_exfiltration_threshold` in the **Threat Detection Layer** (default 1000), which is the limit used by the data breach check (see below).

Also on first save, **Framework Version**, **Status** and **Created By** are filled when empty, and **Security Logs**, **Audit Events** and **Incident Reports** start as `[]`.

### Implementation fields

The five fields **Encryption Configuration**, **Access Policies**, **Threat Detection Rules**, **Monitoring Configuration** and **Compliance Requirements** act only when the JSON contains `"enabled": true`. Errors in these fields are logged and do not block the save.

| Field | Shape | What happens on every save when `enabled` is true |
|---|---|---|
| **Encryption Configuration** | `{"enabled": true}` | A fresh symmetric key is created in memory for that request only. It is not stored. |
| **Access Policies** | `{"enabled": true, "multi_factor_auth": true}` | Creates the roles `Security Admin`, `Security Auditor`, `Compliance Officer` and `Data Steward` (desk access on) when they do not exist, and changes **System Settings** for the whole site: `minimum_password_score` 3, `password_reset_limit` 3 and password policy enabled. The values inside `password_policy` are not read. |
| **Threat Detection Rules** | `{"enabled": true, "anomaly_detection": true, "intrusion_detection": true}` | Prepares detection rules in memory for that request only. |
| **Monitoring Configuration** | `{"enabled": true, "level": "INFO", "retention_days": 365, "audit_trail": true}` | Prepares logging and audit trail settings in memory only. |
| **Compliance Requirements** | `{"enabled": true, "standards": ["GDPR", "SOX", "PCI-DSS"]}` | Maps each of `GDPR`, `SOX` and `PCI-DSS` to a built-in control checklist, in memory only. Other names are ignored. |

> **Warning:** saving a framework with **Access Policies** enabled changes password settings for every user of the site. Do it deliberately and only on the record that is meant to enforce your policy.

### Score, threat level and logs

After every save, **Security Score** (0 to 100) is measured from the live site and written to the record:

| Check | Points |
|---|---|
| An encryption key exists in the site configuration | 20 |
| Two-factor authentication is enabled in System Settings | 15 |
| System Settings has a value in **Allow Consecutive Login Attempts** | 10 |
| At least one Security Analytics Engine has **Status** `Active` | 10 |
| No Anomaly Alert with severity High or Critical is Open or Investigating | 10 |
| At least one enabled [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) | 15 |
| Compliance share: `round(20 x (checks - non-compliant checks) / checks)` over all [Compliance Check](../reference/compliance-check.md) records (0 when there are none) | up to 20 |

**Threat Level** follows the score: 80 or more `Low`, 60 to 79 `Medium`, 40 to 59 `High`, below 40 `Critical`.

When **Status** is `Active` the save also logs `framework_activated`; every save logs `framework_updated`. Events (`framework_updated`, `framework_activated`, `activation_failed`, `threat_detected`, `threat_response`) are appended to **Security Logs** with the event type, message, severity, user, IP address, session ID and time; the last 1,000 are kept. **Compliance Score** is stored and returned by `get_security_metrics`, but is not calculated by this record.

### Helper actions

| Method (`mkaguzi.security.doctype.advanced_security_framework.advanced_security_framework.`) | What it does |
|---|---|
| `activate_security_framework(framework_id)` | Sets **Status** to `Active` and saves. |
| `get_security_metrics` | Returns the security score, threat level, compliance score and stored performance metrics. |
| `detect_security_threat` | Evaluates one threat type and applies the response in the table below. |
| `encrypt_sensitive_data`, `decrypt_sensitive_data` | Need write permission on the framework. |

All of them return `{success: false, error}` instead of raising an error.

| Threat type | True when | Response | Alert type and severity |
|---|---|---|---|
| `anomaly` | The anomaly rules (built while the document is being saved) detect it | Alert plus email | Pattern Anomaly, High |
| `intrusion` | The intrusion rules (built while saving) detect it | Block | Access Anomaly, Critical |
| `unauthorized_access` | `data.user` lacks read permission on `data.doctype` (and `data.name` when given) | Block | Access Anomaly, Critical |
| `data_breach` | `data.record_count` is above `data_exfiltration_threshold` (default 1000) | Quarantine | Volume Anomaly, Critical |

- **Block** signs the offending user out of all sessions, except Administrator and Guest.
- **Quarantine** raises a flagged alert only; nothing is locked or deleted.
- The alert description is `Advanced Security Framework: <threat type with spaces> <user or record name>`. An alert with the same description that is still Open or Investigating is not raised again.
- The email subject is `Security Alert: <Threat Type>`. It goes to the addresses in **Default Notification Recipients** in [Mkaguzi Settings](../getting-started/mkaguzi-settings.md) (comma or new-line separated).
- A threat type outside these four returns `threat_detected: false` and `response_action: monitor`.

**Notes.** `encrypt_sensitive_data` generates a new key on each call and keeps none; a later `decrypt_sensitive_data` call returns `success: false`, so use the pair for a single call only. The `intrusion` and `anomaly` rule sets exist while the document is saved, so call `detect_security_threat` in the same save to use them; on a freshly loaded framework it reports no detection for those two types. The fields **Security Events (24h)**, **Active Threats**, **Security Incidents (30d)**, **Encryption Status** and **Access Violations (7d)** are reference values that you update yourself. The system maintains the last-updated time inside **Performance Metrics**.

## 2. Data Privacy Framework

### Create a framework

1. Open **Data Privacy Framework** and press **New**.
2. Enter **Privacy Framework ID** (required, the record name) and **Framework Name** (required). **Framework Version** defaults to `1.0.0`, **Privacy Policy Version** to `1.0`, **Status** to `Draft`. Status options: `Draft`, `Active`, `Under Review`, `Suspended`, `Archived`.
3. On the **Privacy Laws** tab add rows to **Applicable Laws** (child table `Privacy Law`, documented on the [Data Privacy Framework](../reference/data-privacy-framework.md) page; rows: **Law Name**, **Jurisdiction**, **Regulation Reference**, **Effective Date**, **Compliance Status** `Applicable` (default), `Compliant`, `Non-Compliant`, `Under Review` or `Not Applicable`, **Notes**). These rows are reference information and do not feed the score. Also set **GDPR Compliance Status**, **CCPA Compliance Status** and **Data Protection Officer**.
4. Complete the **Data Processing** tab (**Data Inventory**, **Processing Activities**, **Legal Basis Matrix**, **Consent Management**).
5. Save.

### JSON fields

The framework has 28 JSON fields. Each must be valid JSON when filled; invalid text stops the save with `<Field Name> must be valid JSON`, where the name is the fieldname with underscores replaced by spaces and each word capitalised, for example `Gdpr Compliance must be valid JSON`. Blank fields are filled with defaults; the useful ones are:

| Field label | Default when blank |
|---|---|
| **GDPR Compliance Status** | `{"enabled": false, "data_protection_officer_assigned": false, "records_of_processing_activities": false, "data_processing_register": false, "privacy_impact_assessment": false, "compliance_score": 0}` |
| **CCPA Compliance Status** | `{"enabled": false, "privacy_notice_posted": false, "do_not_sell_mechanism": false, "data_request_response_time": 45, "compliance_score": 0}` |
| **Data Inventory** | Empty lists for personal data categories, data subjects, purposes, recipients, international transfers and retention schedules |
| **Consent Management** | `{"consent_required": true, "consent_types": ["marketing", "analytics", "third_party"], "consent_withdrawal_period": 30, "consent_logs_retention": 365, "granular_consent": true}` |

The log fields (**Privacy Event Logs**, **Consent Logs**, **Data Access Logs**, **Privacy Violation Reports**) default to `[]`.

**Overwritten on every save.** The six rights fields (**Access Rights Implementation**, **Rectification Rights**, **Erasure Rights (Right to be Forgotten)**, **Data Portability Rights**, **Objection Rights**, **Restriction Rights**) are replaced with fixed configurations (each enabled, 30 day response time). **Breach Response Plan** is replaced with a fixed plan (detection threshold 100 records and 24 hours, supervisory authority notified within 72 hours, data subjects within 30 days). **Privacy Impact Assessments** is replaced with a fixed configuration (threshold 1,000 data subjects, annual review). **Breach Notification Log** is reset to an empty list and **Breach Impact Assessment** to `{}`. Edits you make to these fields by hand are not kept, and **a save of the form clears the breach log** written by `report_data_breach`. **Data Inventory** also receives a `data_categories` key on every save.

### Privacy score

After each save **Compliance Score** is recalculated, and **Open Privacy Violations** and **Resolved Privacy Violations** are counted from **Privacy Violation Reports** (entries whose `status` is `open` or `resolved`, in lower case).

| Check | Points |
|---|---|
| `enabled` is true in **GDPR Compliance Status** | 40 |
| `enabled` is true in **CCPA Compliance Status** | 20 |
| **Data Inventory** has at least one entry in `personal_data_categories` | 10 |
| `consent_required` is true in **Consent Management** (default true) | 10 |
| `enabled` is true in **Access Rights Implementation** (always, because it is rewritten) | 10 |
| **Breach Response Plan** is not empty (always) | 10 |

A new framework with nothing else enabled therefore scores 30. With **Status** `Active` the save logs `framework_activated`; every save logs `framework_updated`. Events are written to **Privacy Event Logs** (last 1,000 kept): `framework_updated`, `framework_activated`, `activation_failed`, `data_subject_request`, `data_subject_request_failed`, `consent_updated`, `privacy_violation`, `data_breach`.

### Helper actions

Methods in `mkaguzi.security.doctype.data_privacy_framework.data_privacy_framework.`; they return `{success: false, error}` instead of raising errors.

| Method | Result |
|---|---|
| `manage_data_consent` | Appends a consent record (data subject ID, consent type, the `action` text you pass such as `grant` or `withdraw`, scope, time, user, IP address) to **Consent Logs** (last 10,000 kept) and returns `Consent <action> recorded`. The action text is stored as given and is not validated. |
| `report_data_breach` | Appends an entry to **Breach Notification Log** with a generated `breach_id`, the submitted data, `notification_required` true, authority and subjects notified false, and status `reported`. Logs a CRITICAL `data_breach` event. |
| `get_privacy_metrics` | Returns the privacy score and counters. |
| `handle_data_subject_request` | Accepts `access`, `rectification`, `erasure`, `portability`, `objection` and `restriction`. See the notes below. |
| `detect_privacy_violation` | Accepts `unauthorized_access`, `consent_violation`, `retention_violation` and `data_breach`. See the notes below. |

**Notes.** Carry out the actions that gather, change, erase, stop or restrict personal data in your own procedure. `handle_data_subject_request` returns `success: false` with `Personal data collection is not implemented` (access, portability), `Personal data rectification is not implemented`, `Personal data erasure is not implemented`, `Stopping processing is not implemented` or `Restricting processing is not implemented`. A rectification request with no request data returns `Rectification data is required`; an unknown type returns `Unknown request type: <type>`. `detect_privacy_violation` returns `violation_detected: false` (severity `unknown` for the four known types, `low` for an unknown type). `report_data_breach` sends no notification; send the authority and data subject notifications yourself. The record is a register of your programme and a consent and breach log.

## 3. Security Analytics Engine

A Security Analytics Engine holds data source, detection and alerting settings. Every engine whose **Status** is `Active` is run by an hourly job. The detection implemented today is one check: repeated failed logins.

### Create an engine

1. Open **Security Analytics Engine** and press **New**.
2. Enter **Analytics Engine ID** (required on the form; it becomes the record name) and **Engine Name** (required). **Engine Version** defaults to `1.0.0`; **Status** defaults to `Draft` (options `Draft`, `Active`, `Maintenance`, `Suspended`, `Retired`). A record created through the API with a blank ID receives `SAE-` plus 8 upper-case hex characters.
3. Fill the six JSON fields in the table below. They are checked on every save.
4. Optionally fill **Notification Channels** to receive an email for each alert.
5. Set **Status** to `Active` and save.

### Required JSON shapes

| Field label | Required shape | Example |
|---|---|---|
| **Security Data Sources** | `sources` list; each entry needs `type`, `source`, `frequency`, `retention` | `{"sources": [{"type": "login", "source": "Activity Log", "frequency": "hourly", "retention": "90d"}]}` |
| **Real-time Analytics** | Must contain the key `enabled` | `{"enabled": true}` |
| **Anomaly Detection** | Must contain `algorithm`, `threshold`, `sensitivity`. Optional `failed_login_threshold` (default 5) sets the failed login count that raises an alert | `{"algorithm": "threshold", "threshold": 5, "sensitivity": "medium", "failed_login_threshold": 5}` |
| **Alert Rules** | Optional `rules` list; each rule needs `condition` and `severity` | `{"rules": [{"condition": "failed_logins>5", "severity": "High"}]}` |
| **Threat Feeds** | Optional `feeds` list; each feed needs `url` and `format` | `{"feeds": []}` |
| **Machine Learning Models** | Optional `models` list; each model needs `name` and `type` | `{"models": []}` |
| **Notification Channels** (optional) | `email.enabled` and `email.recipients` (a list of addresses) | `{"email": {"enabled": true, "recipients": ["user@example.com"]}}` |

> **Unverified:** the examples above were composed from the validation rules and have not been saved on a live site.

The messages, by field:

| Field | Messages |
|---|---|
| Security Data Sources | `Security Data Sources are required`; `Missing required field '<name>' in data sources`; `Invalid JSON format for Security Data Sources` |
| Real-time Analytics | `Real-time Analytics configuration is required`; `Real-time Analytics must specify 'enabled' status`; `Invalid JSON format for Real-time Analytics` |
| Anomaly Detection | `Anomaly Detection configuration is required`; `Missing required field '<name>' in Anomaly Detection` (for example `Missing required field 'threshold' in Anomaly Detection`); `Invalid JSON format for Anomaly Detection` |
| Alert Rules | `Alert Rules are required`; `Alert rules must have 'condition' and 'severity' fields`; `Invalid JSON format for Alert Rules` |
| Threat Feeds | `Threat Feeds are required`; `Threat feeds must have 'url' and 'format' fields`; `Invalid JSON format for Threat Feeds` |
| Machine Learning Models | `Machine Learning Models are required`; `ML models must have 'name' and 'type' fields`; `Invalid JSON format for Machine Learning Models` |

Performance figures are range checked (a value of 0 counts as not set): `Processing Throughput cannot be negative`; `Detection Accuracy must be between 0 and 100`; `False Positive Rate must be between 0 and 100`; `Uptime Percentage must be between 0 and 100`.

### What the engine does

1. Setting **Status** to `Active` (including saving a new record as Active) queues `process_real_time_analytics` on the long queue (3,600 second timeout), so the first run happens at once.
2. After that, the hourly job `run_active_engines` runs the same process for every Active engine. Draft, Maintenance, Suspended and Retired engines are skipped.
3. One run reads `Login` entries from the Activity Log with status `Failed` in the last hour and counts them per user. Each user whose count reaches `failed_login_threshold` (default 5) is flagged.
4. For each flagged user the engine raises an [Anomaly Alert](../reference/anomaly-alert.md) of type `Access Anomaly`, severity `High`, description `Repeated failed logins for <user> in the last hour`. No new alert is raised while an Open or Investigating alert with the same description exists.
5. For each new alert, when **Notification Channels** has `email.enabled` true, an email goes to `email.recipients` (subject `Security Alert: HIGH`, header `Security Analytics Alert`), and the alert is appended to **Alert History** (last 1,000 kept).
6. Every run appends `events_processed`, `anomalies_detected` and `alerts_generated` with a time to **Analytics Logs**; so does every configuration update (`configuration_update`). Failures go to the Error Log under `Security Analytics Engine`.

Anomaly Alerts that reach severity High or Critical also trigger the notification described in [Notifications and emails](../administration/notifications-and-emails.md).

Methods on the record: `start_engine` sets **Status** to `Active` (message `Security Analytics Engine started successfully`); `stop_engine` sets an Active engine to `Suspended` (`Security Analytics Engine stopped successfully`). `run_diagnostic_check` returns the configured sources, models and feeds with fixed status words and the stored performance figures; it does not contact any source.

**Notes.** The failed-login check is the detection the hourly job runs. **Security Data Sources**, **Real-time Analytics** (the value of `enabled`), **Alert Rules**, **Threat Feeds** and **Machine Learning Models** are validated and stored as reference configuration; they do not change what the hourly job collects or flags. `update_threat_intelligence` records the number of configured feeds and adds no indicators, because no feed is fetched, so **IoC Database** holds only the entries you add. **Threat Intelligence Feeds** (a different field from **Threat Feeds**) is reference information. Set **Created By** yourself.

## Background behaviour

- Frameworks recalculate score and level in the database after every save, so the stored value reflects the site at that moment, not live.
- The Advanced Security Framework score reads the Security Analytics Engine, Anomaly Alert, Continuous Monitoring Rule and Compliance Check records, so a change in those only shows after the next framework save.
- Mkaguzi does not run the framework helper methods on a schedule.

## How to verify

1. Create an Advanced Security Framework with only the ID and name, save, and open the **Metrics** tab. **Security Score** and **Threat Level** are filled.
2. Open a Data Privacy Framework you just created and read **Compliance Score**. It is 30 when nothing else is enabled.
3. Save a Security Analytics Engine as `Active`. In **Analytics Logs** a line with `events_processed` appears after the queued run.
4. Fail a login for a test user five or more times within an hour, wait for the next run, and open **Anomaly Alert**: `Repeated failed logins for <user> in the last hour`.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `Required key 'algorithm' missing in encryption_layer` (and similar) | A layer is missing a required key. | Add the key, or clear the field to get the default. |
| `Encryption Layer must be valid JSON` | Text does not parse. | Correct the JSON. |
| `Gdpr Compliance must be valid JSON` (and similar) | A privacy JSON field does not parse. | Correct the JSON. |
| `Missing required field 'threshold' in Anomaly Detection` | The engine's **Anomaly Detection** has no `threshold`. | Add it. |
| `Security Data Sources are required` | The field is empty. | Enter the `sources` list. |
| `Real-time Analytics must specify 'enabled' status` | The JSON is `{}`. | Add `"enabled": true` or `false`. |
| `Detection Accuracy must be between 0 and 100` | A percentage field is out of range. | Correct it. |
| `Personal data erasure is not implemented` | A data subject request of that type was submitted. | See the notes in section 2. |
| No alert after repeated failed logins | The engine is not `Active`, the count is below `failed_login_threshold`, or the hourly job has not run. | Check **Status**, the threshold and [Scheduled jobs](../administration/scheduled-jobs.md). |

More messages in [Troubleshooting](../administration/troubleshooting.md).

## Related pages

- [Compliance management](compliance-management.md)
- [Continuous monitoring](continuous-monitoring.md)
- [Mkaguzi Settings](../getting-started/mkaguzi-settings.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- Reference: [Advanced Security Framework](../reference/advanced-security-framework.md), [Data Privacy Framework](../reference/data-privacy-framework.md), [Security Analytics Engine](../reference/security-analytics-engine.md)
