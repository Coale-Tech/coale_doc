---
title: Whistleblower Report
order: 400
---

A Whistleblower Report records a confidential concern about fraud, misconduct or a policy breach: the category and severity, how it was received, the reporter's details if given, the concern itself, triage, the investigation log, the outcome and the confidentiality and notification checklist. Anyone can submit one anonymously through the public Report a Concern web form; the Chief Audit Executive, Audit Manager and Compliance Officer triage and investigate, and a substantiated report can be turned into an [Audit Finding](audit-finding.md).

**Module:** Audit. **Kind:** tracks changes.

![Whistleblower Report list view with a sample record](../images/whistleblower-report-01-list.png)

![Whistleblower Report form, Details tab with sample data](../images/whistleblower-report-02-form.png)

## Naming

Naming series (`naming_series` field), default `WB-.YYYY.-.######`.

Search fields: `report_title,concern_category,triage_status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `WB-.YYYY.-.######` | `WB-.YYYY.-.######` | Generic naming for confidentiality Series `WB-.YYYY.-.######`; a neutral number is used for confidentiality. |
| **Report Title** | `report_title` | Data | v |  |  | Short subject line of the concern List view. |
| **Concern Category** | `concern_category` | Select | v |  | `Fraud`, `Financial Misconduct`, `Theft / Asset Misappropriation`, `Bribery / Corruption`, `Conflict of Interest`, `Discrimination / Harassment`, `Safety / Health`, `Environmental`, `Regulatory Violation`, `Data Privacy Breach`, `IT Security`, `Accounting Irregularity`, `Policy Violation`, `Other Ethics Concern` | Fraud, Financial Misconduct, Theft / Asset Misappropriation, Bribery / Corruption, Conflict of Interest, Discrimination / Harassment, Safety / Health, Environmental, Regulatory Violation, Data Privacy Breach, IT Security, Accounting Irregularity, Policy Violation or Other Ethics Concern; the first three decide the finding category in create_finding_from_report. List view. List filter. |
| **Severity Classification** | `severity_classification` | Select | v | `Medium` | `Critical`, `High`, `Medium`, `Low`, `Informational` | Critical, High, Medium, Low or Informational; defaults to Medium for web submissions and is mapped to the finding severity (Informational becomes Low). List view. List filter. |
| **Received Date** | `received_date` | Date | v | `Today` |  | List view. |
| **Received Via** | `received_via` | Select | v | `Web Form` | `Web Form`, `Email`, `Hotline`, `In Person`, `Letter`, `Third Party` | Web Form, Email, Hotline, In Person, Letter or Third Party; defaults to Web Form. List filter. |

### Intake - Reporter (Confidential)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Anonymous Report** | `is_anonymous` | Check |  | `1` |  | If checked, reporter identity not recorded Checked by default; when checked the reporter's name and email are removed on save. |
| **Reporter Name** | `reporter_name` | Data |  |  |  | Optional — kept confidential Cleared automatically on anonymous reports; hidden on the form while Anonymous Report is ticked. Shown when `!doc.is_anonymous`. |
| **Reporter Email** | `reporter_email` | Data |  |  |  | Cleared automatically on anonymous reports; hidden on the form while Anonymous Report is ticked. Shown when `!doc.is_anonymous`. |
| **Reporter Role** | `reporter_role` | Select |  | `Employee` | `Employee`, `Contractor`, `Customer`, `Vendor / Supplier`, `Former Employee`, `Third Party`, `Unknown` | List filter. |
| **Reporter Consents to Follow-up** | `reporter_consent_to_followup` | Check |  | `0` |  | Records whether the reporter agreed to be contacted. |

### Intake - Concern Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Concern Description** | `concern_description` | Text Editor | v |  |  | Detailed narrative of the concern Becomes the Condition of the finding created from the report. |
| **Location of Concern** | `concern_location` | Data |  |  |  | Department, site, or business unit |
| **Period of Concern Start** | `period_of_concern_start` | Date |  |  |  |  |
| **Period of Concern End** | `period_of_concern_end` | Date |  |  |  |  |
| **Persons Involved** | `persons_involved` | Small Text |  |  |  | Persons of interest (kept confidential) |
| **Estimated Financial Impact** | `estimated_financial_impact` | Currency |  |  |  | Becomes the Financial Impact of the finding created from the report. |
| **Evidence Provided** | `evidence_provided` | Check |  | `0` |  |  |
| **Evidence Description** | `evidence_description` | Text |  |  |  | Shown when `doc.evidence_provided`. |

### Triage - Triage

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Triage Status** | `triage_status` | Select | v | `Unreviewed` | `Unreviewed`, `Under Triage`, `Investigation Required`, `No Action Required`, `Referred to External`, `Duplicate` | Unreviewed, Under Triage, Investigation Required, No Action Required, Referred to External or Duplicate; changes are logged as a comment. List view. List filter. |
| **Triaged By** | `triaged_by` | Link |  |  | -> `User` |  |
| **Triage Date** | `triage_date` | Date |  |  |  |  |
| **Triage Notes** | `triage_notes` | Text |  |  |  |  |

