---
title: Finding Template
order: 210
---

A Finding Template is a reusable set of 5C wording (condition, criteria, cause, consequence, recommendation) plus suggested action-plan details for a recurring type of finding, such as segregation of duties or missing approvals. Auditors apply a template to a new finding or select one in the Finding Assistant so they do not start from a blank form. The app installs a library of templates and you can add your own.

**Module:** Findings. **Kind:** tracks changes.

![Finding Template list view with a sample record](../images/finding-template-01-list.png)

## Naming

Naming series (`naming_series` field), default `IIA-FT-.#####`.

Title field: `template_name`.

Search fields: `template_name,finding_category,risk_category`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-FT-.#####` | `IIA-FT-.#####` |  |
| **Template Name** | `template_name` | Data |  |  |  | Read-only on the form; set by the seed and starter-template routines. Read-only. Not copied. Fetched from `name`. List view. |
| **Finding Category** | `finding_category` | Select | v |  | `Control Deficiency`, `Non-Compliance`, `Inefficiency`, `Error`, `Fraud Indicator`, `Best Practice Opportunity` | List view. List filter. |
| **Risk Category** | `risk_category` | Select |  |  | `Financial`, `Operational`, `Compliance`, `IT`, `Reputational`, `Strategic` | List view. List filter. |
| **Suggested Severity** | `risk_rating` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | When set, `apply_finding_template` copies it to the finding's Severity field (not its Risk Rating). List filter. |
| **Is Active** | `is_active` | Check |  | `1` |  | Only active templates are returned by the template suggestion and Finding Assistant lookups. List view. List filter. |
| **Description** | `description` | Text |  |  |  |  |

### Details - Template Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Condition Template (What was found)** | `condition_template` | Text Editor |  |  |  |  |
| **Criteria Template (What should be)** | `criteria_template` | Text Editor |  |  |  |  |
| **Cause Template (Why it happened)** | `cause_template` | Text Editor |  |  |  |  |
| **Consequence Template (Impact/Outcomes)** | `consequence_template` | Text Editor |  |  |  | Outcomes, financial implications, governance impact |
| **Recommendation Template** | `recommendation_template` | Text Editor |  |  |  |  |
| **Common Evidence Types** | `evidence_types` | Small Text |  |  |  | Recorded with the template for reference. |

### Corrective Actions - Corrective Actions

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Plan Template** | `action_plan_template` | Text Editor |  |  |  | Stored with the template; not copied by `apply_finding_template` or the Finding Assistant. |
| **Responsible Roles** | `responsible_roles` | Small Text |  |  |  | Recorded with the template for reference. |
| **Estimated Effort (Days)** | `estimated_effort_days` | Int |  |  |  | Recorded with the template for reference. |
| **Resources Template** | `resources_template` | Text |  |  |  |  |
| **Verification Methods** | `verification_methods` | Small Text |  |  |  | Recorded with the template for reference. |

### Usage

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Tags** | `tags` | Small Text |  |  |  | Recorded with the template for reference. |
| **Usage Count** | `usage_count` | Int |  |  |  | Incremented by `apply_finding_template`; not changed by the Finding Assistant. Read-only. |
| **Last Used** | `last_used` | Date |  |  |  | Set to the current time by `apply_finding_template`. Read-only. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |

## Behaviour

- Naming: `IIA-FT-.#####`. `template_name` is read-only and is not set by the form; templates created by the install seed functions and the whitelisted `create_common_finding_templates` method set it in code.
- Validation: `At least Condition or Criteria template must be provided` (error) when both `condition_template` and `criteria_template` are empty.
- `apply_finding_template(template_name, finding_doc=None)` (whitelisted, `mkaguzi.findings.doctype.finding_template.finding_template.apply_finding_template`) copies the condition, criteria, cause, consequence and recommendation templates into the finding, copies `finding_category` and `risk_category`, sets the finding's `severity` from the template's `risk_rating` when one is set, increments `usage_count`, sets `last_used` to now and saves the template. It returns the finding document (a new unsaved Audit Finding when `finding_doc` is not given); it does not insert the finding.
- `get_template_suggestions(finding_category=None, risk_category=None)` (whitelisted) returns up to 10 active templates (`name`, `template_name`, `description`, `usage_count`) ordered by `usage_count` descending then most recently modified.
- `create_common_finding_templates()` (whitelisted) creates four starter templates that do not already exist and returns the list of names created: Segregation of Duties Violation (Control Deficiency, Financial), Lack of Detailed Policy and Procedures (Control Deficiency, Operational), Lack of Formal Approvals (Control Deficiency, Financial) and Absence of Supporting Documentation (Error, Compliance).
- On installation the app seeds 25 templates (for example Inadequate Segregation of Duties, Patch Management Gaps, Data Retention Non-Compliant) and 14 more imported from the former Common Finding Template list; templates whose name already exists are skipped.
- The Finding Assistant reads a selected template (with its condition, criteria, cause, consequence and recommendation text, `finding_category` and `risk_category`) to build a draft. Using a template there does not change `usage_count`; only `apply_finding_template` does.
- The helper `add_common_finding_template(row)` (not whitelisted) converts a legacy template row: `finding_category` becomes Non-Compliance when the legacy category is Compliance and Control Deficiency otherwise; `risk_category` maps Financial Controls to Financial, Compliance to Compliance, IT Security to IT, Risk Management to Strategic and anything else to Operational. It returns False when a template of that name already exists.

## Related pages

- [Reference index](README.md)
