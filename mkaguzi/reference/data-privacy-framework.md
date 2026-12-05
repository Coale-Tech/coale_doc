---
title: Data Privacy Framework
order: 430
---

Records an organisation's privacy programme: the applicable laws, GDPR and CCPA status, data inventory, consent settings, data subject rights, breach response plan and privacy event logs. Data protection officers and privacy auditors use it as the programme register and as the target of the consent, breach and request helper methods. It calculates a privacy compliance score from the configuration it holds.

**Module:** Security. **Kind:** tracks changes.

![Data Privacy Framework list view with a sample record](../images/data-privacy-framework-01-list.png)

![Data Privacy Framework form, Details tab with sample data](../images/data-privacy-framework-02-form.png)

## Naming

Named by the value of the `privacy_framework_id` field.

Title field: `framework_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Privacy Framework ID** | `privacy_framework_id` | Data | v |  |  | Document name; entered by the user, with a controller fallback format of DPF-<8 hex>. Unique. List view. |
| **Framework Name** | `framework_name` | Data | v |  |  | List view. |
| **Framework Version** | `framework_version` | Data |  | `1.0.0` |  |  |
| **Description** | `description` | Text Editor |  |  |  |  |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Under Review`, `Suspended`, `Archived` | Setting Active triggers activation logging and a metric refresh after save. |

### Privacy Laws - Applicable Privacy Laws

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Applicable Laws** | `applicable_laws` | Table |  |  | -> `Privacy Law` (child table) | Child table of Privacy Law rows; informational, and the score calculation does not depend on it. |
| **GDPR Compliance Status** | `gdpr_compliance` | JSON |  |  |  | The enabled flag inside this JSON adds 40 points to compliance_score. |
| **CCPA Compliance Status** | `ccpa_compliance` | JSON |  |  |  | The enabled flag inside this JSON adds 20 points to compliance_score. |
| **Data Protection Officer** | `data_protection_officer` | Link |  |  | -> `User` |  |

### Data Processing - Data Processing Activities

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Data Inventory** | `data_inventory` | JSON |  |  |  | personal_data_categories must contain at least one entry to add 10 points to compliance_score; data_categories is added automatically on each save. |
| **Processing Activities** | `processing_activities` | JSON |  |  |  |  |
| **Legal Basis Matrix** | `legal_basis_matrix` | JSON |  |  |  |  |
| **Consent Management** | `consent_management` | JSON |  |  |  | consent_required true adds 10 points; defaults to true. |

### Subject Rights - Data Subject Rights

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Access Rights Implementation** | `access_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |
| **Rectification Rights** | `rectification_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |
| **Erasure Rights (Right to be Forgotten)** | `erasure_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |
| **Data Portability Rights** | `portability_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |
| **Objection Rights** | `objection_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |
| **Restriction Rights** | `restriction_rights` | JSON |  |  |  | Replaced with a fixed configuration on every save. |

### Breach Management - Data Breach Management

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Breach Response Plan** | `breach_response_plan` | JSON |  |  |  | Replaced with a fixed plan on every save; a non-empty plan adds 10 points. |
| **Breach Notification Log** | `breach_notification_log` | JSON |  |  |  | Appended to by report_data_breach and reset to an empty list on every form save. |
| **Breach Impact Assessment** | `breach_impact_assessment` | JSON |  |  |  | Reset to an empty object on every form save. |
| **Automated Decision Making** | `automated_decision_making` | JSON |  |  |  |  |
| **Privacy Impact Assessments** | `privacy_impact_assessments` | JSON |  |  |  | Replaced with a fixed assessment configuration on every save. |
| **Data Sharing Agreements** | `data_sharing_agreements` | JSON |  |  |  |  |
| **International Data Transfers** | `international_data_transfers` | JSON |  |  |  |  |
| **Cookie Consent Management** | `cookie_consent_management` | JSON |  |  |  |  |
| **Privacy Policy Version** | `privacy_policy_version` | Data |  |  |  |  |
| **Last Privacy Audit Date** | `last_audit_date` | Date |  |  |  |  |
| **Next Audit Due** | `next_audit_due` | Date |  |  |  |  |
| **Compliance Score** | `compliance_score` | Float |  |  |  | Calculated after each save from the fields listed in the scoring bullet. Precision 2. |
| **Open Privacy Violations** | `open_violations` | Int |  |  |  | Count of violation_reports entries with status open, refreshed after each save. |
| **Resolved Privacy Violations** | `resolved_violations` | Int |  |  |  | Count of violation_reports entries with status resolved, refreshed after each save. |
| **Privacy Training Records** | `privacy_training_records` | JSON |  |  |  |  |
| **Data Retention Schedules** | `data_retention_schedules` | JSON |  |  |  |  |
| **Anonymization Procedures** | `anonymization_procedures` | JSON |  |  |  |  |

### Audit Trail - Privacy Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Privacy Event Logs** | `privacy_logs` | JSON |  |  |  | Rolling event log capped at 1000 entries. |
| **Consent Logs** | `consent_logs` | JSON |  |  |  | Rolling consent record capped at 10000 entries; written by manage_data_consent. |
| **Data Access Logs** | `access_logs` | JSON |  |  |  |  |
| **Privacy Violation Reports** | `violation_reports` | JSON |  |  |  | Entries with status open or resolved (lower case) feed open_violations and resolved_violations. |
| **Performance Metrics** | `performance_metrics` | JSON |  |  |  | Only the last_updated timestamp is maintained by the controller. |
| **Created By** | `created_by` | Link |  |  | -> `User` | Set to the saving user on first save when blank. Read-only. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` |  |
| **Approval Date** | `approval_date` | Datetime |  |  |  |  |

