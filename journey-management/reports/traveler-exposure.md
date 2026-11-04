---
title: Traveler Exposure
order: 50
---

The **Traveler Exposure** report shows, for every [Traveler Profile](../reference/traveler-profile.md), how many journeys the person has been on, how many are live, how many were High or Extreme risk, and when they last departed.

![Traveler Exposure report](../images/traveler-exposure-01-report.png)

## Who uses it

**TRM Manager** and **Journey Executive** (the report's role list). Typical use: identify frequent or high-risk travellers, and travellers with a high-profile threat profile who currently have a journey in progress.

## Filters

| Filter | Type | Options | Effect |
|---|---|---|---|
| **Threat Profile** | Select | Standard, Elevated, High-Profile, VIP | `tp.threat_profile = <value>`. |
| **From Date** | Date | | `jp.departure_date >= <value>`. |
| **To Date** | Date | | `jp.departure_date <= <value>` (datetime compared with a date, see [common behaviour](./README.md#common-behaviour)). |

All optional.

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Traveler** | `traveler` | Link → Traveler Profile | `tp.name`. |
| **Name** | `full_name` | Data | `tp.full_name`. |
| **Contact** | `contact` | Link → Contact | `tp.contact`. |
| **Total Journeys** | `total_journeys` | Int | `COUNT(DISTINCT jp.name)`. |
| **Active Journeys** | `active_journeys` | Int | Distinct journeys with `jp.status IN ('Approved', 'In Progress')`. |
| **High Risk Journeys** | `high_risk_journeys` | Int | Distinct journeys with `jp.overall_risk_rating IN ('High', 'Extreme')`. |
| **Last Journey Date** | `last_journey_date` | Date | `MAX(DATE(jp.departure_date))`. May be a future date. |
| **Threat Profile** | `threat_profile` | Data | `tp.threat_profile`. |

## How the numbers are calculated

`tabTraveler Profile` is `LEFT JOIN`ed to `tabJourney Client Traveler` (`jct.traveler_profile = tp.name`) and then to `tabJourney Plan` (`jp.name = jct.parent AND jp.docstatus < 2`), grouped by traveller and ordered by Total Journeys, highest first. A traveller appears on a journey when they are a row of its **Client Travelers** table with the **Traveler Profile** link filled in; a row that has only a Contact and no Traveler Profile is not counted here.

### Worked example

In the screenshot `Otieno Odhiambo` (Elevated) has 2 total journeys, 1 active: the two journeys are `JG-JP-2026-00019` (Completed) and `JG-JP-2026-00021` (In Progress), and the last departure is 04-11-2026. `Pierre Dupont` (High-Profile) has 2 total, 0 active, last departure 03-03-2026.

## Things to know

- **Date filters hide travellers with no journeys.** Without a date filter, travellers who have never travelled are listed with zeros. As soon as *From Date* or *To Date* is set, the condition on `jp.departure_date` is part of the `WHERE`, so rows with no journey (NULL) fail it and are dropped.
- Cancelled journeys (`docstatus = 2`) are not counted, but a plan whose `status` is Cancelled and whose `docstatus` is still 0 or 1 **is** counted in Total Journeys.
- **High Risk Journeys** reads the rating stored on the plan; it does not recompute it.

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)).
