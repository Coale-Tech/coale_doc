---
title: Audit Universe
order: 10
---

The Audit Universe is the register of every auditable entity (process, function, department, location, system or compliance area) the internal audit function could audit. Each record carries an inherent risk rating, a control environment rating, a residual risk rating, an audit frequency and the dates of the last and next audit. The Chief Audit Executive and Audit Managers maintain it, and it drives risk-based planning: the Annual Audit Plan, the Risk Based Audit Candidates report and the Audit Coverage by Risk Area report all read it.

**Module:** Risk. **Kind:** tracks changes.

![Audit Universe list](../images/audit-universe-01-list.png)

![Audit Universe form](../images/audit-universe-02-form.png)

![Audit Universe tab risk assessment](../images/audit-universe-03-tab-risk-assessment.png)

![Audit Universe tab audit planning](../images/audit-universe-05-tab-audit-planning.png)

## Naming

Naming series (`naming_series` field), default `IIA-AU-.#####`.

Title field: `auditable_entity`.

Search fields: `auditable_entity,inherent_risk_rating`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-AU-.#####` | Set once. |
| **Universe ID** | `universe_id` | Data |  |  |  | Read-only; generated on save from the entity type code and a running number when blank. Read-only. Not copied. List view. |
| **Auditable Entity** | `auditable_entity` | Data | v |  |  | List view. |
| **Entity Type** | `entity_type` | Select | v |  | `Process`, `Function`, `Department`, `Location`, `System`, `Compliance Area` | List view. List filter. |
| **Department** | `department` | Link |  |  | -> `Department` | List filter. |
| **Location** | `location` | Select |  |  | `Head Office`, `Branch 1`, `Branch 2`, `Warehouse`, `All` |  |
| **Description** | `description` | Text Editor |  |  |  |  |
| **Process Owner** | `process_owner` | Link |  |  | -> `User` |  |

### Risk Assessment - Risk Assessment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Inherent Risk Rating** | `inherent_risk_rating` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Calculated from the Risk Factors table on save; the nightly refresh job may overwrite it with the highest inherent rating found on Risk Assessment register rows that point at this entity. List view. List filter. |
| **Inherent Risk Score** | `inherent_risk_score` | Int |  |  |  | Calculated from the Risk Factors table (capped at 20); read by the residual risk calculation. |
| **Control Environment Rating** | `control_environment_rating` | Select |  |  | `Strong`, `Adequate`, `Weak`, `Not Assessed` | Calculated from the Key Controls table on save; the nightly refresh job overwrites it from the number of High and Critical anomaly alerts in the last 12 months across the organisation (0 Strong, 1 to 5 Adequate, more than 5 Weak). |
| **Control Effectiveness Score** | `control_effectiveness_score` | Int |  |  |  | Rounded average of the Key Controls effectiveness scores (Ineffective 1 to Very Effective 4). |
| **Residual Risk Rating** | `residual_risk_rating` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Calculated on save; the Risk Based Audit Candidates report also uses it, adjusted by a control environment penalty. Read-only. List view. |
| **Residual Risk Score** | `residual_risk_score` | Int |  |  |  | Inherent score minus control effectiveness score, never below 1. Read-only. |
| **Exceeds Risk Appetite** | `exceeds_risk_appetite` | Check |  |  |  | Set when the residual rating is above what the approved Risk Appetite Framework tolerates. Set from the approved Risk Appetite Framework; always 0 when the framework is not Approved. Read-only. |

### Risk Factors & Controls - Risk Factors

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Factors** | `risk_factors` | Table |  |  | -> `Audit Universe Risk Factor` (child table) |  |

### Risk Factors & Controls - Key Controls

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Key Controls** | `key_controls` | Table |  |  | -> `Audit Universe Key Control` (child table) |  |

