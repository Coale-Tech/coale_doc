---
title: Advanced Security Framework
order: 420
---

Holds the configuration and measured posture of one security programme: five JSON configuration layers (encryption, access control, threat detection, monitoring, compliance), a status, and a computed security score and threat level. Security managers and auditors use it as the record that describes how the organisation intends to protect its ERP data and as a place to run the threat checks and encryption helpers the controller provides. The score it shows is measured from live site settings and other Mkaguzi records, not typed in.

**Module:** Security. **Kind:** tracks changes.

![Advanced Security Framework list view with a sample record](../images/advanced-security-framework-01-list.png)

![Advanced Security Framework form, Details tab with sample data](../images/advanced-security-framework-02-form.png)

## Naming

Named by the value of the `security_framework_id` field.

Title field: `framework_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Framework ID** | `security_framework_id` | Data | v |  |  | Document name; entered by the user, with a controller fallback format of ASF-<8 hex>. Unique. List view. |
| **Framework Name** | `framework_name` | Data | v |  |  | List view. |
| **Framework Version** | `framework_version` | Data |  | `1.0.0` |  |  |
| **Description** | `description` | Text Editor |  |  |  |  |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Under Review`, `Deprecated`, `Suspended` | Setting Active triggers the activation logging and metric refresh after save; the status is not otherwise enforced by other code. |

### Configuration - Security Layers Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Encryption Layer** | `encryption_layer` | JSON |  |  |  | Validated for the keys algorithm and key_rotation_days and default-filled when blank; reference information that no enforcement code depends on. |
| **Access Control Layer** | `access_control_layer` | JSON |  |  |  | Validated for model and password_policy and default-filled when blank; reference information. The `access_policies` field is the one that updates System Settings. |
| **Threat Detection Layer** | `threat_detection_layer` | JSON |  |  |  | Validated for rules; its optional data_exfiltration_threshold key (default 1000) is the limit used by the data_breach threat check. |
| **Monitoring Layer** | `monitoring_layer` | JSON |  |  |  | Validated for log_level and retention_days and default-filled when blank; reference information only. |
| **Compliance Layer** | `compliance_layer` | JSON |  |  |  | Validated for standards and default-filled when blank; reference information only. |

### Configuration - Implementation Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Encryption Configuration** | `encryption_config` | JSON |  |  |  | When it contains enabled true, a new in-memory encryption key is generated on each save. |
| **Access Policies** | `access_policies` | JSON |  |  |  | When it contains enabled true, saving creates the four security roles and tightens System Settings password policy. |
| **Threat Detection Rules** | `threat_detection_rules` | JSON |  |  |  | enabled, anomaly_detection and intrusion_detection switches build in-memory detection rules during save. |
| **Monitoring Configuration** | `monitoring_config` | JSON |  |  |  | enabled and audit_trail switches build in-memory logging and audit settings during save. |
| **Compliance Requirements** | `compliance_requirements` | JSON |  |  |  | enabled plus a standards list (GDPR, SOX, PCI-DSS) builds an in-memory control checklist during save. |

### Metrics - Security Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Score** | `security_score` | Float |  |  |  | Calculated after every save from live site settings and Mkaguzi records, not typed in; see the scoring bullets. Precision 2. |
| **Threat Level** | `threat_level` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Derived from security_score: 80+ Low, 60-79 Medium, 40-59 High, below 40 Critical. |
| **Compliance Score** | `compliance_score` | Float |  |  |  | Value you enter; stored and returned by get_security_metrics. Precision 2. |
| **Last Security Audit** | `last_security_audit` | Datetime |  |  |  |  |
| **Next Audit Due** | `next_audit_due` | Date |  |  |  |  |
| **Security Events (24h)** | `security_events` | Int |  |  |  | Stored value only; no controller code updates it. |
| **Active Threats** | `active_threats` | Int |  |  |  | Stored value only; no controller code updates it. |
| **Security Incidents (30d)** | `security_incidents` | Int |  |  |  | Stored value only; no controller code updates it. |
| **Encryption Status** | `encryption_status` | Select |  |  | `Not Configured`, `Partial`, `Full`, `Verified` | Stored value only; no controller code updates it. |
| **Access Violations (7d)** | `access_violations` | Int |  |  |  | Stored value only; no controller code updates it. |

