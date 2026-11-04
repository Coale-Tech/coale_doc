---
title: K9 Deployment Statistics
order: 20
---

Deployment activity per K9 over the last 90 days: number of deployments, positive alerts, durations, and use-of-force and bite counts.

![K9 Deployment Statistics report](../images/k9-deployment-statistics-01-report.png)

## Who can run it

Roles on the Report: K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Auditor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None. The 90-day window is hard-coded in the query (`start_datetime >= DATE_SUB(CURDATE(), INTERVAL 90 DAY)`).

## Columns

| Column | Calculation |
|---|---|
| K9 | `K9 Profile.k9_name` (link). |
| Status | `K9 Profile.status`. |
| Deployments | Count of **submitted** (`docstatus = 1`) deployments of the K9 starting in the last 90 days. |
| Positive Alerts | Number of those deployments whose `positive_alerts` is greater than 0 (a count of deployments with an alert, not the sum of alerts). |
| Total Minutes | Sum of `duration_minutes`. |
| Avg Duration | Average `duration_minutes`, 0 when there are no deployments (`COALESCE(AVG(...), 0)`). |
| Use of Force | Count of deployments with `use_of_force = 1`. |
| Bite Incident | Count of deployments with `bite_incident = 1`. |

Rows cover every K9 whose status is not Deceased or Transferred (including K9s with no deployments, shown with 0), ordered by deployment count descending. No total row.

## Differences from K9 Service Statistics

[K9 Service Statistics](./k9-service-statistics.md) is not time-limited, adds breed, splits by deployment type, and sums `positive_alerts` instead of counting deployments.

## Related pages

- [Deployments and readiness workflow](../workflows/deployments-and-readiness.md)
- [K9 Deployment](../reference/k9-deployment.md)
- [Reports index](./README.md)
