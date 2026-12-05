---
title: Auditor Competency Profile
order: 130
---

The Auditor Competency Profile holds one auditor's qualifications: certifications, skills, continuing professional education (CPE) hours, performance and development plan. Managers use it to check who is qualified for an assignment and whether CPE targets are met. Resource Allocation rows of an Annual Audit Plan and Audit Team rows of an engagement link to it and warn about expired certifications.

**Module:** Audit. **Kind:** tracks changes.

## Naming

Naming series (`naming_series` field), default `IIA-ACP-.YYYY.-.####`.

Search fields: `auditor,current_role,audit_specialization`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-ACP-.YYYY.-.####` | `IIA-ACP-.YYYY.-.####` |  |
| **Auditor** | `auditor` | Link | v |  | -> `User` | Required user; the profile is found by this value when plans and engagements link their rows. Unique. List view. List filter. |
| **Full Name** | `full_name` | Data |  |  |  | Read-only; fetched from the auditor user. Read-only. Fetched from `auditor.full_name`. List view. |
| **Current Role** | `current_role` | Select | v |  | `Audit Manager`, `Auditor`, `Audit Reviewer`, `Quality Reviewer`, `Chief Audit Executive`, `Compliance Officer`, `Risk Manager` | List view. List filter. |
| **Years of Experience** | `years_of_experience` | Float |  | `0` |  | List view. |
| **Audit Specialization** | `audit_specialization` | Select |  |  | `Financial`, `Operational`, `IT`, `Compliance`, `Forensic`, `ESG`, `Integrated` | List filter. |

### Certifications & Skills - Certifications

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Certifications** | `certifications` | Table |  |  | -> `Auditor Certification` (child table) |  |
| **Active Certifications Count** | `active_certifications_count` | Int |  |  |  | Read-only; certification rows with status Active. Read-only. List view. |

### Certifications & Skills - Skills

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Skills** | `skills` | Table |  |  | -> `Auditor Skill Entry` (child table) |  |
| **Average Skill Level** | `average_skill_level` | Float |  |  |  | 1=Beginner, 5=Expert Read-only; mean of skill proficiency ratings. Read-only. |

### CPE & Performance - CPE / Training

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **CPE Entries** | `cpe_entries` | Table |  |  | -> `Auditor CPE Entry` (child table) |  |
| **CPE Hours (Current Year)** | `cpe_hours_current_year` | Float |  |  |  | Read-only; CPE hours dated this calendar year. Read-only. List view. |
| **CPE Target Hours** | `cpe_target_hours` | Float |  | `40` |  | Annual IIA target: 40h CPE for CIA holders Annual CPE target; defaults to 40. |
| **CPE Compliance Status** | `cpe_compliance_status` | Select |  |  | `Compliant`, `Approaching Deficit`, `Deficit` | Read-only; Compliant, Approaching Deficit or Deficit based on hours against target. Read-only. List view. |

### CPE & Performance - Performance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Engagements Led** | `engagements_led_count` | Int |  |  |  | Read-only; engagements where this user is Lead Auditor. Read-only. |
| **Findings Raised** | `findings_raised_count` | Int |  |  |  | Read-only; findings created by this user. Read-only. |
| **Last Evaluation Date** | `last_evaluation_date` | Date |  |  |  |  |
| **Evaluation Rating** | `evaluation_rating` | Select |  |  | `Exceptional`, `Exceeds Expectations`, `Meets Expectations`, `Needs Improvement`, `Unsatisfactory` |  |

### Development - Development Plan

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Development Goals** | `development_goals` | Text Editor |  |  |  |  |
| **Next Target Certification** | `next_target_certification` | Data |  |  |  |  |
| **Mentor** | `mentor` | Link |  |  | -> `User` |  |

## Child tables

### Auditor Certification

Child table in field `certifications` (**Certifications**).

