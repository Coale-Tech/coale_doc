---
title: Pledge Status
order: 10
---

The **Pledge Status** report lists every [Fee Pledge](../reference/fee-pledge.md) with the amount the guardian promised, how much of it has been paid, the due date and the current status. The Bursar uses it to see which promises are still open, which are partly paid and which have been broken, without opening each pledge.

![Pledge Status report with six pledges in different states](../images/pledge-status-01-report.png)

## Who uses it

**Bursar** and **Head Teacher**. The user also needs the Fee Pledge **report** permission, which both roles have. Other users cannot open it. Open it from the report search, or go to `/desk/query-report/Pledge Status`.

## Filters

| Filter | Type | Default | Effect |
|---|---|---|---|
| Student | Link (Student) | | Shows only the pledges of one student. |

## Columns

| Column | Description |
|---|---|
| Name | The Fee Pledge ID (`EDK-FP-#####`). Links to the pledge. |
| Student | The student the pledge is for. |
| Guardian | The guardian who made the promise. |
| Amount | The promised amount. |
| Met Amount | The amount paid so far: submitted Payment Entries that name the pledge, plus bursary allocations reserved against it that are still drafts. |
| Due Date | When the pledge is due. |
| Status | `Open`, `Partly Met`, `Met`, `Broken` or `Cancelled`. |

## How it is calculated

The report reads the Fee Pledge records the user may see, newest first, and shows the stored values: **Met Amount** and **Status** are not recalculated by the report. They are refreshed whenever the pledge is saved, when a linked Payment Entry is submitted or cancelled and when the daily reminder job runs. See [Fee Pledge](../reference/fee-pledge.md) for the rules that decide the status.

In the sandbox, the report shows six pledges: Cancelled (Sh 3,500), Open (Sh 4,000), Broken (Sh 6,000, due 2026-10-31), Met (Sh 8,000 of 8,000), and two Partly Met pledges (Sh 5,000 of 12,000, and Sh 6,000 of 10,000).

## Export and scheduling

Use the report menu **Export** (CSV or Excel), **Print** or **Pick Columns**. The report can also be sent on a schedule with Frappe's **Auto Email Report**; the app does not schedule it.

> **Unverified:** the report was run as a user holding every role, not as a Bursar-only or Head Teacher-only user.

## Related pages

- [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md)
- [Fee Pledge](../reference/fee-pledge.md)
- [Bursary Allocation report](bursary-allocation.md)
