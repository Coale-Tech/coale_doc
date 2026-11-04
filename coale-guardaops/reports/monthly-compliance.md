---
title: Monthly Compliance
order: 60
---

**Monthly Compliance** is the month-end service-level statement for one client site: contracted guarding hours, delivered hours, ad-hoc hours, how much of the delivered time was replacement cover (split by reason), overtime, and a compliance percentage. It is the report to attach to a client's monthly service review.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md) and [Client Site](../reference/client-site.md). The whitelisted method `coale_guardaops.api.reports.get_monthly_compliance` used by the apps is **not** the same calculation: it takes an optional `company`, covers the current month only and returns attendance, no-show, SLA, resolution and face-compliance rates (see [API reference](../administration/api-reference.md)).

## Who uses it

- Account and operations managers preparing the monthly client review.
- Regional and country managers checking SLA compliance across sites (one site at a time).

Access is granted to **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `monthly_compliance.json`, `roles`).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Client Site** | `client_site` | Link → [Client Site](../reference/client-site.md) | Yes | none | Site to report on. |
| **Month** | `month` | Date | No | Today | Any date inside the month to report on; the report uses the first to the last day of that month. |

The Python reads `filters.get(...)` without a guard, so the report must be run with filters; it cannot be run as an Auto Email Report with an empty filter set.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Category** | `category` | Data | Row label (fixed list below). |
| **Value** | `value` | Data | The figure, pre-formatted as text (hours with one decimal, or a percentage). |

Because **Value** is a text column it cannot be sorted or totalled numerically, and the report has no total row.

## Rows and how each is calculated

Let *days* be the number of calendar days in the chosen month, and consider only deployments of the site dated in that month with status `Checked-In` or `Checked-Out`.

| Row | Calculation |
|---|---|
| **Total Contracted Guarding Hours** | `Client Site.contracted_daily_hours` × *days* (all calendar days of the month, weekends included; 0 if the site field is empty). |
| **Total Delivered Guarding Hours** | `SUM(delivered_hours)`. A deployment that is Checked-In but not yet checked out has no delivered hours yet. |
| **Ad-hoc Additional Hours** | `SUM(delivered_hours)` for deployments with no `roster_schedule` (created by hand, not generated from a roster). |
| *--- Absence Coverage Breakdown ---* | Separator row, empty value. |
| **Sickness Coverage** | `SUM(delivered_hours)` where `is_replacement = 1` and `replacement_reason = 'Sick Replacement'`. |
| **Leave Coverage** | Same with reason `Leave Cover`. |
| **Training Hours** | Same with reason `Training`. |
| **Total Replacement Coverage** | `SUM(delivered_hours)` where `is_replacement = 1`, whatever the reason. |
| **Overtime Hours** | `SUM(overtime_hours)`. |
| *--- Compliance ---* | Separator row, empty value. |
| **Compliance Percentage** | `round(Total Delivered / Total Contracted × 100, 1)`, shown with a `%` sign; `0%` when the contracted total is 0. |

Points to be aware of:

- The three breakdown rows do not have to add up to **Total Replacement Coverage**: reasons `No Change`, `Reassignment` and `Other` count only in the total. In particular, replacements made through standby-pool assignment keep the reason `No Change` (see the known issue in [Daily Reconciliation](daily-reconciliation.md)), so they fall outside the breakdown.
- Compliance is delivered divided by the site's **contracted daily hours for every calendar day** of the month, not by the hours of the deployments actually scheduled. Mid-month roll-outs, partial months and a `contracted_daily_hours` that is blank or inflated therefore give misleading percentages.
- Unlike [Delivered Hours Summary](delivered-hours-summary.md) (all statuses, per day, contracted hours taken from the deployments), this report takes its contracted figure from the Client Site.

## Screenshot

![Monthly Compliance for November 2026 for a sandbox site](../images/monthly-compliance-01-report.png)

The sandbox site for November 2026 (30 days). Contracted is 1080.0 (36 hours a day × 30 days), delivered is 60.3, of which 11.9 hours are leave cover (equal to the total replacement coverage), overtime is 0.6, and compliance is 5.6% (60.3 / 1080). The low percentage reflects the small amount of sandbox check-in data, not a defect.

## Export and scheduling

Use **Menu → Export** (Excel or CSV) or **Print / PDF**. To e-mail it monthly, create an **Auto Email Report** with `client_site` and `month` set; remember that a fixed `month` date does not move on, so schedule it manually or accept that it always reports the month of the filter date. The report is not a Prepared Report.

## Related

- [Client Site](../reference/client-site.md) (the `contracted_daily_hours` field), [Guard Deployment](../reference/guard-deployment.md)
- [Delivered Hours Summary](delivered-hours-summary.md), [Reports overview](README.md)
