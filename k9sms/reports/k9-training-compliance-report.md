---
title: K9 Training Compliance Report
order: 50
---

Live query listing every active K9 against its specialization certifications, with the number of training logs in the last 30 days. It is the ad-hoc counterpart of the monthly [K9 Training Compliance Report DocType](../reference/k9-training-compliance-report.md).

![K9 Training Compliance Report](../images/k9-training-compliance-report-query-01-report.png)

## Who can run it

Roles on the Report: K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Auditor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None.

## Columns

| Column | Calculation |
|---|---|
| K9 Name | `K9 Profile.k9_name` (link, width 200). |
| Status | `K9 Profile.status`. |
| Specialization | `K9 Profile Specialization.specialization` of the K9 (one row per specialization). |
| Certification Date, Expiry Date, Days Until Expiry, Cert Status | From the `K9 Certification` of the same K9 and specialization (matched on `k9_profile` and `specialization`; not filtered on docstatus). Blank when the specialization has no certification. |
| Training (30d) | Count of `K9 Training Log` rows of the K9 with `training_date` in the last 30 days. |

K9s with status Deceased, Transferred or Retired are excluded. Rows are sorted by `days_until_expiry` ascending (NULL last-first behaviour is database-defined; expired and nearly expired certifications cluster at the top).

On the sample site most K9s have no specialization rows, so they appear once with blank certification columns.

## Related pages

- [K9 Training Compliance Report DocType](../reference/k9-training-compliance-report.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Reports index](./README.md)
