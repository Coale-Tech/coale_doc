---
title: K9 Unit Readiness
order: 10
---

One row per K9 that is not Deceased or Transferred, showing status, active handler, certification counts, training and deployment activity over the last 30 days and health status. Use it as a daily roll call of what the unit can field.

![K9 Unit Readiness report](../images/k9-unit-readiness-01-report.png)

## Who can run it

Roles on the Report: K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Auditor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None. The report is a fixed SQL query (Query Report, `add_total_row` off).

## Columns

| Column | Source | Calculation |
|---|---|---|
| K9 | `K9 Profile.k9_name` | Link to the profile. |
| Status | `K9 Profile.status` | As stored. |
| Current Handler | `K9 Handler Assignment.handler` | Handler (Employee) of the assignment that is `is_active = 1` and submitted (`docstatus = 1`) for this K9. Blank when none. If a K9 has several active assignments (for example Primary plus Backup) the K9 appears once per active assignment. |
| Valid Certs | `K9 Certification` | Count of certifications of this K9 with status `Valid`. |
| Expiring | `K9 Certification` | Count with status `Expiring Soon`. |
| Training (30d) | `K9 Training Log` | Count of training logs with `training_date` in the last 30 days (any docstatus). |
| Deployments (30d) | `K9 Deployment` | Count of submitted deployments with `start_datetime` in the last 30 days. |
| Health Status | `K9 Profile.health_status` | As stored. |

Rows are sorted by status, then K9 name. K9s with status Retired are included; only Deceased and Transferred are excluded.

## Reading the sample screenshot

On the sample site the first rows show K9s with 0 valid certificates and a handler, a K9 `In Training` with no handler, and a `Retired` K9. Training and deployment counts come from the sample training logs and deployments.

## Related pages

- [Deployments and readiness workflow](../workflows/deployments-and-readiness.md)
- [K9 Profile](../reference/k9-profile.md), [K9 Certification](../reference/k9-certification.md), [K9 Deployment](../reference/k9-deployment.md)
- [Reports index](./README.md)