### Audit Trail - Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Security Logs** | `security_logs` | JSON |  |  |  | Rolling event log, newest last, capped at 1000 entries; written with a direct database update, so it does not create a new version. |
| **Audit Events** | `audit_events` | JSON |  |  |  |  |
| **Incident Reports** | `incident_reports` | JSON |  |  |  |  |
| **Performance Metrics** | `performance_metrics` | JSON |  |  |  | Only the last_updated timestamp is maintained by the controller; the other counters are stored as entered. |
| **Created By** | `created_by` | Link |  |  | -> `User` | Set to the saving user on first save when blank. Read-only. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` |  |
| **Approval Date** | `approval_date` | Datetime |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Security Manager | v | v |  |  | v | v | v |
| Auditor | v |  |  |  |  |  |  |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `created_by`, `approved_by`

## Behaviour

- Naming is By fieldname on `security_framework_id`, which is mandatory. The controller contains a fallback that generates `ASF-` followed by 8 hex characters when the ID is blank. > **Unverified:** because the name is resolved before `validate` runs, a blank ID is expected to be rejected as required, so enter the ID yourself.
- On every save, blank fields are filled: `framework_version` becomes `1.0.0`, `status` becomes `Draft`, `created_by` becomes the saving user, and each of the five layer fields gets a default JSON document. Defaults: encryption layer `{enabled: false, algorithm: AES-256-GCM, key_rotation_days: 90, encrypted_fields: [], last_rotation: null}`; access control layer `{enabled: false, model: RBAC, multi_factor_auth: false, session_timeout: 3600, password_policy: {min_length: 8, require_uppercase/lowercase/numbers/special_chars: true}}`; threat detection layer `{enabled: false, real_time_monitoring: false, anomaly_detection: false, intrusion_detection: false, rules: []}`; monitoring layer `{enabled: false, log_level: INFO, audit_trail: true, real_time_alerts: false, retention_days: 365}`; compliance layer `{enabled: false, standards: [GDPR, SOX, PCI-DSS], auto_reporting: false, audit_frequency: quarterly}`. `security_logs`, `audit_events` and `incident_reports` default to `[]` and `performance_metrics` to a block with uptime, response time, failed authentication and incident counters plus `last_updated`.
- Each layer field must contain valid JSON and the required keys: encryption layer needs `algorithm` and `key_rotation_days`; access control layer needs `model` and `password_policy`; threat detection layer needs `rules`; monitoring layer needs `log_level` and `retention_days`; compliance layer needs `standards`. A missing key stops the save with `Required key '<key>' missing in <layer field name>` (for example `Required key 'algorithm' missing in encryption_layer`). Invalid JSON stops the save with `<Layer Label> must be valid JSON` (for example `Encryption Layer must be valid JSON`).
- The five companion fields `encryption_config`, `access_policies`, `threat_detection_rules`, `monitoring_config` and `compliance_requirements` are processed on every save, but only when their JSON contains `"enabled": true`. Errors in these fields are logged and do not block the save.
- `encryption_config` enabled: a fresh symmetric (Fernet) key is generated on every save and held in memory on the document object only. It is not written to any field, so it is discarded when the request ends. Each call to `encrypt_sensitive_data` loads the framework again and generates its own key; a later `decrypt_sensitive_data` call uses its own key and returns `success: false` for that value, so keep the original value or your own key store for data you need to read back.
- `access_policies` enabled: creates the roles `Security Admin`, `Security Auditor`, `Compliance Officer` and `Data Steward` (desk access on) when they do not exist; if `multi_factor_auth` is true it prepares an in-memory MFA description (TOTP, SMS, Email; required for `Security Admin` and `System Manager`; 7 day grace) that is not stored; and it updates the site's System Settings with `minimum_password_score = 3`, `password_reset_limit = 3` and `enable_password_policy = 1`, then saves System Settings. The values inside `password_policy` are not read; this is a site-wide change applied each time the framework is saved with access policies enabled.
- `threat_detection_rules` enabled: if `anomaly_detection` is true the controller creates an in-memory anomaly engine with rules (login anomalies: threshold 3 in 3600 s, action alert; data access anomalies: threshold 100 in 86400 s, action block); if `intrusion_detection` is true it builds in-memory intrusion rules (SQL injection and cross-site-scripting regular expressions, `brute_force_threshold` 5, `block_duration` 3600). None of these in-memory rule sets are written to a field.
- `monitoring_config` enabled: builds in-memory logging settings (`level`, handlers file and database, `retention_days`) and, when `audit_trail` is true, an in-memory audit trail description (track changes, access and authentication; 7 year retention; auto archive). `compliance_requirements` enabled: maps each name in `standards` that is `GDPR`, `SOX` or `PCI-DSS` to a built-in control checklist, in memory only; other names are ignored.
- After every save (`on_update`): if `status` is `Active` the controller sets `status` to `Active` again and logs `framework_activated`; it then recalculates `security_score` and `threat_level`, stamps `performance_metrics.last_updated`, and logs `framework_updated`. These values are written directly to the database after the save.
- Security score (0-100) is measured from the live site: +20 when `encryption_key` exists in the site configuration; +15 when System Settings has two-factor authentication enabled; +10 when System Settings has a value in `Allow Consecutive Login Attempts`; +10 when at least one Security Analytics Engine has status `Active`; +10 when no Anomaly Alert with severity High or Critical is Open or Investigating; +15 when at least one Continuous Monitoring Rule is enabled; plus up to 20 for compliance, computed as `round(20 x (checks - non-compliant checks) / checks)` over all Compliance Check records (0 when there are none).
- Threat level is derived from `security_score`: 80 or more is `Low`, 60 to 79 is `Medium`, 40 to 59 is `High`, below 40 is `Critical`.
- Every event is appended to `security_logs` (event type, message, severity, user, IP address, session ID, timestamp). Only the last 1000 entries are kept. Events logged by the controller are `framework_updated`, `framework_activated`, `activation_failed`, `threat_detected`, and `threat_response`.
- Whitelisted module functions: `activate_security_framework`, `detect_security_threat`, `encrypt_sensitive_data`, `decrypt_sensitive_data`, `get_security_metrics` (see the API reference). `encrypt_sensitive_data` and `decrypt_sensitive_data` require write permission on the framework; the others apply no explicit permission check. All return `{success: false, error}` instead of raising on failure.
- Threat checks (`detect_security_threat`) support four threat types. `unauthorized_access` is true when `data.user` lacks read permission on `data.doctype` (and `data.name` when given). `data_breach` is true when `data.record_count` exceeds `data_exfiltration_threshold` from `threat_detection_layer` (default 1000). `intrusion` and `anomaly` use rules that are created in memory only while the document is being saved, so a call on a freshly loaded document reports no detection for these two types. A type that is not one of the four returns `threat_detected: false` and `response_action: monitor`.
- Responses are fixed per threat type: `anomaly` sends an alert, `intrusion` and `unauthorized_access` block, `data_breach` quarantines. Alert: raises an Anomaly Alert with severity High and emails the addresses in Mkaguzi Settings `default_notification_recipients` (comma or newline separated) with subject `Security Alert: <Threat Type>`. Block: clears the offending user's sessions (except Administrator and Guest) and raises a Critical Anomaly Alert. Quarantine: raises a Critical Anomaly Alert; nothing is deleted or locked. Alert types used: `Pattern Anomaly` (anomaly), `Access Anomaly` (intrusion, unauthorized access), `Volume Anomaly` (data breach). An identical alert that is already Open or Investigating is not raised again.
- There is no client script, so the form has no custom buttons. Role permissions: System Manager full access, Security Manager read and write, Auditor read.

## Related pages

- [Reference index](README.md)
