---
title: K9 Training Program Progress
order: 60
---

One row per K9 enrolment in a training program, with the program's category and dates and the enrolment's progress.

![K9 Training Program Progress report](../images/k9-training-program-progress-01-report.png)

## Who can run it

Roles on the Report: System Manager, K9 System Manager, K9 Unit Commander, K9 Training Supervisor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

The report JSON declares no filters, so the Desk filter bar is empty. The script nevertheless reads three optional filter keys when called with them (for example from a link or `frappe.query_reports` extension): `program` (matches the enrolment parent), `k9_profile`, `enrollment_status`.

## Columns

| Column | Source |
|---|---|
| Training Program | `K9 Training Program Enrollment.parent` (the program). |
| K9 | `k9_profile`. |
| Handler | `handler`. |
| Status | `enrollment_status`. |
| Category | `program_category` of the parent program. |
| Current Week, Sessions Completed, Sessions Attended | Enrolment fields. |
| Progress | `progress_percentage`, shown as percent. |
| Enrolled | `enrollment_date`. |
| Start Date, End Date | `start_date` / `end_date` of the parent program. |

Rows are sorted by enrolment date, newest first. The enrolment data are maintained by the program controller and the training log event; see [K9 Training Program](../reference/k9-training-program.md) and [K9 Training Program Enrollment](../reference/k9-training-program-enrollment.md).

## Related pages

- [K9 Training Program](../reference/k9-training-program.md)
- [Reports index](./README.md)