### Investigation - Investigation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Investigation Assigned To** | `investigation_assigned_to` | Link |  |  | -> `User` |  |
| **Investigation Start Date** | `investigation_start_date` | Date |  |  |  |  |
| **Investigation Log** | `investigation_log` | Table |  |  | -> `Whistleblower Investigation Log` (child table) | Chronological activity entries; each row has a Confidential tick defaulting to on. |
| **Linked Audit Finding** | `linked_finding` | Link |  |  | -> [Audit Finding](audit-finding.md) | Created when investigation confirms a finding Set by create_finding_from_report; setting it while Outcome is Pending changes Outcome to Substantiated. |
| **Linked Engagement** | `linked_engagement` | Link |  |  | -> [Audit Engagement](audit-engagement.md) | Used as the engagement of the finding when no engagement is passed to create_finding_from_report. |

### Outcome - Outcome

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Outcome** | `outcome` | Select | v | `Pending` | `Substantiated`, `Partially Substantiated`, `Unsubstantiated`, `Unable to Determine`, `Referred Out`, `Pending` | Substantiated, Partially Substantiated, Unsubstantiated, Unable to Determine, Referred Out or Pending; every value except Pending closes the report. List filter. |
| **Closure Date** | `closure_date` | Date |  |  |  | Set to today when Outcome reaches a closing value and the field is empty. |
| **Closed By** | `closed_by` | Link |  |  | -> `User` | Set to the saving user when the report is closed automatically. |
| **Actions Taken** | `actions_taken` | Text Editor |  |  |  |  |
| **Reporter Feedback Provided** | `reporter_feedback_provided` | Check |  | `0` |  |  |
| **Reporter Feedback Date** | `reporter_feedback_date` | Date |  |  |  |  |

### Confidentiality - Confidentiality & Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Confidentiality Level** | `confidentiality_level` | Select | v | `Elevated` | `Standard`, `Elevated`, `Maximum (CAE Only)` | Standard, Elevated or Maximum (CAE Only); defaults to Elevated and is stored as a label, not enforced by code. |
| **Retention Until Date** | `retention_until_date` | Date |  |  |  | When this record can be archived (per retention policy) Date after which the record may be archived under the retention policy; stored only. |
| **Audit Committee Notified** | `audit_committee_notified` | Check |  | `0` |  | Tick once the audit committee has been told; stored only. |
| **External Authorities Notified** | `external_authorities_notified` | Check |  | `0` |  | Tick once external authorities have been told; stored only. |
| **Legal Review Completed** | `legal_review_completed` | Check |  | `0` |  | Tick once legal review is done; stored only. |

## Child tables

### Whistleblower Investigation Log

Child table in field `investigation_log` (**Investigation Log**).

One row in the Investigation Log table of a [Whistleblower Report](whistleblower-report.md): a dated entry recording an investigative activity (interview, document review, evidence collection and so on), who logged it and what was observed.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Log Date** | `log_date` | Date | v | `Today` |  | List view. |
| **Logged By** | `logged_by` | Link |  | `__user` | -> `User` | Defaults to the user adding the row. List view. |
| **Activity Type** | `activity_type` | Select | v |  | `Interview`, `Document Review`, `Evidence Collection`, `Analysis`, `External Consultation`, `Legal Consultation`, `Decision`, `Communication`, `Other` | List view. |
| **Activity Description** | `activity_description` | Text | v |  |  |  |
| **Outcome or Observation** | `outcome_or_observation` | Small Text |  |  |  |  |
| **Confidential** | `confidential` | Check |  | `1` |  | Ticked by default; stored as a marker only, with no separate permission applied. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v |  | v |
| Compliance Officer | v | v |  |  |  |  |  |
| Quality Reviewer | v |  |  |  |  |  |  |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `triaged_by`, `investigation_assigned_to`, `closed_by`, `Whistleblower Investigation Log.logged_by`
- [Audit Finding](audit-finding.md): via `linked_finding`
- [Audit Engagement](audit-engagement.md): via `linked_engagement`

## Behaviour

- If Anonymous Report is ticked, Reporter Name and Reporter Email are cleared on every save, so identity cannot be stored on an anonymous report. Anonymous Report is ticked by default.
- If a Linked Audit Finding is set while Outcome is `Pending`, Outcome is changed to `Substantiated`.
- When Outcome becomes Substantiated, Partially Substantiated, Unsubstantiated, Unable to Determine or Referred Out and Closure Date is empty, Closure Date is set to today and Closed By to the saving user. `Pending` is not a closing outcome.
- After every save in which Triage Status or Outcome changed (including the first save), a Comment is added to the report: `Status change: triage=<Triage Status>, outcome=<Outcome>`. The comment is created with system rights so that it is also written when a guest submitted the report.
- `create_finding_from_report(report_name, engagement_reference=None)` is a whitelisted function that creates an [Audit Finding](audit-finding.md) from a report whose Outcome is Substantiated or Partially Substantiated; see the API reference for the field mapping. It returns the existing finding if the report already has one linked. Without the right outcome it fails with `Cannot create a finding for a report that is not substantiated.`
- Documents are named from the series `WB-.YYYY.-.######`, a generic number that does not reveal the subject.
- Confidentiality Level, Retention Until Date, Audit Committee Notified, External Authorities Notified and Legal Review Completed are recorded fields. No code restricts who can see a report based on Confidentiality Level or archives a report on its Retention Until Date; access is controlled by the role permissions below.
- Permissions: Chief Audit Executive and System Manager (create, read, write, delete, export, share, print, email, report), Audit Manager (create, read, write, print, email, report), Compliance Officer (read and write), Quality Reviewer (read only). Guests have no desk permissions; they reach the DocType only through the web form.
- Track Changes is enabled, so edits to the report are recorded in its version history.

## Related pages

- [Reference index](README.md)
