---
title: Delivered Hours Summary
order: 40
---

**Delivered Hours Summary** gives four hour totals for one site on one day: the hours the contract required, the hours actually delivered, the hours delivered by replacement guards and the overtime hours. It is the daily hours statement for the client.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md). A similar calculation is available to the apps as `coale_guardaops.api.reports.get_hours_summary` (see the difference below).

## Who uses it

- Operations managers comparing contracted and delivered hours per site.
- Account managers preparing hours evidence for a client invoice.

Access is granted to **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `delivered_hours_summary.json`, `roles`).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Client Site** | `client_site` | Link → [Client Site](../reference/client-site.md) | Yes | none | Site to total. |
| **Date** | `date` | Date | No | Today | Compared with `Guard Deployment.date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Category** | `category` | Data | One of the four fixed labels below. |
| **Hours** | `hours` | Float (precision 2) | The total for that category. |

The report always returns exactly four rows:

| Category | Calculation (all deployments of the site on the date) |
|---|---|
| **Contracted Guarding Hours** | `SUM(contracted_hours)` |
| **Actual Delivered Hours** | `SUM(delivered_hours)` |
| **Replacement Coverage** | `SUM(delivered_hours)` for deployments where `is_replacement = 1` |
| **Overtime** | `SUM(overtime_hours)` |

## How numbers are calculated

- `contracted_hours` on each deployment is derived from its Shift Type when the deployment is saved: end time minus start time, rolled over by 24 hours when the end is not after the start (overnight shifts), rounded to 2 decimals.
- `delivered_hours` is set at check-out: seconds between check-in time and check-out time divided by 3600, rounded to 2 decimals. It stays empty until the guard checks out.
- `overtime_hours` is set at check-out when `delivered_hours` is greater than `contracted_hours`: the difference, rounded to 2 decimals.
- Replacement Coverage is part of Actual Delivered Hours, not an addition to it.

Things that are easy to misread:

- **No status filter.** The report sums every deployment of the site and date, including Scheduled and No-Show ones. Those contribute to **Contracted** hours (their `contracted_hours` is set) and nothing to Delivered. A day with a no-show therefore shows delivered below contracted, which is the intended signal. The app method `get_hours_summary` differs: it only counts `Checked-In` and `Checked-Out` deployments, so its contracted figure is lower on days with no-shows.
- **The Total row is not meaningful.** The report definition has `add_total_row = 1`, so Frappe adds a **Total** row that adds the four rows together (contracted + delivered + replacement + overtime). Do not use it; read the four rows.
- A site-level contracted figure (`Client Site.contracted_daily_hours`) is not used by this report; it is used by [Monthly Compliance](monthly-compliance.md).

## Screenshot

![Delivered Hours Summary for one site on 2 November 2026 showing four categories and a total row](../images/delivered-hours-summary-01-report.png)

Sandbox data for 2 November 2026: 36.00 contracted, 36.42 delivered, 11.92 delivered by replacements and 0.50 overtime. The **Total** row shows 84.84, which is only the arithmetic sum of the four rows (36.00 + 36.42 + 11.92 + 0.50) and has no business meaning.

## Export and scheduling

Use **Menu → Export** (Excel or CSV). For a scheduled e-mail create an **Auto Email Report** and set `client_site` and `date` in its filters (the report fails to return meaningful data without a site). The report is not a Prepared Report.

## Related

- [Guard Deployment](../reference/guard-deployment.md) (how hours are calculated at check-in and check-out)
- [Monthly Compliance](monthly-compliance.md) for the month view
- [Reports overview](README.md)
