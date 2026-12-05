---
title: Risk Appetite Framework
order: 40
---

The Risk Appetite Framework is a single record that states how much risk the organisation accepts, overall and per risk category. The Chief Audit Executive and Risk Manager maintain it. Once Approved, it is the benchmark that flags Audit Universe records and Risk Assessments whose rating exceeds the tolerated level.

**Module:** Risk. **Kind:** single, tracks changes.

![Risk Appetite Framework form](../images/risk-appetite-framework-02-form.png)

## Naming

Single DocType: one settings record, no list view and no naming.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Identity - Framework Identity

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Framework Name** | `framework_name` | Data | v | `Enterprise Risk Appetite Framework` |  |  |
| **Version** | `version` | Data |  | `1.0` |  |  |
| **Effective Date** | `effective_date` | Date | v |  |  |  |
| **Next Review Date** | `next_review_date` | Date |  |  |  | Frameworks should be reviewed at least annually |
| **Status** | `status` | Select | v | `Draft` | `Draft`, `Approved`, `Under Review`, `Archived` | Only Approved activates the appetite comparison; Draft, Under Review and Archived never flag a rating. |
| **Approved by Board On** | `approved_by_board_on` | Date |  |  |  | Required before status can be Approved. |
| **Approved by CEO** | `approved_by_ceo` | Link |  |  | -> `User` |  |
| **Approved by CAE** | `approved_by_cae` | Link |  |  | -> `User` | Required before status can be Approved. |

### Appetite - Appetite Statements

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Appetite Statements** | `appetite_statements` | Table |  |  | -> `Risk Appetite Statement` (child table) | At least one row is required for Approved; breach status is recalculated per row. |

### Appetite - Overall Appetite

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Overall Appetite Level** | `overall_appetite_level` | Select | v | `Balanced` | `Risk Averse`, `Cautious`, `Balanced`, `Open`, `Risk Seeking` | Sets the highest residual or overall rating that is tolerated before records are flagged. |
| **Appetite Narrative** | `appetite_narrative` | Text Editor |  |  |  | Plain-language statement of overall risk appetite |
| **Key Metrics** | `key_metrics` | Text Editor |  |  |  | KRIs that measure breach of appetite |

### Boundaries & Governance - Boundaries & Tolerance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Regulatory Zero Tolerance** | `regulatory_zero_tolerance` | Check |  | `1` |  | Zero tolerance for regulatory non-compliance Reference information; no automatic action depends on it. |
| **Fraud Zero Tolerance** | `fraud_zero_tolerance` | Check |  | `1` |  | Reference information; no automatic action depends on it. |
| **Safety Zero Tolerance** | `safety_zero_tolerance` | Check |  | `1` |  | Reference information; no automatic action depends on it. |
| **Tolerance Notes** | `tolerance_notes` | Text Editor |  |  |  |  |

### Boundaries & Governance - Governance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Governance Structure** | `governance_structure` | Text Editor |  |  |  | Roles & responsibilities for monitoring appetite |
| **Escalation Criteria** | `escalation_criteria` | Text Editor |  |  |  |  |
| **Breach Response Procedure** | `breach_response_procedure` | Text Editor |  |  |  |  |

### References - References

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **COSO Alignment** | `coso_alignment` | Check |  | `1` |  | Aligned with COSO ERM Framework |
| **ISO 31000 Alignment** | `iso_31000_alignment` | Check |  | `1` |  | Aligned with ISO 31000 |
| **External References** | `external_references` | Small Text |  |  |  |  |

## Child tables

### Risk Appetite Statement

Child table in field `appetite_statements` (**Appetite Statements**).

A row on [Risk Appetite Framework](risk-appetite-framework.md) setting the appetite level, acceptable exposure and current exposure for one risk category.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Category** | `risk_category` | Select | v |  | `Strategic`, `Operational`, `Financial`, `Compliance`, `Reputational`, `Technology`, `Cyber Security`, `Third-Party`, `Legal`, `ESG`, `Human Capital` | List view. |
| **Appetite Level** | `appetite_level` | Select | v |  | `Zero Tolerance`, `Risk Averse`, `Cautious`, `Balanced`, `Open`, `Risk Seeking` | List view. |
| **Appetite Statement** | `appetite_statement` | Small Text | v |  |  |  |
| **Acceptable Exposure Threshold** | `acceptable_exposure_threshold` | Currency |  |  |  | Maximum acceptable financial exposure |
| **Risk Indicator Metric** | `risk_indicator_metric` | Data |  |  |  | KRI that measures this category |
| **Current Exposure** | `current_exposure` | Currency |  |  |  | Latest measured exposure (manually updated) Can be updated through the `update_current_exposure` API; the framework then recalculates the breach status. |
| **Breach Status** | `breach_status` | Select |  | `Within Appetite` | `Within Appetite`, `Approaching Limit`, `Breached` | Calculated by the parent on save when both exposure values are non-zero; Within Appetite by default. List view. |
| **Last Assessed Date** | `last_assessed_date` | Date |  |  |  |  |
| **Responsible Owner** | `responsible_owner` | Link |  |  | -> `User` |  |
| **Escalation Path** | `escalation_path` | Small Text |  |  |  |  |

- The parent recalculates `breach_status` on save when both the acceptable exposure threshold and the current exposure are non-zero: ratio 1.0 or more Breached, 0.8 or more Approaching Limit, below 0.8 Within Appetite.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Chief Audit Executive | v | v | v | v | v | v | v |
| Risk Manager | v | v | v | v | v | v | v |
| Audit Manager | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `approved_by_ceo`, `approved_by_cae`, `Risk Appetite Statement.responsible_owner`

## Behaviour

- When `status` is Approved, saving without the required items is rejected with `Cannot mark Approved without: {0}`, where `{0}` lists any of: Board approval date, CAE approver, and At least one appetite statement.
- Each appetite statement's `breach_status` is recalculated on save when both the acceptable exposure threshold and the current exposure are non-zero: exposure divided by threshold of 1.0 or more is Breached, 0.8 or more is Approaching Limit, below 0.8 is Within Appetite.
- The method `exceeds(rating)` is used by [Audit Universe](audit-universe.md) and [Risk Assessment](risk-assessment.md). It maps Critical to Very High, then returns 1 only if the framework status is Approved and the rating is above the maximum tolerated for `overall_appetite_level`: Risk Averse tolerates Low, Cautious tolerates Medium, Balanced tolerates Medium, Open tolerates High, Risk Seeking tolerates Very High. Ratings are ordered Very Low, Low, Medium, High, Very High.
- Whitelisted `mkaguzi.api.risk.get_appetite_status()` returns the framework status, overall appetite, a count of statements by breach status and the list of statements.
- Whitelisted `mkaguzi.api.risk.update_current_exposure(category, exposure)` needs write permission and updates `current_exposure` on the first statement whose category matches, saves the framework (which recalculates breach status) and returns `updated` or `not_found`. An empty category is rejected with `category is required`.
- This is a Single DocType: there is one record, edited from the form.

## Related pages

- [Reference index](README.md)
