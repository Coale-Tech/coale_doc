---
title: Bursary Allocation
order: 20
---

The **Bursary Allocation** report lists every [Bursary Award](../reference/bursary-award.md) with its sponsor, student, the amount awarded, how much has been allocated to invoices so far, its workflow state and the dates in which it can be used. The Bursar and the Head Teacher use it to see how much of each sponsor's money is still available to allocate.

## Who uses it

**Bursar** and **Head Teacher**. The user also needs the Bursary Award **report** permission, which both roles have. Open it from the report search, or go to `/desk/query-report/Bursary Allocation`.

## Filters

| Filter | Type | Default | Effect |
|---|---|---|---|
| Student | Link (Student) | | Shows only the awards of one student. |

## Columns

| Column | Description |
|---|---|
| Name | The Bursary Award ID (`EDK-BA-#####`). Links to the award. |
| Sponsor | The [Bursary Sponsor](../reference/bursary-sponsor.md) that funds the award. |
| Student | The beneficiary. |
| Amount | The ceiling the sponsor agreed to pay. |
| Allocated Amount | The total of the allocations whose Payment Entry has not been cancelled. Draft and submitted entries both count. |
| Workflow State | `Draft`, `Pending Approval`, `Approved`, `Rejected` or `Allocated`. |
| Valid From | First day on which the award can be allocated. |
| Valid To | Last day on which the award can be allocated. |

## How it is calculated

The report reads the Bursary Award records the user may see, newest first, and shows the stored values. Nothing is recalculated. The amount still available to allocate on an award is **Amount − Allocated Amount**, and it can only be used while the state is `Approved` or `Allocated` and today is between **Valid From** and **Valid To**. See [Fees and billing](../workflows/fees-and-billing.md) for the invoices an allocation pays and [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md) for the steps.

In the sandbox the awards are: `EDK-BA-00128` allocated Sh 6,000 of Sh 8,000, a second `Allocated` award with Sh 5,000 allocated, an `Approved` award of Sh 10,000 with nothing allocated, a `Pending Approval` award of Sh 12,000, a `Rejected` award of Sh 6,000 and a `Draft` award of Sh 9,000.

The same awards, with their workflow state, are listed in the **Bursary Award** list, where the **Workflow State** and **Allocated Amount** can also be filtered and exported.

## Export and scheduling

Use the report menu **Export** (CSV or Excel), **Print** or **Pick Columns**. The report can also be emailed on a schedule with Frappe's **Auto Email Report**; the app does not schedule it.

> **Unverified:** a screenshot is not included because the report did not open on the sandbox when it was tried (the page reported `DocType Sponsor not found`). The columns and calculation above come from the report definition, and the award figures from the Bursary Award list.

## Related pages

- [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md)
- [Bursary Award](../reference/bursary-award.md)
- [Bursary Sponsor](../reference/bursary-sponsor.md)
- [Pledge Status report](pledge-status.md)
