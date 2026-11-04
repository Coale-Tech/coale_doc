---
title: K9 Deployment
order: 30
---

A submittable record of a K9 deployment (type, location, start and end time, detections, outcome, use of force and bite flags).

**Module:** K9 Operations. **Kind:** submittable, tracks changes.

![K9 Deployment list view](../images/k9-deployment-01-list.png)

![K9 Deployment form](../images/k9-deployment-02-form.png)

![K9 Deployment detections](../images/k9-deployment-03-detections.png)

## Naming

Naming series (`naming_series` field), default `DEP-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `DEP-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Start Date/Time** | `start_datetime` | Datetime | v | now |  | List view. |
| **Deployment Type** | `deployment_type` | Select | v |  | `Patrol`, `Traffic Stop`, `Building Search`, `Area Search`, `Narcotic Detection`, `Explosive Detection`, `Tracking`, `Evidence Search`, `Crowd Control`, `Other` | List view, list filter. |
| **Location** | `location` | Data | v |  |  |  |
| **End Date/Time** | `end_datetime` | Datetime |  |  |  |  |
| **Handler** | `handler` | Link | v |  | -> Employee | List filter. |
| **Duration (minutes)** | `duration_minutes` | Int |  |  |  | Read-only. |
| **Incident Number** | `incident_number` | Data |  |  |  | List view. |

### Incident Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Use of Force** | `use_of_force` | Check |  | 0 |  |  |
| **Bite Incident** | `bite_incident` | Check |  | 0 |  |  |
| **Incident Report Required** | `incident_report_required` | Check |  | 0 |  | Read-only. |

### Outcome

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Outcome** | `outcome` | Select |  |  | `Successful Detection`, `No Detection`, `Apprehension`, `Evidence Found`, `Canceled`, `Other` | List filter. |
| **Positive Alerts** | `positive_alerts` | Int |  | 0 |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

### Detections / Evidence

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Detections** | `detections` | Table |  |  | -> K9 Detection Item |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  | v | v |  | v | v | v |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- `Employee` (stock Frappe/ERPNext DocType): via `handler`
- [K9 Detection Item](k9-detection-item.md): via `detections (table)`

## Behaviour

- `validate()` blocks K9s with status Medical Leave, Retired or Deceased (the readiness guard).
- `before_save()` computes `duration_minutes` (end minus start, never negative) and sets `incident_report_required = 1` when `use_of_force` or `bite_incident` is ticked.
- `on_submit()` increments `K9 Profile.total_deployments` and adds `positive_alerts` to `total_positive_alerts`; `on_cancel()` reverses it.
- Form script: indicators (Incident Report Required / Use of Force/Bite Incident / Normal Deployment, duration) and a **Create Incident Report** button that opens a new [K9 Incident Report](k9-incident-report.md) prefilled with the K9, time, location and deployment.

## Validations and messages

| Message | Raised when |
|---|---|
| K9 is on Medical Leave and cannot be deployed. Please create a new deployment after medical clearance. | validate |
| K9 is Retired and cannot be deployed. | validate |
| K9 is Deceased and cannot be deployed. | validate |

## Related pages

- [K9 Detection Item](k9-detection-item.md)
- [K9 Incident Report](k9-incident-report.md)
- [Deployments and readiness workflow](../workflows/deployments-and-readiness.md)
- [K9 Unit Readiness](../reports/k9-unit-readiness.md)
- [Reference index](README.md)
