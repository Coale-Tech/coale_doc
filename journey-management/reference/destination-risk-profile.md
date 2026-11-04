---
title: Destination Risk Profile
order: 80
---

A **Destination Risk Profile** stores the six 1-10 risk scores, the overall risk level, advisory text and local emergency numbers of a country or a city. Journey Plans link destinations to these profiles, and the scores feed the destination score of the risk assessment. The daily risk-intelligence job refreshes the scores from the configured provider.

## Screenshots

![Destination Risk Profile form](../images/destination-risk-profile-01-form.png)

![Destination Risk Profile form part 2](../images/destination-risk-profile-02-form-part-2.png)

![Destination Risk Profile list](../images/destination-risk-profile-03-list.png)

## Field reference

### Location

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Country | `country` | Link | Yes | Link to Country. Shown in list view. |
| City | `city` | Data | No | Shown in list view. |
| Overall Risk Level | `overall_risk_level` | Select | Yes | Entered manually (or by data entry); it is not recalculated from the scores. Options: Low, Moderate, Medium, High, Extreme. Shown in list view. |
| Data Source | `data_source` | Data | No |  |
| Last Updated | `last_updated` | Datetime | No |  |

### Risk Scores

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Political Stability | `political_stability_score` | Int | No |  |
| Security Threat | `security_threat_score` | Int | No |  |
| Crime Level | `crime_level_score` | Int | No |  |
| Health Risk | `health_risk_score` | Int | No |  |
| Natural Disaster Risk | `natural_disaster_risk_score` | Int | No |  |
| Infrastructure Quality | `infrastructure_quality_score` | Int | No |  |

### Advisory Information

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Recommended Precautions | `recommended_precautions` | Text Editor | No |  |
| Cultural Considerations | `cultural_considerations` | Text Editor | No |  |
| Local Laws & Regulations | `local_laws_regulations` | Text Editor | No |  |

### Emergency Numbers

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Emergency Numbers | `emergency_numbers` | Table | No | Table of [Emergency Number](./emergency-number.md). |

## Naming and document type

Named in code (`autoname`): `<Country>-<City>` when a city is set, otherwise `<Country>`. The name cannot be typed by the user. Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | Yes | Yes |
| TRM Manager | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Security Officer | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Name.** `autoname` produces `<country>-<city>` or `<country>` (no trailing dash).
- **Score validation.** `validate` requires each of the six scores to be between 1 and 10 when it is non-zero, otherwise `<label> must be between 1 and 10`. A score left empty or 0 is accepted and ignored in averages.
- **Last Updated** is set to the current time on every save.
- **Average used for risk.** `get_average_risk_score()` averages the five danger scores plus the inverted infrastructure score (`11 - infrastructure_quality_score`); empty scores are skipped.
- **Daily sync.** `tasks.sync_risk_intelligence` overwrites the six scores from the configured provider; see [Destination risk intelligence](../workflows/destination-risk-intelligence.md).

## Related pages

- [Reference index](./README.md)
- [Destination risk intelligence](../workflows/destination-risk-intelligence.md)
- [Destination Risk Trends](../reports/destination-risk-trends.md)
