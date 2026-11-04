---
title: Identified Risk
order: 120
---

Child table of [Risk Assessment](./risk-assessment.md) (`identified_risks`). Each row records one risk with category, likelihood, impact and resulting level.

## Screenshots

![Identified Risk grid](../images/identified-risk-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Category | `risk_category` | Select | No | Options: Political, Security, Health, Natural Disaster, Infrastructure, Cultural, Legal, Other. Shown in list view. |
| Description | `description` | Small Text | No |  |
| Likelihood | `likelihood` | Select | No | Options: Rare, Unlikely, Possible, Likely, Almost Certain. Shown in list view. |
| Impact | `impact` | Select | No | Options: Negligible, Minor, Moderate, Major, Catastrophic. Shown in list view. |
| Risk Level | `risk_level` | Select | No | Options: Low, Moderate, Medium, High, Extreme. Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
