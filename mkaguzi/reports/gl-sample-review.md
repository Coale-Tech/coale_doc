---
title: GL Sample Review
order: 60
---

GL Sample Review lists the general ledger entries that were drawn as a sample for one audit engagement, with the sampling strategy used and the review status of each. Auditors use it as the work list while testing a sample, and managers use it to confirm which entries were sampled and how many are still Pending.

![GL Sample Review report listing sampled general ledger entries for an engagement with sampling strategy and review status](../images/gl-sample-review-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Auditor and Chief Audit Executive.
- Reference DocType: [Audit GL Entry](../reference/audit-gl-entry.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions System Manager, Audit Manager and Auditor have it; Chief Audit Executive has no permission on Audit GL Entry, so that role needs the permission added in **Role Permissions Manager** before it can run the report.
- Report type: Script Report (Audit module) with a filter script. Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/GL Sample Review`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Audit Engagement | `engagement_reference` | Link to [Audit Engagement](../reference/audit-engagement.md) (required) | blank | Shows only samples that belong to this engagement. |
| Sampling Strategy | `sampling_strategy` | Select (blank, Random, Stratified, Judgmental, High-Risk Account, Period End) | blank | Shows only samples drawn with that strategy. |
| Status | `status` | Select (blank, Pending, Reviewed, Acknowledged) | blank | Shows only Audit GL Entry records with that Status. |

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Audit GL Entry | `name` | [Audit GL Entry](../reference/audit-gl-entry.md) name | Link to the audit record. |
| GL Entry | `gl_entry_link` | Audit GL Entry (field **GL Entry**) | Link to the ledger entry. |
| Posting Date | `posting_date` | Audit GL Entry | As stored. |
| Account | `account` | Audit GL Entry | Link to the account. |
| Voucher Type | `voucher_type` | Audit GL Entry | As stored. |
| Voucher No | `voucher_no` | Audit GL Entry | As stored. |
| Debit Amount | `debit_amount` | Audit GL Entry | As stored. Shown as bold currency when above 0, otherwise as plain currency. |
| Credit Amount | `credit_amount` | Audit GL Entry | As stored. Same display as Debit Amount. |
| Sampling Strategy | `_strategy` | Sampling Strategy field, or the strategy tag in Audit Remarks | The Sampling Strategy field when set, otherwise the strategy read from the remark tag. |
| Engagement | `_engagement` | Engagement Reference field, or the engagement tag in Audit Remarks | The Engagement Reference field when set, otherwise the engagement read from the remark tag. |
| Status | `status` | Audit GL Entry | As stored: Pending, Reviewed or Acknowledged. Shown as a coloured label (Pending orange, Reviewed blue, Acknowledged green). |
| Audit Remarks | `audit_remarks` | Audit GL Entry | As stored. |

## How the numbers are calculated

- The report does not calculate figures. It selects the Audit GL Entry records that belong to the engagement and shows them as stored.
- A record belongs to the engagement in either of two ways, and the report accepts both:
  - the record has its **Engagement Reference** field set to the engagement (and **Sampling Strategy** set to the strategy when you filter by strategy); or
  - its **Audit Remarks** field contains the tag `ENG:<engagement>|STRAT:<strategy>`, written by earlier sampling runs. This match uses a `LIKE` comparison on the start of the remark.
- The Status filter, when set, is applied to both ways of matching.
- Rows are sorted by Posting Date, newest first, and at most 2,000 rows are returned.
- The report has no total row, chart or summary.
- **Empty state:** when no record matches, the report shows an empty table with no message. Samples are created by the whitelisted method `mkaguzi.api.gl_sampling.draw_sample`, which creates draft Audit GL Entry records with Status Pending; see [Testing and sampling](../workflows/testing-and-sampling.md).

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it. Because Audit Engagement is a required filter, set it in the Auto Email Report filters (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit GL Entry](../reference/audit-gl-entry.md)
- [Audit Engagement](../reference/audit-engagement.md)
- [Testing and sampling](../workflows/testing-and-sampling.md)
