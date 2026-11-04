---
title: Journey Risk Summary
order: 10
---

The **Journey Risk Summary** lists [Journey Plans](../reference/journey-plan.md) with their status, overall risk rating, numeric risk score, dates and destinations. It is the portfolio view: which journeys exist, how risky each one is, and where they go.

![Journey Risk Summary report](../images/journey-risk-summary-01-report.png)

## Who uses it

- **TRM Manager**, **Journey Executive** and **System Manager** (the report's role list; the Report permission on Journey Plan is also required).
- Typical use: review every pending and live journey by rating, or pull all High and Extreme journeys for a period.

## Filters

| Filter | Type | Options | Effect (from `journey_risk_summary.py`) |
|---|---|---|---|
| **Status** | Select | Draft, Approved, In Progress, Completed, Cancelled | `jp.status = <value>`. Reads the `status` field, not `journey_status` or `approval_status`. |
| **Risk Rating** | Select | Low, Moderate, Medium, High, Extreme | `jp.overall_risk_rating = <value>`. |
| **From Date** | Date | | `jp.departure_date >= <value>`. |
| **To Date** | Date | | `jp.return_date <= <value>`. The journey must **return** on or before the date (at 00:00 on that date, see [common behaviour](./README.md#common-behaviour)). |

All four are optional. Combined, a journey must start on or after *From Date* **and** return on or before *To Date*, so a journey that straddles the window edge is excluded.

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Journey Plan** | `journey_plan` | Link → Journey Plan | `jp.name`. |
| **Title** | `title` | Data | `jp.title`. |
| **Status** | `status` | Data | `jp.status`. |
| **Risk Rating** | `risk_rating` | Data | `jp.overall_risk_rating`. Empty until the plan has been rated. |
| **Risk Score** | `risk_score` | Float | `ra.overall_risk_score` from the submitted [Risk Assessment](../reference/risk-assessment.md) linked to the plan. Empty when there is none. |
| **Start Date** | `start_date` | Date | `DATE(jp.departure_date)`. |
| **End Date** | `end_date` | Date | `DATE(jp.return_date)`. |
| **Destinations** | `destinations` | Data | `city, country` of every row of the plan's **Journey Destination** table, in table order, joined with `, `. |

## How the numbers are calculated

- The main query selects from `tabJourney Plan` with `docstatus < 2` (drafts and submitted plans; cancelled plans are excluded) and `LEFT JOIN`s `tabRisk Assessment` on `ra.journey_plan = jp.name AND ra.docstatus = 1`. Rows are ordered by `departure_date DESC`.
- A second query fetches destinations for all returned plans in one go and the report joins them in Python.
- **Risk Score** and **Risk Rating** are two different stored values. The rating is `jp.overall_risk_rating`; the score is the Risk Assessment's `overall_risk_score`. How both are produced (weights 0.6 destination and 0.4 traveller; thresholds 20/40/60/80) is described in [Risk-scored Journey Plan](../workflows/risk-scored-journey-plan.md).
- **Total row.** `add_total_row` is on, so the Risk Score column is summed in the footer (1,148.600 in the screenshot). The sum of risk scores has no business meaning; ignore it.

### Worked example

Sandbox journey `JG-JP-2026-00021` (DOCS Nimbus Logistics, Kisumu) appears with Status **In Progress**, Risk Rating **Medium**, Risk Score **42.000**, 04-11-2026 to 06-11-2026, Destinations **Kisumu, Kenya**. Its single submitted Risk Assessment is `JG-RA-2026-00034` with `overall_risk_score` 42.0.

## Things to know

- **One row per submitted Risk Assessment.** Because the join is a `LEFT JOIN` on every submitted assessment, a Journey Plan with more than one submitted Risk Assessment appears once per assessment, each with its own score (rows 6/7, 8/9 and so on in the screenshot show this). In the sandbox, 15 Journey Plans have more than one submitted Risk Assessment. Cancel the superseded assessment to remove the duplicate row.
- **Rating and score can disagree**, for example Risk Rating "Low" with a score of 63.000 in the screenshot: the two come from different records (the plan's stored rating versus the assessment's score) and are not recomputed by the report.
- A plan with no destinations shows an empty **Destinations** cell; a plan with no rating shows an empty Risk Rating.

## Export and scheduling

Standard Actions menu (Export, Print, PDF) and **Auto Email Report** (see [Reports](./README.md#common-behaviour)). The report uses `Script Report` type; nothing needs to be configured in the app.
