---
title: Guardian Consent Coverage
order: 60
---

**Guardian Consent Coverage** lists every guardian and student link in the school, and for each consent purpose shows the guardian's latest decision, or `Missing` if they have never decided. Use it before sending [Scheduled Messages](../workflows/scheduled-messages.md) to see which families have not granted Messaging consent. Before pathway choices open, use it to find Grade 9 families without Data Sharing consent (see [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)).

![Guardian Consent Coverage showing the latest decision per guardian, student and purpose, with Granted and Missing rows](../images/guardian-consent-coverage-01-report.png)

## Who uses it

Script Report on [Guardian Consent](../reference/guardian-consent.md). It can be run by **System Manager**, **Bursar**, **Head Teacher** and **Academic Admin**. The report checks the role again on the server, and also requires report permission on Guardian Consent. To open it, type its name in the search bar, or go to `/desk/query-report/Guardian Consent Coverage`.

## Filters

| Filter | Type | Effect |
|---|---|---|
| Guardian | Link → Guardian | Only this guardian's links. |
| Student | Link → Student | Only this student's guardians. |
| Purpose | Select | `Messaging`, `Photo`, `Trip` or `Data Sharing`. Blank shows all four purposes for each link. |
| Latest decision | Select | `Granted`, `Revoked` or `Missing`. Blank shows all. |

## Columns

| Column | Content |
|---|---|
| Guardian | The Guardian ID (link). |
| Student | The student (link). |
| Purpose | The consent purpose. |
| Latest decision | `Granted`, `Revoked` or `Missing`. |
| Consent record | The Guardian Consent record that holds the latest decision (link). Empty when Missing. |
| Captured on | When that decision was recorded. Empty when Missing. |

## How the numbers are calculated

1. The rows come from the **Guardians** table of every Student: one row per guardian and student pair, times each purpose (or only the selected purpose). Guardians removed from a student no longer appear, even if they once recorded consent.
2. For each guardian, student and purpose, the latest Guardian Consent is chosen by **Captured On**, then by creation time. Its status becomes **Latest decision**. With no record, the row shows `Missing`.
3. The **Latest decision** filter is applied after step 2. So `Revoked` lists pairs whose most recent decision is a revocation, not every pair that ever revoked.

The report uses the same "latest decision wins" rule as the SMS consent check. A `Granted` Messaging row means that guardian will receive scheduled SMS for that student.

To list only the families still missing Data Sharing consent, set **Purpose** = Data Sharing and **Latest decision** = Missing.

![Coverage filtered to Data Sharing: four Grade 9 and 10 families Granted, the rest Missing](../images/guardian-consent-coverage-02-data-sharing.png)

## Export

Use **Actions > Export** (Excel or CSV) or **Actions > Print**. The export contains guardian and student IDs and consent decisions, which are personal data. Store and share it under the school's data protection policy.

## Related pages

- [Guardian Consent](../reference/guardian-consent.md)
- [Parent portal and consent](../workflows/parent-portal-and-consent.md)
- [Scheduled messages](../workflows/scheduled-messages.md)
