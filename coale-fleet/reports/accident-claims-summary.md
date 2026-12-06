---
title: Accident Claims Summary
order: 200
---

Accident Claims Summary lists every accident report in a date range with its damage estimate and insurance claim, so you can see what each accident cost, what the insurer paid and how much remains unrecovered.

![Accident Claims Summary report with accidents, claims and a totals row](../images/accident-claims-summary-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users can run the report. Open it from the Fleet workspace, or go to `/desk/query-report/Accident Claims Summary`.

## Filters

| Filter | Description |
|---|---|
| From Date | Required. Defaults to six months before today. Filters on the accident date. |
| To Date | Required. Defaults to today. |
| Claim Status | Optional. Limits the rows to claims in one status: Draft, Filed, Under Review, Assessed, Settled or Rejected. |
| Vehicle | Optional. Limits the rows to one vehicle. |

## Columns

| Column | Description |
|---|---|
| Accident Report | The [Fleet Accident Report](../reference/fleet-accident-report.md). |
| Date | The accident date. |
| Vehicle | The vehicle involved. |
| Severity | Minor, Moderate, Severe or Fatal. |
| Damage Estimate | Total estimated cost on the [Fleet Damage Assessment](../reference/fleet-damage-assessment.md). |
| Claim No | The [Fleet Insurance Claim](../reference/fleet-insurance-claim.md) number. |
| Claim Amount | The amount claimed. |
| Settlement | The amount the insurer paid. |
| Excess | The excess you bear. |
| Unrecovered | The part of the cost you have not recovered. |
| Claim Status | The claim's status, or `No Claim` when the accident has no claim. |
| Days to Settle | Days between the claim filing date and the settlement date. |

## How it is calculated

- **Unrecovered** is the claim amount minus the settlement plus the excess, never below zero. An accident with no claim shows 0.
- **Days to Settle** is shown when the claim has both a filing date and a settlement date.
- The last row, labelled `TOTAL (n)` in the Severity column where n is the number of accidents, adds up the claim amount, settlement and unrecovered columns and shows the average days to settle.
- The **Claim Status** filter applies to the claim, so accidents without a claim are not listed when it is set.

For example, a moderate accident with a claim of 165,000, a settlement of 140,000 and an excess of 15,000 shows an unrecovered amount of 40,000. If the claim was filed on 20 October and settled on 25 November, Days to Settle is 36.

## Export and scheduling

Use the report's **Menu > Export** to download the rows as Excel or CSV, **Menu > Print** for a printable copy, and **Menu > Set Chart** or **Add to Dashboard** for a chart. To receive the report by email on a schedule, create an Auto Email Report for Accident Claims Summary and choose a frequency and the filters.

## See also

- [Fleet Accident Report](../reference/fleet-accident-report.md), [Fleet Damage Assessment](../reference/fleet-damage-assessment.md) and [Fleet Insurance Claim](../reference/fleet-insurance-claim.md)
- [Accidents, damage and claims workflow](../workflows/accidents-damage-and-claims.md)