One professional certification held by an auditor (for example CIA or CISA) with issue and expiry dates and status.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Certification Name** | `certification_name` | Select | v |  | `CIA`, `CFE`, `CISA`, `CRMA`, `CCSA`, `CFSA`, `CRMA`, `CISA`, `CISSP`, `CPA`, `ACCA`, `CFA`, `Certified ESG Analyst`, `Other` | List view. |
| **Certification Code** | `certification_code` | Data |  |  |  | Cert number/ID |
| **Issuing Body** | `issuing_body` | Data |  |  |  | e.g. IIA, ISACA, AICPA List view. |
| **Issue Date** | `issue_date` | Date | v |  |  |  |
| **Expiry Date** | `expiry_date` | Date |  |  |  |  |
| **Status** | `status` | Select |  | `Active` | `Active`, `Expired`, `In Progress`, `Lapsed` | List view. |
| **Notes** | `notes` | Small Text |  |  |  |  |

- Expiry Date and Status are read by the expired-certification check used by Annual Audit Plan and Audit Engagement: a certification counts as expired when its Expiry Date is before today or its Status is Expired or Lapsed.

### Auditor Skill Entry

Child table in field `skills` (**Skills**).

One skill of an auditor with a proficiency rating, years of use and supporting evidence.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Skill Area** | `skill_area` | Select | v |  | `Financial Accounting`, `IFRS/GAAP`, `Internal Controls`, `Fraud Examination`, `IT Audit`, `Data Analytics`, `SQL/Reporting`, `Risk Assessment`, `Process Mapping`, `Report Writing`, `Interview Skills`, `Project Management`, `ESG/Sustainability`, `Cybersecurity`, `Forensic Investigation`, `Other` | List view. |
| **Proficiency Level** | `proficiency_level` | Rating | v |  |  | 1=Beginner, 5=Expert List view. |
| **Years Using** | `years_using` | Float |  |  |  |  |
| **Last Used Date** | `last_used_date` | Date |  |  |  |  |
| **Evidence Notes** | `evidence_notes` | Small Text |  |  |  |  |

- Proficiency Level ratings are averaged into Average Skill Level on the Auditor Competency Profile.

### Auditor CPE Entry

Child table in field `cpe_entries` (**CPE Entries**).

One continuing professional education activity of an auditor, with date, type, hours, provider and topic.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Activity Date** | `activity_date` | Date | v |  |  | List view. |
| **Activity Title** | `activity_title` | Data | v |  |  | List view. |
| **Activity Type** | `activity_type` | Select | v |  | `Course`, `Conference`, `Webinar`, `Self-Study`, `On-the-job`, `Teaching/Speaking`, `Publication`, `Other` | List view. |
| **CPE Hours** | `cpe_hours` | Float | v |  |  | List view. |
| **Provider** | `provider` | Data |  |  |  |  |
| **Certificate Attached** | `certificate_attached` | Check |  | `0` |  |  |
| **Topic Category** | `topic_category` | Select |  |  | `Audit Standards`, `Accounting`, `IT/Cybersecurity`, `Regulatory`, `Fraud`, `ESG`, `Ethics`, `Leadership`, `Domain-Specific`, `Other` | List view. |
| **Notes** | `notes` | Small Text |  |  |  |  |

- CPE Hours of entries dated in the current calendar year are summed into CPE Hours (Current Year) on the Auditor Competency Profile.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `auditor`, `mentor`

## Behaviour

- Active Certifications Count = number of certification rows whose Status is Active (expiry dates are not considered).
- Average Skill Level = mean of the Proficiency Level rating of skill rows that have a value (0 when none), rounded to two decimals.
- CPE Hours (Current Year) = sum of CPE Hours for entries dated on or after 1 January of the current year, rounded to one decimal.
- CPE Compliance Status compares CPE Hours (Current Year) with CPE Target Hours (40 when blank): Compliant at 100 percent or more, Approaching Deficit from 60 percent, Deficit below 60 percent.
- Engagements Led = number of Audit Engagements whose Lead Auditor is this auditor; Findings Raised = number of Audit Findings created by (owned by) this auditor.
- All calculated fields are refreshed on every save.
- Whitelisted `get_cpe_summary()` returns the number of profiles, the counts that are Compliant, Approaching Deficit and Deficit, and each profile's CPE hours, target and status.
- The helper `flag_expired_certifications` used by the Annual Audit Plan and Audit Engagement controllers finds this profile by auditor, links it and raises the orange expired-certification alert for any certification with an Expiry Date before today or status Expired or Lapsed.

## Related pages

- [Reference index](README.md)
