---
title: Vendor Performance
order: 60
---

The **Vendor Performance** report lists the active [Approved Vendors](../reference/approved-vendor.md) with how many journeys used each of them and how many incidents occurred on those journeys. It supports the annual vendor review.

![Vendor Performance report](../images/vendor-performance-01-report.png)

## Who uses it

**TRM Manager** only (the report's role list; System Manager is not in the list).

## Filters

| Filter | Type | Options / default | Effect |
|---|---|---|---|
| **Vendor Type** | Select | Accommodation, Transport, Security, Medical, Other | `av.vendor_type = <value>`. |
| **Minimum Journeys** | Int | default `0` | `HAVING total_journeys_used >= <value>`. A value of `0` or empty adds no condition. |

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Vendor** | `vendor` | Link → Approved Vendor | `av.name`. |
| **Vendor Name** | `vendor_name` | Data | `av.vendor_name`. |
| **Type** | `vendor_type` | Data | `av.vendor_type`. |
| **Total Journeys Used** | `total_journeys_used` | Int | `COUNT(DISTINCT jp.name)`, see below. |
| **Incidents Involving Vendor** | `incidents_involving_vendor` | Int | Distinct Incident Reports on those journeys, see below. |
| **Rating** | `rating` | Data | `av.rating` (Excellent, Good, Satisfactory, Poor, or empty). |
| **Last Used** | `last_used` | Date | `MAX(DATE(jp.departure_date))` of those journeys. May be a future date. |

## How the numbers are calculated

1. Take every Approved Vendor with `active = 1` (inactive vendors are excluded).
2. `LEFT JOIN` the **Accommodation** rows of Journey Plans where `acc.provider = av.vendor_name`, then the Journey Plan with `jp.docstatus < 2`. This is a **text match** on the provider name.
3. Group by vendor, apply the *Minimum Journeys* `HAVING`, order by Total Journeys Used, highest first.
4. A second query counts, for each provider name, the distinct Incident Reports whose `journey_plan` has an Accommodation row with that provider. The count is stored in **Incidents Involving Vendor**.

### Worked example

`DOCS Lakeview Hotel Kisumu` is used as accommodation on 5 sandbox journeys (Total Journeys Used 5), and 2 incident reports belong to those journeys (Incidents Involving Vendor 2), Rating Good, Last Used 24-11-2026.

## Things to know

- **Only accommodation is matched.** Transport legs, security providers and medical vendors are not linked to journeys by this query, so a vendor of type Transport, Security or Medical always shows 0 journeys and 0 incidents (see the rows from 12 on in the screenshot), whatever its real use. Filter on **Vendor Type = Accommodation** for meaningful numbers.
- **Spelling matters.** The accommodation `provider` is a free-text Data field, not a Link. If it is typed differently from the vendor's `vendor_name` (extra space, abbreviation), the journey is not counted.
- **Incident counts are not date-limited and not per-vendor attribution.** An incident is counted against a vendor if it occurred anywhere on a journey that included a stay with that vendor; the report does not check where the incident happened. The incident count ignores `docstatus`, so draft and cancelled incidents are counted too.

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)).
