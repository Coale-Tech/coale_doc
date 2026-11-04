---
title: K9 Service Statistics
order: 30
---

Lifetime service record per K9: deployments by type, positive alerts, use of force and bites, with a total row.

![K9 Service Statistics report](../images/k9-service-statistics-01-report.png)

## Who can run it

Roles on the Report: K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Auditor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None, and no date limit: all submitted deployments are counted.

## Columns

| Column | Calculation |
|---|---|
| K9 | `K9 Profile.k9_name` (link). |
| Breed | `K9 Profile.breed` (link to K9 Breed). |
| Total Deployments | Count of submitted deployments. |
| Positive Alerts | Sum of `K9 Deployment.positive_alerts`. |
| Patrol / Narcotics / Explosives / SAR | Count of deployments whose `deployment_type` equals `Patrol`, `Narcotics`, `Explosives`, `Search & Rescue` respectively. |
| Use of Force | Count with `use_of_force = 1`. |
| Bite Incident | Count with `bite_incident = 1`. |

The query matches the exact strings `Patrol`, `Narcotics`, `Explosives` and `Search & Rescue`. The `deployment_type` options of [K9 Deployment](../reference/k9-deployment.md) are `Patrol`, `Traffic Stop`, `Building Search`, `Area Search`, `Narcotic Detection`, `Explosive Detection`, `Tracking`, `Evidence Search`, `Crowd Control`, `Other`. Only **Patrol** can ever match; the Narcotics, Explosives and SAR columns always show 0, and deployments of other types count only in Total Deployments.

> **Unverified:** whether the mismatch is intentional. It is visible in the sample data (the sample narcotics and explosives deployments are counted only in Total Deployments).

`add_total_row` is on: the last row (Total) sums the numeric columns. Rows are ordered by total deployments descending, for K9s that are not Deceased or Transferred.

## Related pages

- [K9 Deployment Statistics](./k9-deployment-statistics.md)
- [Deployments and readiness workflow](../workflows/deployments-and-readiness.md)
- [Reports index](./README.md)
