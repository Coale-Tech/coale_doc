---
title: K9 Profile
order: 220
---

The master record for one working dog: identity, lifecycle, current status and handler, specializations, health summary, training totals and documents. Most other DocTypes link to it.

**Module:** K9 Management. **Kind:** tracks changes.

![K9 Profile list view](../images/k9-profile-01-list.png)

![K9 Profile form identity](../images/k9-profile-02-form-identity.png)

![K9 Profile form lifecycle](../images/k9-profile-03-form-lifecycle.png)

![K9 Profile form assignment](../images/k9-profile-04-form-assignment.png)

![K9 Profile form health](../images/k9-profile-05-form-health.png)

![K9 Profile form training](../images/k9-profile-06-form-training.png)

![K9 Profile form documents](../images/k9-profile-07-form-documents.png)

![K9 Profile form statistics](../images/k9-profile-08-form-statistics.png)

## Naming

Naming series (`naming_series` field), default `K9-.YYYY.-.#####`.

Title field: `call_name`. Search fields: `k9_name, call_name, microchip_id`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Identity (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v |  | `K9-.YYYY.-.#####` | Set once. |
| **Photo** | `k9_photo` | Attach Image |  |  |  |  |
| **Registered Name** | `k9_name` | Data | v |  |  | List view, list filter, bold. |
| **Call Name** | `call_name` | Data | v |  |  | List view, bold. |
| **Breed** | `breed` | Link | v |  | -> K9 Breed | List view, list filter. |
| **Sex** | `sex` | Select | v |  | `Male`, `Female`, `Neutered Male`, `Spayed Female` | List filter. |
| **Color & Markings** | `color_markings` | Small Text |  |  |  |  |

### Identification

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Microchip ID** | `microchip_id` | Data | v |  |  | 15-digit ISO microchip number Unique. |
| **Tattoo/Brand ID** | `tattoo_brand` | Data |  |  |  |  |
| **Registration Number** | `registration_number` | Data |  |  |  | AKC/UKC/Agency registration |
| **Badge/Service Number** | `badge_number` | Data |  |  |  |  |

### Lifecycle (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Date of Birth** | `date_of_birth` | Date | v |  |  |  |
| **Current Age** | `current_age` | Data |  |  |  | Calculated automatically Read-only. |
| **Date Acquired** | `date_acquired` | Date | v |  |  |  |
| **Acquisition Source** | `acquisition_source` | Data |  |  |  | Breeder, donor, transfer source |
| **Acquisition Cost** | `acquisition_cost` | Currency |  |  |  |  |

### Current Status

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Status** | `status` | Select | v | Active | `Active`, `In Training`, `Medical Leave`, `Light Duty`, `Retired`, `Deceased`, `Transferred` | List view, list filter. |
| **Status Reason** | `status_reason` | Small Text |  |  |  | Depends on: `eval:['Medical Leave', 'Light Duty', 'Retired', 'Deceased', 'Transferred'].includes(doc.status)`. |
| **Status Changed On** | `status_changed_on` | Date |  |  |  | Read-only. |
| **Status Changed By** | `status_changed_by` | Link |  |  | -> User | Read-only. |

### Retirement Planning

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Projected Retirement Date** | `projected_retirement_date` | Date |  |  |  |  |
| **Actual Retirement Date** | `actual_retirement_date` | Date |  |  |  | Depends on: `eval:doc.status == 'Retired'`. |
| **Retirement Reason** | `retirement_reason` | Select |  |  | `Age`, `Health`, `Performance`, `Handler Retirement`, `Other` (first value blank) | Depends on: `eval:doc.status == 'Retired'`. |
| **Adoption Status** | `adoption_status` | Select |  |  | `With Handler`, `With Family`, `With Organization`, `Deceased` (first value blank) | Depends on: `eval:doc.status == 'Retired'`. |
| **Adopter Information** | `adopter_info` | Small Text |  |  |  | Depends on: `eval:doc.status == 'Retired'`. |

### Assignment (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Primary Handler** | `current_handler` | Link |  |  | -> Employee | List view, list filter. |
| **Backup Handler** | `backup_handler` | Link |  |  | -> Employee |  |
| **Unit/Department** | `department` | Link | v |  | -> Department | List filter. |
| **Home Kennel** | `home_kennel` | Link |  |  | -> K9 Kennel Facility |  |
| **Assigned Vehicle** | `assigned_vehicle` | Link |  |  | -> K9 Vehicle |  |

### Specializations

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Primary Specialization** | `primary_specialization` | Link |  |  | -> K9 Specialization | List filter. |
| **Certification Status** | `certification_status` | Select |  |  | `Valid`, `Expiring Soon`, `Expired`, `None` | Read-only. |
| **All Specializations** | `specializations` | Table |  |  | -> K9 Profile Specialization |  |

### Health (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Current Weight (kg)** | `current_weight_kg` | Float |  |  |  | Updated from latest weight log Read-only. |
| **Ideal Weight (kg)** | `ideal_weight_kg` | Float |  |  |  |  |
| **Weight Status** | `weight_status` | Select |  |  | `Normal`, `Underweight`, `Overweight`, `Alert` | Read-only. |
| **Height at Withers (cm)** | `height_at_withers_cm` | Float |  |  |  |  |
| **Temperament Score** | `temperament_score` | Rating |  |  |  |  |
| **Temperament Notes** | `temperament_notes` | Small Text |  |  |  |  |

### Health Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Health Status** | `health_status` | Select |  | Healthy | `Healthy`, `Monitoring`, `Treatment`, `Critical` | Read-only. |
| **Health Alert Level** | `health_alert_level` | Select |  | None | `None`, `Low`, `Medium`, `High` | Read-only. |
| **Last Vet Visit** | `last_vet_visit` | Date |  |  |  | Read-only. |
| **Next Vaccination Due** | `next_vaccination_due` | Date |  |  |  | Read-only. |
| **Dietary Restrictions/Allergies** | `dietary_restrictions` | Small Text |  |  |  |  |
| **Medical Notes** | `medical_notes` | Small Text |  |  |  |  |

### Training (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Training Hours** | `total_training_hours` | Float |  |  |  | Read-only. |
| **Training Hours (This Month)** | `training_hours_this_month` | Float |  |  |  | Read-only. |

### Current Training Program

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Current Training Program** | `current_training_program` | Link |  |  | -> K9 Training Program | Read-only. |
| **Program Start Date** | `program_start_date` | Date |  |  |  | Read-only. |
| **Program End Date** | `program_end_date` | Date |  |  |  | Read-only. |
| **Program Progress** | `program_progress` | Percent |  |  |  | Read-only. |

### Training Program History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Training Program Enrollments** | `training_program_enrollments` | Table |  |  | -> K9 Training Program Enrollment | Read-only. |

### Documents (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Pedigree Papers** | `pedigree_papers` | Attach |  |  |  |  |
| **DNA Profile** | `dna_profile` | Attach |  |  |  |  |
| **Paw Prints** | `paw_prints` | Attach |  |  |  |  |
| **Additional Photos** | `additional_photos` | Attach |  |  |  |  |

### Quick Access

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Emergency QR Code** | `qr_code` | Attach Image |  |  |  | Scan for emergency medical info Read-only. |
| **Emergency Card URL** | `emergency_card_url` | Data |  |  |  | Read-only. |

### Statistics (tab)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Service Days** | `total_service_days` | Int |  |  |  | Read-only. |
| **Total Deployments** | `total_deployments` | Int |  |  |  | Read-only. |
| **Total Positive Alerts** | `total_positive_alerts` | Int |  |  |  | Read-only. |
| **Total Apprehensions** | `total_apprehensions` | Int |  |  |  | Read-only. |
| **Career Success Rate (%)** | `success_rate` | Percent |  |  |  | Read-only. |

### Status Change History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Status History** | `status_history` | Table |  |  | -> K9 Status History | Read-only. |

### Next Status Change Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reason for Status Change** | `status_change_reason` | Text |  |  |  | Provide a reason for this status change (required when changing to certain statuses) Depends on: `eval:doc.__islocal`. |
| **Additional Context** | `status_change_context` | Small Text |  |  |  | Additional context or notes about this status change Depends on: `eval:doc.__islocal`. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v |
| K9 Training Supervisor | v | v | v |  |  |  |  | v | v | v |
| K9 Veterinarian | v | v | v |  |  |  |  | v | v | v |
| K9 Kennel Technician | v |  |  |  |  |  |  | v | v | v |
| K9 Quartermaster | v |  |  |  |  |  |  | v | v | v |
| K9 Legal | v |  |  |  |  |  |  | v | v | v |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Breed](k9-breed.md): via `breed`
- `User` (stock Frappe/ERPNext DocType): via `status_changed_by`
- `Employee` (stock Frappe/ERPNext DocType): via `current_handler`, `backup_handler`
- `Department` (stock Frappe/ERPNext DocType): via `department`
- [K9 Kennel Facility](k9-kennel-facility.md): via `home_kennel`
- [K9 Vehicle](k9-vehicle.md): via `assigned_vehicle`
- [K9 Specialization](k9-specialization.md): via `primary_specialization`
- [K9 Profile Specialization](k9-profile-specialization.md): via `specializations (table)`
- [K9 Training Program](k9-training-program.md): via `current_training_program`
- [K9 Training Program Enrollment](k9-training-program-enrollment.md): via `training_program_enrollments (table)`
- [K9 Status History](k9-status-history.md): via `status_history (table)`

