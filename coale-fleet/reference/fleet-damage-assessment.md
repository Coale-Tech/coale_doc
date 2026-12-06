---
title: Fleet Damage Assessment
order: 305
---

A Fleet Damage Assessment lists the damaged components of a vehicle after an accident, with the estimated repair cost of each, the assessor's recommendation and photos. Its total becomes the amount of the insurance claim.

![Fleet Damage Assessment with three damage items and the total estimate](../images/fleet-damage-assessment-01-form.png)

- DocType: `Fleet Damage Assessment` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: [Fleet Accident Report](fleet-accident-report.md), Vehicle, Employee, Company, [Damage Item](fleet-damage-assessment.md), [Assessment Photo](fleet-damage-assessment.md).

## Working with the assessment

- Created from the accident report (**Actions > Create Damage Assessment**) or by hand by choosing the **Accident Report**. The vehicle and plate are filled in from the report.
- Add a row to **Damage Items** for each component: the damage description, the estimated repair cost and **Needs Replacement**.
- **Total Estimated Cost** is the sum of the item costs and is recalculated on every save.
- Status is Pending, In Progress or Completed. **Repair Recommendation** is Repair or Write-off.
- Add photos in **Assessment Photos**.

The document is saved, not submitted.

## Creating the insurance claim

When the status is Completed and the accident report has no claim, choose **Actions > Create Insurance Claim**. The app creates a Draft [Fleet Insurance Claim](fleet-insurance-claim.md) using the vehicle's insurance company and policy number, with the claim amount set to the total estimate, links it to the accident report and shows `Insurance Claim {0} created`. If the report already has a claim you see `Insurance Claim already exists: {0}`.

![Fleet Damage Assessment list](../images/fleet-damage-assessment-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select |  | Series used to name the assessment. Options: `DA-.YYYY.-.####`. Default `DA-.YYYY.-.####`. Hidden. |
| Accident Report | `accident_report` | Link | Yes | Accident the assessment covers. Links to [Fleet Accident Report](fleet-accident-report.md). |
| Vehicle | `vehicle` | Link |  | Vehicle, from the accident. Links to Vehicle. Read-only. Fetched from `accident_report.vehicle`. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate. Read-only. Fetched from `vehicle.license_plate`. |
| Status | `status` | Select | Yes | Pending, In Progress or Completed. Options: `Pending`, `In Progress`, `Completed`. Default `Pending`. Shown in list view. |
| Assessment Date | `assessment_date` | Date |  | Date of the assessment. Shown in list view. |
| Assessor | `assessor` | Link |  | Employee who assessed the damage. Links to Employee. |
| Assessor Name | `assessor_name` | Data |  | Name of the assessor. Read-only. Fetched from `assessor.employee_name`. |
| Company | `company` | Link | Yes | Company. Links to Company. Default `{frappe.defaults.get_user_default('Company')}`. |
| **Damage Assessment** | | Section | | |
| Damage Items | `damage_items` | Table |  | Damaged components with estimated repair cost. Child table of [Damage Item](fleet-damage-assessment.md). |
| Total Estimated Cost | `total_estimated_cost` | Currency |  | Sum of the item estimates. Calculated on save. Read-only. Shown in list view. |
| Repair Recommendation | `repair_recommendation` | Select |  | Repair or Write-off. Options: (blank), `Repair`, `Write-off`. |
| Assessment Notes | `assessment_notes` | Text Editor |  | Findings. |
| **Assessment Photos** | | Section | | |
| Assessment Photos | `assessment_photos` | Table |  | Photos of the damage. Child table of [Assessment Photo](fleet-damage-assessment.md). |

### Damage items

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Component | `component` | Data | Yes | Damaged part. Shown in list view. |
| Damage Description | `damage_description` | Small Text |  | Damage found. Shown in list view. |
| Estimated Repair Cost | `estimated_repair_cost` | Currency | Yes | Estimated cost. Shown in list view. |
| Needs Replacement | `needs_replacement` | Check |  | Tick if the part must be replaced. Shown in list view. |

### Assessment photos

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Photo | `photo` | Attach Image | Yes | Image. Shown in list view. |
| Caption | `caption` | Data |  | Caption. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes | Yes | Yes |  |  | Yes |  |  |
| System Manager | Yes | Yes | Yes |  |  | Yes |  |  |

Damage items and assessment photos: access follows the parent document.

## See also

- [Fleet Accident Report](fleet-accident-report.md)
- [Fleet Insurance Claim](fleet-insurance-claim.md)
- [Accidents, damage and claims workflow](../workflows/accidents-damage-and-claims.md)