### Audit Planning - Audit Planning

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Frequency** | `audit_frequency` | Select |  |  | `Quarterly`, `Semi-Annual`, `Annual`, `Bi-Annual`, `Tri-Annual`, `As Needed` | Used to calculate the next scheduled audit and as the target interval in the Audit Coverage and Risk Based Audit Candidates reports. |
| **Last Audit Date** | `last_audit_date` | Date |  |  |  | Entered manually or set by the nightly refresh job from the latest completed Audit Engagement linked to this entity. |
| **Last Audit Reference** | `last_audit_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) |  |
| **Last Audit Opinion** | `last_audit_opinion` | Select |  |  | `Satisfactory`, `Needs Improvement`, `Unsatisfactory` | Reference information; no automatic action depends on it. |
| **Next Scheduled Audit** | `next_scheduled_audit` | Date |  |  |  | Read-only; recalculated on save and by the nightly refresh job. Read-only. |
| **Mandatory Audit** | `mandatory_audit` | Check |  |  |  | Reference information; no automatic action depends on it. |
| **Regulatory Reference** | `regulatory_reference` | Data |  |  |  |  |

### Additional Information - Additional Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notes** | `notes` | Text Editor |  |  |  |  |
| **Is Active** | `is_active` | Check |  | `1` |  | Inactive records are excluded from the summary, both reports, the nightly refresh and risk-based plan suggestions. |

## Child tables

### Audit Universe Risk Factor

Child table in field `risk_factors` (**Risk Factors**).

A row on [Audit Universe](audit-universe.md) describing one risk that applies to the entity: its category, impact, likelihood and weight. The parent calculates the inherent risk score and rating from these rows.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Category** | `risk_category` | Select | v |  | `Financial`, `Operational`, `Compliance`, `Strategic`, `Reputational`, `Technology`, `Human Resources` | List view. |
| **Risk Description** | `risk_description` | Text | v |  |  | List view. |
| **Risk Impact** | `risk_impact` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | List view. |
| **Risk Likelihood** | `risk_likelihood` | Select | v |  | `Low`, `Medium`, `High`, `Very High` | List view. |
| **Risk Weight (%)** | `risk_weight` | Percent | v |  |  | Percentage share of the parent's inherent score; a weight of 0 makes the row count at its unweighted score. |
| **Mitigation Status** | `mitigation_status` | Select |  |  | `Not Mitigated`, `Partially Mitigated`, `Fully Mitigated`, `Accepted` | Stored for reference; not used in the score calculation. |

- The parent maps impact (Low 1, Medium 2, High 3, Critical 4) and likelihood (Low 1, Medium 2, High 3, Very High 4) to numbers and multiplies them. The weight is a percentage; the total across all rows must not exceed 100.

### Audit Universe Key Control

Child table in field `key_controls` (**Key Controls**).

A row on [Audit Universe](audit-universe.md) recording one key control that mitigates the entity's risk, with its type, owner, frequency, effectiveness and test dates. The parent derives the control effectiveness score and control environment rating from these rows.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Control ID** | `control_id` | Data | v |  |  | List view. |
| **Control Description** | `control_description` | Text | v |  |  | List view. |
| **Control Type** | `control_type` | Select | v |  | `Preventive`, `Detective`, `Corrective`, `Directive` |  |
| **Control Owner** | `control_owner` | Link |  |  | -> `User` |  |
| **Control Frequency** | `control_frequency` | Select |  |  | `Continuous`, `Daily`, `Weekly`, `Monthly`, `Quarterly`, `Annually`, `Ad-hoc` |  |
| **Control Effectiveness** | `control_effectiveness` | Select | v |  | `Very Effective`, `Effective`, `Partially Effective`, `Ineffective` | Drives the parent's control effectiveness score and control environment rating. List view. |
| **Last Tested Date** | `last_tested_date` | Date |  |  |  | Reference information; no automatic action depends on it. |
| **Next Test Date** | `next_test_date` | Date |  |  |  | Reference information; no automatic action depends on it. |

- The parent scores effectiveness as Very Effective 4, Effective 3, Partially Effective 2, Ineffective 1 and averages the rows.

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

## Linked DocTypes

- `Department` (stock Frappe/ERPNext DocType): via `department`
- `User` (stock Frappe/ERPNext DocType): via `process_owner`, `Audit Universe Key Control.control_owner`
- [Audit Engagement](audit-engagement.md): via `last_audit_reference`

## Behaviour

- On save, if `universe_id` is blank it is generated as `<CODE>-<NNN>`. The code depends on `entity_type`: PROC (Process), FUNC (Function), DEPT (Department), LOC (Location), SYS (System), COMP (Compliance Area), otherwise GEN. `NNN` is the number of existing universe records of the same entity type plus one, padded to three digits.
- If the Risk Factors table has rows, the total of `risk_weight` across rows must not exceed 100, otherwise the save is rejected with `Total risk factor weights cannot exceed 100%`.
- Inherent risk is calculated from the Risk Factors table when it has rows. Each factor scores impact (Low 1, Medium 2, High 3, Critical 4) multiplied by likelihood (Low 1, Medium 2, High 3, Very High 4). If the row weight is above 0 the score is multiplied by weight/100; a row with weight 0 contributes its unweighted score. `inherent_risk_score` is the rounded sum, capped at 20. `inherent_risk_rating` is Critical at 15 or more, High at 10 or more, Medium at 5 or more, otherwise Low.
- Control effectiveness is calculated from the Key Controls table when it has rows. Each control scores Very Effective 4, Effective 3, Partially Effective 2, Ineffective 1. `control_effectiveness_score` is the rounded average. `control_environment_rating` is Strong when the average is 3.5 or more, Adequate when 2.5 or more, otherwise Weak.
- Residual risk is calculated only when both `inherent_risk_score` and `control_effectiveness_score` are set. `residual_risk_score` = the larger of 1 and (inherent score minus control effectiveness score). `residual_risk_rating` is Critical at 15 or more, High at 10 or more, Medium at 5 or more, otherwise Low.
- `exceeds_risk_appetite` is set to 1 when the approved [Risk Appetite Framework](risk-appetite-framework.md) tolerates a lower rating than `residual_risk_rating`. It is always 0 while the framework is not Approved.
- `next_scheduled_audit` is calculated from `last_audit_date` plus 90 days (Quarterly), 180 (Semi-Annual), 365 (Annual), 730 (Bi-Annual) or 1095 (Tri-Annual). With frequency As Needed or no last audit date, the field is not calculated.
- When the residual risk rating changes on an existing record, every Annual Audit Plan whose `audit_universe` equals this record is re-saved so the plan recalculates.
- The record is included in the status-change log: when `residual_risk_rating` changes on an existing record, an Info comment `Risk Rating changed from <old> to <new>` is added to the timeline.
- A nightly job (02:00) refreshes `last_audit_date`, `next_scheduled_audit`, `control_environment_rating` and `inherent_risk_rating` on all active records without running validation; see `mkaguzi.api.audit_universe_refresh`. Residual risk and the appetite flag are recalculated at the next normal save.
- `mkaguzi.risk.doctype.audit_universe.audit_universe.get_audit_universe_summary` returns, for active records, the count by entity type of Critical, High, Medium and Low residual ratings.
- There is no form script: the form has no custom buttons.

## Related pages

- [Reference index](README.md)
