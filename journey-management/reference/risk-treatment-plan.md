---
title: Risk Treatment Plan
order: 210
---

A **Risk Treatment Plan** records what will be done about the risks of a Journey Plan, as a list of [Treatment Actions](./treatment-action.md), and the residual risk that remains afterwards. The Journey Assessment flow flags `Risk Treatment Required` on the Risk Assessment when the rating is High or Extreme; the plan itself is created manually.

## Screenshots

![Risk Treatment Plan form](../images/risk-treatment-plan-01-form.png)

![Risk Treatment Plan list](../images/risk-treatment-plan-03-list.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Journey Plan | `journey_plan` | Link | Yes | Link to Journey Plan. |
| Risk Assessment | `risk_assessment` | Link | No | Link to Risk Assessment. |
| Residual Risk Rating | `residual_risk_rating` | Select | No | Options: Low, Moderate, Medium, High, Extreme; the first (empty) option is blank. |
| Approved By | `approved_by` | Link | No | Link to User. |
| Approval Date | `approval_date` | Datetime | No |  |

### Treatment Actions

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Treatment Actions | `treatment_actions` | Table | No | Table of [Treatment Action](./treatment-action.md). |

## Naming and document type

Naming series `JG-RTP-.YYYY.-.#####`. Submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | Yes | Yes |
| Journey Security Officer | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **On submit** the plan writes its own name into `risk_treatment_plan` on the linked Journey Plan (`frappe.db.set_value`).
- No validation or automatic creation exists; nothing forces a plan to exist when `risk_treatment_required` is ticked on the assessment.

## Related pages

- [Reference index](./README.md)
- [Risk-scored journey plan](../workflows/risk-scored-journey-plan.md)