## Child tables

### Privacy Law

Child table in field `applicable_laws` (**Applicable Laws**).

A row of the Applicable Laws table on a Data Privacy Framework. Each row names a privacy law or regulation, its jurisdiction, the article reference, the effective date and the framework's compliance status against it.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Law / Regulation** | `law_name` | Data | v |  |  | List view. |
| **Jurisdiction** | `jurisdiction` | Data |  |  |  | List view. |
| **Reference / Article** | `regulation_reference` | Data |  |  |  |  |
| **Effective Date** | `effective_date` | Date |  |  |  |  |
| **Compliance Status** | `compliance_status` | Select |  | `Applicable` | `Applicable`, `Compliant`, `Non-Compliant`, `Under Review`, `Not Applicable` | Informational; options are blank, Applicable (default), Compliant, Non-Compliant, Under Review and Not Applicable; the privacy compliance score does not read it. List view. |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Data Protection Officer | v | v |  |  | v | v | v |
| Privacy Auditor | v |  |  |  |  |  |  |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `data_protection_officer`, `created_by`, `approved_by`

## Behaviour

- Naming is By fieldname on `privacy_framework_id`, which is mandatory. The controller contains a fallback that generates `DPF-` followed by 8 hex characters when blank. > **Unverified:** because the name is resolved before `validate` runs, a blank ID is expected to be rejected as required, so enter the ID yourself.
- On every save, blank fields are filled: `framework_version` `1.0.0`, `status` `Draft`, `privacy_policy_version` `1.0`, `created_by` the saving user. Default JSON: `gdpr_compliance` `{enabled: false, data_protection_officer_assigned: false, records_of_processing_activities: false, data_processing_register: false, privacy_impact_assessment: false, compliance_score: 0}`; `ccpa_compliance` `{enabled: false, privacy_notice_posted: false, do_not_sell_mechanism: false, data_request_response_time: 45, compliance_score: 0}`; `data_inventory` with empty lists for personal data categories, data subjects, purposes, recipients, international transfers and retention schedules; `consent_management` `{consent_required: true, consent_types: [marketing, analytics, third_party], consent_withdrawal_period: 30, consent_logs_retention: 365, granular_consent: true}`; the four log fields default to `[]`; `performance_metrics` gets consent response time, rights fulfilled, violations detected and `last_updated`.
- Each of the 28 JSON fields (from `gdpr_compliance` to `performance_metrics`, including all rights, breach, assessment, retention and log fields) must be valid JSON when filled. An invalid value stops the save with `<Field Name> must be valid JSON`, where the name is the fieldname with underscores replaced by spaces and each word capitalised (for example `Gdpr Compliance must be valid JSON`).
- Several fields are overwritten on every save, so edits made to them by hand are not kept: `access_rights`, `rectification_rights`, `erasure_rights`, `portability_rights`, `objection_rights` and `restriction_rights` are replaced with fixed configurations (each `enabled: true` with a 30 day response time and per-right options); `breach_response_plan` is replaced with a fixed plan (detection threshold 100 records and 24 hours, supervisory authority notification within 72 hours, data subjects within 30 days, containment and recovery steps); `privacy_impact_assessments` is replaced with a fixed assessment configuration (thresholds 1000 data subjects, annual review); `breach_notification_log` is reset to an empty list and `breach_impact_assessment` to `{}`. A save of the form therefore clears the breach log written by `report_data_breach`.
- `data_inventory` also receives a `data_categories` key on every save listing built-in categories (personal identifiers, financial, health, online identifiers, geolocation, biometric, educational, employment data) with example attributes.
- After every save (`on_update`): if `status` is `Active` the controller sets it to `Active` and logs `framework_activated`; it then recalculates `compliance_score`, counts `open_violations` and `resolved_violations` from `violation_reports`, stamps `performance_metrics.last_updated`, and logs `framework_updated`.
- Compliance score (0-100): `gdpr_compliance.enabled` true +40; `ccpa_compliance.enabled` true +20; `data_inventory.personal_data_categories` not empty +10; `consent_management.consent_required` true +10; `access_rights.enabled` true +10; `breach_response_plan` not empty +10. Because the controller rewrites the rights and breach plan on each save, the last two always apply, and the default `consent_required` is true, so a new framework with nothing else enabled scores 30.
- Violation counters: `open_violations` counts entries of `violation_reports` whose `status` is `open`; `resolved_violations` counts those whose `status` is `resolved` (lower case values).
- Privacy events are appended to `privacy_logs` (event type, message, severity, user, data subject, IP address, session ID, timestamp), keeping the last 1000. Events: `framework_updated`, `framework_activated`, `activation_failed`, `data_subject_request`, `data_subject_request_failed`, `consent_updated`, `privacy_violation`, `data_breach`.
- `manage_data_consent` appends a record (data subject ID, consent type, action, scope, timestamp, user, IP address) to `consent_logs`, keeping the last 10000, and logs `consent_updated`. The `action` value is stored as given (for example grant or withdraw); it is not validated.
- `report_data_breach` appends an entry to `breach_notification_log` with a generated `breach_id` (UUID), timestamp, the submitted data, an empty impact assessment, `notification_required` true, `authority_notified` false, `subjects_notified` false, an empty containment action list and status `reported`, and logs a CRITICAL `data_breach` event. The method sends no message: notify the supervisory authority and the data subjects yourself and record the outcome in the entry.
- `handle_data_subject_request` accepts `access`, `rectification`, `erasure`, `portability`, `objection` and `restriction`. Carry out the steps that gather, change, erase, stop or restrict personal data in your own privacy process; the method returns `success: false` with the message `Personal data collection is not implemented` (access, portability), `Personal data rectification is not implemented`, `Personal data erasure is not implemented`, `Stopping processing is not implemented` or `Restricting processing is not implemented`. A rectification call with no request data returns `Rectification data is required`; an unknown type returns `Unknown request type: <type>`. A `data_subject_request` event is logged for a call that reaches a handler; a `data_subject_request_failed` event is logged when the type is unknown.
- `detect_privacy_violation` supports `unauthorized_access`, `consent_violation`, `retention_violation` and `data_breach`; a call with one of those types returns `violation_detected: false` with severity `unknown`, so run your own checks for these types. An unrecognised type returns `false` with severity `low`. No `privacy_violation` event is logged in either case.
- Whitelisted module functions (`handle_data_subject_request`, `manage_data_consent`, `report_data_breach`, `get_privacy_metrics`, `detect_privacy_violation`) apply no explicit permission check; they return `{success: false, error}` instead of raising on failure.
- There is no client script, so the form has no custom buttons. Role permissions: System Manager full access, Data Protection Officer read and write, Privacy Auditor read.

## Related pages

- [Reference index](README.md)