## Behaviour

- `validate()` runs `validate_microchip_id()` (15 digits, unique), `validate_dates()` and `validate_status_change()`.
- Status values requiring a reason (`status_change_reason` or the status history tab): Medical Leave, Light Duty, Retired, Deceased, Transferred.
- `before_save()`: calculates `current_age` (for example `5 years, 6 months`), `total_service_days` from `date_acquired`, and stamps `status_changed_on` and `status_changed_by` when `status` changes.
- `on_update()`: when `status` changed, writes a Frappe audit log, appends a row to the `status_history` child table (see [K9 Status History](k9-status-history.md)) and notifies recipients; critical statuses (Deceased, Retired, Medical Leave, Transferred) also email the configured recipients.
- Whitelisted `get_k9_status_history(k9_profile)` (read permission checked) returns `current_status`, `current_duration`, `history` and `statistics`.
- Form script: indicator "<status> (since <time>)", button **Status Statistics**, reason prompt on status change.
- Many fields are read-only and are maintained by other documents: `current_weight_kg`, `weight_status`, `health_status`, `last_vet_visit`, `next_vaccination_due`, `total_training_hours`, `training_hours_this_month`, `total_deployments`, `total_positive_alerts`, `current_training_program`, `certification_status`.
- `events.k9_profile.calculate_age` is also registered in `doc_events` for `before_save`.

## Validations and messages

| Message | Raised when |
|---|---|
| Microchip ID must be exactly 15 digits (ISO 11784/11785 format) | validate_microchip_id |
| This Microchip ID is already registered to another K9 | Duplicate microchip. |
| Date Acquired cannot be before Date of Birth | validate_dates |
| Reason is required when changing status to '{new_status}'. Please provide a reason in the Status History tab. | Status moved to a reason-required status without `status_change_reason`. |
| Not permitted | `get_k9_status_history` without read permission. |

## Related pages

- [K9 Breed](k9-breed.md)
- [K9 Status History](k9-status-history.md)
- [K9 Profile Specialization](k9-profile-specialization.md)
- [K9 Handler Assignment](k9-handler-assignment.md)
- [K9 Kennel Facility](k9-kennel-facility.md)
- [K9 Vehicle](k9-vehicle.md)
- [K9 Profile lifecycle workflow](../workflows/k9-profile-lifecycle.md)
- [Reference index](README.md)
