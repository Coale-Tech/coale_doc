---
title: K9 Medical Record
order: 180
---

A submittable veterinary visit record: reason, vitals, diagnosis, treatment, medications and costs for one K9 on one date.

**Module:** K9 Health. **Kind:** submittable, tracks changes.

![K9 Medical Record list view](../images/k9-medical-record-01-list.png)

![K9 Medical Record form part1](../images/k9-medical-record-02-form-part1.png)

![K9 Medical Record form part2](../images/k9-medical-record-02-form-part2.png)

![K9 Medical Record medications](../images/k9-medical-record-03-medications.png)

![K9 Medical Record cost items](../images/k9-medical-record-04-cost-items.png)

## Naming

Naming series (`naming_series` field), default `MED-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `MED-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Visit Date** | `visit_date` | Date | v | Today |  | List view. |
| **Veterinary Provider** | `veterinary_provider` | Link | v |  | -> Veterinary Provider | List view, list filter. |
| **Visit Type** | `visit_type` | Select | v |  | `Routine Checkup`, `Vaccination`, `Illness`, `Injury`, `Emergency`, `Surgery`, `Follow-up`, `Other` | List view, list filter. |
| **Reason for Visit** | `reason_for_visit` | Data |  |  |  | List view. |

### Vitals

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Temperature (°F)** | `temperature` | Float |  |  |  |  |
| **Weight (kg)** | `weight_kg` | Float |  |  |  |  |
| **Heart Rate (bpm)** | `heart_rate` | Int |  |  |  |  |
| **Respiratory Rate (bpm)** | `respiratory_rate` | Int |  |  |  |  |
| **Body Condition Score (1-9)** | `body_condition_score` | Int |  |  |  | 1 = Emaciated, 5 = Ideal, 9 = Obese |

### Medical Notes

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Chief Complaint** | `chief_complaint` | Text |  |  |  |  |
| **Diagnosis** | `diagnosis` | Text Editor |  |  |  |  |
| **Treatment Notes** | `treatment_notes` | Text Editor |  |  |  |  |
| **Follow-up Date** | `follow_up_date` | Date |  |  |  |  |
| **Attending Veterinarian** | `attending_veterinarian` | Data |  |  |  |  |

### Medications Prescribed

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Medications** | `medications` | Table |  |  | -> K9 Medication Item |  |

### Costs

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Cost Items** | `cost_items` | Table |  |  | -> K9 Medical Cost Item |  |

### Totals

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Cost** | `total_cost` | Currency |  |  |  | Read-only, list view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Veterinarian | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  |  |  |  | v | v | v |
| K9 Kennel Technician | v | v | v |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [Veterinary Provider](veterinary-provider.md): via `veterinary_provider`
- [K9 Medication Item](k9-medication-item.md): via `medications (table)`
- [K9 Medical Cost Item](k9-medical-cost-item.md): via `cost_items (table)`

## Behaviour

- `before_save()` calls `calculate_costs()`: for every row in `cost_items` with `quantity` and `rate`, `amount = quantity * rate`; `total_cost` is the sum of row amounts.
- `on_submit()` updates the linked K9 Profile: if `weight_kg` is set it becomes `current_weight_kg`; a visit type of `Illness`, `Injury` or `Emergency` sets `health_status = "Treatment"` and `health_alert_level = "High"`; `Routine Checkup` sets `health_status = "Healthy"` and `health_alert_level = "None"`. Other visit types do not change the health fields. The profile is saved with normal permissions (`profile.save()`).
- A second hook in `hooks.py` (`doc_events`) runs `k9sms.events.medical_record.update_profile` on submit; it sets `K9 Profile.last_vet_visit` to `visit_date` (`frappe.db.set_value`).
- Form script: a **Create Vaccination Record** button (shown for vaccination visits) only displays the message "Vaccination record creation feature coming soon".

## Related pages

- [K9 Profile](k9-profile.md)
- [Veterinary Provider](veterinary-provider.md)
- [K9 Medication Item](k9-medication-item.md)
- [K9 Medical Cost Item](k9-medical-cost-item.md)
- [Health and vet records workflow](../workflows/health-welfare-and-veterinary-records.md)
- [Reference index](README.md)
