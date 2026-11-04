---
title: K9 Training Compliance Item
order: 340
---

Child table of [K9 Training Compliance Report](k9-training-compliance-report.md): per-K9 sessions, hours and compliance flag.

**Module:** K9 Training. **Kind:** child table.

![K9 Training Compliance Item compliance breakdown](../images/k9-training-compliance-report-03-compliance-breakdown.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view. |
| **K9 Call Name** | `k9_name` | Data |  |  |  | Read-only, list view. |
| **Status** | `k9_status` | Select |  |  | `Active`, `Light Duty`, `Medical Leave`, `In Training`, `Retired`, `Deceased` | Read-only, list view. |
| **Training Sessions** | `training_sessions` | Int |  |  |  | Read-only, list view. |
| **Training Hours** | `total_training_hours` | Float |  |  |  | Read-only, list view. |
| **Compliant** | `compliant` | Check |  |  |  | Read-only, list view. |
| **% of Required** | `compliance_percentage` | Percent |  |  |  | Read-only. |
| **Avg Performance** | `performance_score` | Percent |  |  |  | Read-only. |
| **Specialization** | `primary_specialization` | Link |  |  | -> K9 Specialization | Read-only. |
| **Handler** | `handler` | Link |  |  | -> Employee | Read-only. |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Training Compliance Report](k9-training-compliance-report.md).

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [K9 Specialization](k9-specialization.md): via `primary_specialization`
- `Employee` (stock Frappe/ERPNext DocType): via `handler`

## Behaviour

- No controller logic.

## Related pages

- [K9 Training Compliance Report](k9-training-compliance-report.md)
- [Reference index](README.md)
