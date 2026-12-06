---
title: Fleet Running Cost Report
order: 140
---

Fleet Running Cost Report shows the running cost of the whole fleet per day or per month, with cost per kilometre and per day.

![Fleet Running Cost Report in daily mode for 24 to 26 November, with a total row](../images/fleet-running-cost-report-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Fleet Running Cost Report**.

## Filters

| Filter | Description |
|---|---|
| Period Type | Daily or Monthly. Default Monthly (six months). Daily defaults to 30 days. |
| Start Date, End Date | The period. |
| Vehicle | One vehicle, in Daily mode only. Monthly ignores it. |

> **Unverified:** The report has no filter definitions of its own in the form, so the filters above are the values the calculation reads; the screenshot was taken with them set from a link. Check the filter bar on your site.

## Columns

**Daily:** Date, Day, Total KM, Fuel, Maintenance, Driver, Other (insurance, overhead and depreciation), Total Cost, Cost/KM, Cost/Day, with a TOTAL row.

**Monthly:** Month, Year, Days, Total KM, Fuel, Maintenance, Tyres, Inspection, Driver, Insurance, Overhead, Depreciation, Total Cost, Cost/KM, Cost/Day.

## Calculation

For every day or month the report asks the cost engine for the fleet cost (see [Vehicle TCO and cost per km](vehicle-tco-and-cost-per-km.md)) and shows the totals. Daily mode asks for each date and vehicle separately, so it is slow: three days took about 46 seconds on the test site. Keep the range short, or use Monthly.

In the screenshot, 25 November shows 487 km, fuel of 28,465.82 and a total of 33,711.45; the three days total 41,767.70.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report. Slow runs may be turned into a background report by Frappe, as described in [Cost Per KM Report](cost-per-km-report.md).

## See also

- [Cost Per KM Report](cost-per-km-report.md), [Vehicle Cost Summary](../reference/vehicle-cost-summary.md)
