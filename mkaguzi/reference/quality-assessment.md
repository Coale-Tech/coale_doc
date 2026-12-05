---
title: Quality Assessment
order: 370
---

A Quality Assessment records an assessment of the internal audit function against the IIA professional standards, as part of the Quality Assurance and Improvement Program. The assessor rates each standard as conforming, partially conforming or not conforming; the system turns those ratings into an attribute score, a performance score and an overall conformance rating, and an action plan records the improvements. The Chief Audit Executive reviews it and presents it to the audit committee.

**Module:** Audit. **Kind:** submittable, tracks changes.

![Quality Assessment list view with a sample record](../images/quality-assessment-01-list.png)

![Quality Assessment form, Details tab with sample data](../images/quality-assessment-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-QA-.YYYY.-.####`.

Title field: `assessment_title`.

Search fields: `assessment_title,assessment_type,lead_assessor`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-QA-.YYYY.-.####` | `IIA-QA-.YYYY.-.####` | Series `IIA-QA-.YYYY.-.####` (mandatory, defaulted). |
| **Assessment Title** | `assessment_title` | Data | v |  |  | List view. |
| **Assessment Type** | `assessment_type` | Select | v |  | `Ongoing Internal`, `Periodic Internal`, `External Assessment`, `Self-Assessment with Independent Validation` | Ongoing Internal, Periodic Internal, External Assessment or Self-Assessment with Independent Validation. List view. List filter. |
| **Assessment Period Start** | `assessment_period_start` | Date | v |  |  |  |
| **Assessment Period End** | `assessment_period_end` | Date | v |  |  |  |
| **Lead Assessor** | `lead_assessor` | Link | v |  | -> `User` | List view. |
| **External Assessor Firm** | `external_assessor_firm` | Data |  |  |  | Only for External Assessment type Used when the assessment type is External Assessment. |
| **Status** | `status` | Select | v | `Planned` | `Planned`, `In Progress`, `Draft Report`, `Final Report`, `Approved`, `Completed` | Planned, In Progress, Draft Report, Final Report, Approved or Completed; Final Report, Approved and Completed make it eligible for get_latest_assessment. List view. List filter. |
| **Report Date** | `report_date` | Date |  |  |  | Used to pick the latest assessment. |
| **Next Assessment Due** | `next_assessment_due` | Date |  |  |  | IIA requires External every 5 years Entered by hand; not calculated. |

### Conformance - IIA Standards Conformance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Standards Conformance** | `standards_conformance` | Table |  |  | -> `Quality Assessment Item` (child table) | Rows drive the attribute, performance and overall scores. |
| **Overall Conformance Rating** | `overall_conformance_rating` | Select |  |  | `Generally Conforms`, `Partially Conforms`, `Does Not Conform` | Read-only; Generally Conforms at 90 or more, Partially Conforms at 60 to below 90, otherwise Does Not Conform. Read-only. List view. |
| **Attribute Score** | `attribute_score` | Percent |  |  |  | % conformance with 1000-series Standards Percentage conformance of rows in the Attribute (1000-1300) category. Read-only. |
| **Performance Score** | `performance_score` | Percent |  |  |  | % conformance with 2000-series Standards Percentage conformance of rows in the Performance (2000-2600) category. Read-only. |

### Strengths & Opportunities - Strengths & Opportunities

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Key Strengths** | `key_strengths` | Text Editor |  |  |  |  |
| **Improvement Opportunities** | `improvement_opportunities` | Text Editor |  |  |  |  |
| **Recommendations Summary** | `recommendations_summary` | Text Editor |  |  |  |  |

### Action Plan - Action Plan

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Improvement Actions** | `improvement_actions` | Table |  |  | -> `Quality Assessment Action` (child table) | Action plan rows with owner, target date and closure notes. |

### Approval & Communication - Approval & Communication

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reviewed by CAE** | `reviewed_by_cae` | Link |  |  | -> `User` | Manual user link; no code reads it. |
| **CAE Review Date** | `cae_review_date` | Date |  |  |  |  |
| **Presented to Audit Committee Date** | `presented_to_audit_committee_date` | Date |  |  |  |  |
| **Audit Committee Acknowledged** | `audit_committee_acknowledged` | Check |  | `0` |  | Tick once the audit committee has acknowledged the report; no code reads it. |
| **Communicated to Stakeholders** | `communicated_to_stakeholders` | Check |  | `0` |  |  |

### References - References

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **IIA Standards Version** | `iia_standards_version` | Data |  | `2024 Global Internal Audit Standards` |  | Defaults to `2024 Global Internal Audit Standards`. |
| **Reference Documents** | `reference_documents` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> [Quality Assessment](quality-assessment.md) | Set by Frappe when a cancelled assessment is amended. Read-only. Not copied. |

## Child tables

### Quality Assessment Item

Child table in field `standards_conformance` (**Standards Conformance**).

One row in the Standards Conformance table of a [Quality Assessment](quality-assessment.md): one IIA standard with its category, conformance rating, evidence, gaps and recommendation. The rating and category drive the assessment's scores.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Standard Number** | `standard_number` | Data | v |  |  | e.g. 1000, 1100, 2010 List view. |
| **Standard Title** | `standard_title` | Data | v |  |  | e.g. Purpose, Authority and Responsibility List view. |
| **Standard Category** | `standard_category` | Select | v |  | `Attribute (1000-1300)`, `Performance (2000-2600)`, `Implementation Guide` | Attribute (1000-1300), Performance (2000-2600) or Implementation Guide; Implementation Guide rows are not scored. List view. |
| **Conformance Rating** | `conformance_rating` | Select | v |  | `Generally Conforms`, `Partially Conforms`, `Does Not Conform`, `Not Applicable` | Generally Conforms, Partially Conforms, Does Not Conform or Not Applicable. List view. |
| **Evidence Observed** | `evidence_observed` | Small Text |  |  |  |  |
| **Gaps Identified** | `gaps_identified` | Small Text |  |  |  |  |
| **Recommendations** | `recommendations` | Small Text |  |  |  |  |
| **Priority** | `priority` | Select |  | `Medium` | `Critical`, `High`, `Medium`, `Low` | List view. |

- Conformance Rating converts to 1.0 (Generally Conforms), 0.5 (Partially Conforms), 0.0 (Does Not Conform) or is excluded (Not Applicable); the category prefix Attribute or Performance decides which score the row feeds. Implementation Guide rows are not scored.

### Quality Assessment Action

Child table in field `improvement_actions` (**Improvement Actions**).

One row in the Improvement Actions table of a [Quality Assessment](quality-assessment.md): an improvement the function commits to, linked to a standard number, with owner, target date, priority, status and closure notes.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Description** | `action_description` | Small Text | v |  |  | List view. |
| **Related Standard** | `related_standard` | Data |  |  |  | Reference to a Standard number from the conformance table Free text standard number matching a row of the conformance table; not validated. List view. |
| **Responsible Owner** | `responsible_owner` | Link |  |  | -> `User` | List view. |
| **Target Completion Date** | `target_completion_date` | Date |  |  |  | List view. |
| **Priority** | `priority` | Select |  | `Medium` | `Critical`, `High`, `Medium`, `Low` |  |
| **Status** | `status` | Select |  | `Open` | `Open`, `In Progress`, `Completed`, `Deferred` | List view. |
| **Completion Date** | `completion_date` | Date |  |  |  |  |
| **Closure Notes** | `closure_notes` | Small Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v | v | v | v |
| Audit Reviewer | v | v |  |  |  |  |  | v | v | v |
| Quality Reviewer | v | v |  |  |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `lead_assessor`, `reviewed_by_cae`, `Quality Assessment Action.responsible_owner`
- [Quality Assessment](quality-assessment.md): via `amended_from`

## Behaviour

- On every save the controller recalculates the scores from the Standards Conformance table. Each row's Conformance Rating is converted to a score: Generally Conforms 1.0, Partially Conforms 0.5, Does Not Conform 0.0. Rows rated Not Applicable are ignored.
- A row counts as an attribute standard when its Standard Category starts with `Attribute` and as a performance standard when it starts with `Performance`. Rows in the `Implementation Guide` category are not scored.
- Attribute Score is the average of the attribute row scores times 100, rounded to 1 decimal, or 0 when there are none. Performance Score is calculated the same way from performance rows.
- Overall Conformance Rating is based on the overall score: when both attribute and performance rows exist the overall score is the simple average of the two scores; otherwise it is whichever score is non-zero. A score of 90 or more is `Generally Conforms`, 60 to below 90 is `Partially Conforms`, and below 60 is `Does Not Conform`. With no scored rows the overall score is 0, so the rating is Does Not Conform.
- `get_latest_assessment` is a whitelisted function that returns the assessment with the latest Report Date among those with status Final Report, Approved or Completed. See the API reference.
- There is no form script, workflow or notification. Next Assessment Due is a date you enter; the note on the field about the IIA five-year external assessment is guidance only and nothing calculates or enforces it.
- Permissions: Chief Audit Executive and System Manager (create, write, submit, cancel, amend, delete), Audit Manager (same without delete), Audit Reviewer and Quality Reviewer (read and write), Audit Committee Member (read, report, export, print, email).

## Related pages

- [Reference index](README.md)
