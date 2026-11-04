---
title: K9 Monthly Training Summary
order: 70
---

Summarises **submitted** [K9 Monthly Training Record](../reference/k9-monthly-training-record.md) documents: days trained, hours, a one-line detection summary and the overall assessment.

> **Unverified:** no screenshot with data. The sample site only has a draft monthly record, and the report reads submitted records only, so it displays "Nothing to show". No real document was submitted to produce one.

## Who can run it

Roles on the Report: System Manager, K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Handler. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None declared in the report JSON. The script reads optional `k9_profile`, `handler`, `training_month`, `training_year` keys.

## Columns

| Column | Source |
|---|---|
| K9 | `k9_profile`. |
| Handler | `handler`. |
| Month | `training_month`. |
| Year | `training_year`. |
| Days Trained | `total_days_trained`. |
| Total Hours | `total_hours`. |
| Detection Summary | Built per record from the `scent_detection_summary` child rows: `<scent type>: <detections> detected` for each scent with more than zero detections, joined with commas; `No detections` when none. |
| Assessment | `overall_assessment`. |
| Status | `Submitted` or `Draft` (only submitted records are selected, so always `Submitted`). |

Records are filtered to `docstatus = 1` and ordered by year then month, newest first. `add_total_row` is on.

The module also defines the helpers `get_yearly_summary(k9_profile, year)` (whitelisted) and `get_k9_training_comparison(k9_profiles, start_year, end_year)`, which are not used by the report grid.

## Related pages

- [K9 Monthly Training Record](../reference/k9-monthly-training-record.md)
- [Reports index](./README.md)
