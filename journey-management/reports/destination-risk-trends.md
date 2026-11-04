---
title: Destination Risk Trends
order: 30
---

The **Destination Risk Trends** report lists every [Destination Risk Profile](../reference/destination-risk-profile.md) with a single average score, its stored risk rating, and the number of live journeys that go there. It is used to see which destinations carry the most risk and which of them have travellers on the way.

![Destination Risk Trends report](../images/destination-risk-trends-01-report.png)

## Who uses it

**TRM Manager** and **Journey Security Officer** (the report's role list). Typical use: after the daily risk sync (see [Scheduled jobs](../administration/scheduled-jobs.md#sync_risk_intelligence-daily)), review which destinations are highest and whether any approved or in-progress journey is exposed to them. For how destination data is maintained see [Destination risk intelligence](../workflows/destination-risk-intelligence.md).

## Filters

| Filter | Type | Options | Effect |
|---|---|---|---|
| **Country** | Link → Country | | `drp.country = <value>`. |
| **Risk Rating** | Select | Low, Moderate, Medium, High, Extreme | `drp.overall_risk_level = <value>`. |

Both are optional.

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Destination** | `destination` | Link → Destination Risk Profile | `drp.name` (`Country` or `Country-City`, set by the DocType's `autoname`). |
| **Country** | `country` | Link → Country | `drp.country`. |
| **City** | `city` | Data | `drp.city`. |
| **Current Risk Score** | `current_risk_score` | Float | Average of the six sub-scores, rounded to 2 decimals. |
| **Previous Score** | `previous_score` | Float | Always `0` (see below). |
| **Change** | `change` | Float | `current_risk_score - previous_score`. |
| **Risk Rating** | `risk_rating` | Data | `drp.overall_risk_level`. |
| **Active Journeys** | `active_journeys` | Int | Count of distinct Journey Plans, see below. |

## How the numbers are calculated

**Current Risk Score** is

```
ROUND( (political_stability_score + security_threat_score + crime_level_score
      + health_risk_score + natural_disaster_risk_score
      + infrastructure_quality_score) / 6, 2 )
```

with any empty sub-score counted as `0` (`IFNULL(..., 0)`) but still divided by 6. Scores are 1 to 10; higher means more dangerous, except Infrastructure Quality where 10 is best.

**The report does not invert Infrastructure Quality.** The Python helper `get_average_risk_score()` on the DocType does (it uses `11 - infrastructure_quality_score`); the report does not, so a destination with poor infrastructure looks *safer* here than in the helper. The journey risk calculation described in [Risk-scored Journey Plan](../workflows/risk-scored-journey-plan.md) also inverts it. Treat the report's score as a quick ranking, not as the score used for approvals.

**Risk Rating** is the stored `overall_risk_level` field. It is an ordinary Select that is **not** derived from the sub-scores, so it can disagree with Current Risk Score: in the screenshot Uganda-Entebbe has score 5.500 and rating **Low**, Mozambique-Pemba has the same score and rating **Extreme**.

**Previous Score and Change are placeholders.** The query hard-codes `0 AS previous_score`; the code comment says it defaults to 0 "without version history". No history is read, so **Change always equals Current Risk Score**. Despite the report's name, it shows no trend today.

**Active Journeys** counts `DISTINCT jp.name` where the plan reaches the profile through the Journey Destination table (`jd.destination_risk_profile = drp.name`), `jp.docstatus < 2` and `jp.status IN ('Approved', 'In Progress')`. Rows are ordered by Current Risk Score, highest first.

### Worked example

Profile `Somalia-Mogadishu` has sub-scores political 9, security 10, crime 8, health 8, natural disaster 6, infrastructure 2. The report computes (9 + 10 + 8 + 8 + 6 + 2) / 6 = 43 / 6 = **7.17**, rating **Extreme**, Active Journeys **1** (the approved sandbox journey to Mogadishu). With infrastructure inverted the helper would give (9 + 10 + 8 + 8 + 6 + 9) / 6 = 8.33.

`Kenya-Kisumu` (4, 4, 5, 5, 4, 5) gives 27 / 6 = **4.50**, rating Moderate, Active Journeys **2** (the two in-progress sandbox journeys).

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)).
