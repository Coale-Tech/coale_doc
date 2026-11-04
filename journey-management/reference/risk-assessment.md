---
title: Risk Assessment
order: 200
---

A **Risk Assessment** holds the calculated risk of one Journey Plan: a destination score, a traveller score, a weighted overall score (0-100) and the resulting rating. It is created automatically when a [Journey Plan](./journey-plan.md) is submitted, but can also be created by hand. Assessors list individual risks in the Identified Risks table.

## Screenshots

![Risk Assessment form](../images/risk-assessment-01-form.png)

The sample record in this screenshot is a draft whose scores were entered by hand for the documentation (destination 46.7, traveller 32.0, overall 41.9); they are not the output of the weighted formula (which would give 40.82 for those two inputs). Assessments created by submitting a Journey Plan always carry the calculated values; see [Risk scoring](../developer/risk-scoring.md).

![Risk Assessment list](../images/risk-assessment-03-list.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Journey Plan | `journey_plan` | Link | Yes | Link to Journey Plan. |
| Assessment Date | `assessment_date` | Datetime | No |  |
| Assessed By | `assessed_by` | Link | No | Link to User. |

### Scores

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Destination Risk Score | `destination_risk_score` | Float | No |  |
| Traveler Risk Score | `traveler_risk_score` | Float | No |  |
| Overall Risk Score | `overall_risk_score` | Float | No |  |
| Overall Risk Rating | `overall_risk_rating` | Select | No | Options: Low, Moderate, Medium, High, Extreme; the first (empty) option is blank. |
| Risk Treatment Required | `risk_treatment_required` | Check | No |  |
| Assessor Notes | `assessor_notes` | Text Editor | No |  |

### Identified Risks

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Identified Risks | `identified_risks` | Table | No | Table of [Identified Risk](./identified-risk.md). |

## Naming and document type

Naming series `JG-RA-.YYYY.-.#####`. Submittable. Title field: `overall_risk_rating`. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | Yes | Yes |
| Journey Security Officer | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Rating.** `validate` fills `overall_risk_rating` from `overall_risk_score` using the Travel Policy thresholds, but only when the rating is empty; a rating typed by the assessor is kept.
- **Automatic creation.** Journey Plan `on_submit` creates one assessment with `assessed_by` set to the submitting user and `risk_treatment_required` ticked for High and Extreme.
- The Compliance Dashboard's *Risk Assessment Completion* KPI is the number of submitted Risk Assessments divided by the number of submitted Journey Plans.

## Related pages

- [Reference index](./README.md)
- [Risk scoring algorithm](../developer/risk-scoring.md)
- [Risk-scored journey plan](../workflows/risk-scored-journey-plan.md)
