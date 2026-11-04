---
title: K9 Specialization
order: 280
---

Specialization master (code, category, certifying body, validity, minimum proficiency, training hours and standard training aids). Five rows ship in the fixture `k9_specialization.json`.

**Module:** K9 Training. **Kind:** tracks changes.

![K9 Specialization list view](../images/k9-specialization-01-list.png)

![K9 Specialization form](../images/k9-specialization-02-form.png)

## Naming

By field `specialization_name`: the document name is the value of `specialization_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Specialization Name** | `specialization_name` | Data | v |  |  | Unique, list view. |
| **Code** | `specialization_code` | Data | v |  |  | Unique. |
| **Category** | `category` | Select | v |  | `Detection`, `Patrol`, `Tracking`, `Search & Rescue`, `Protection`, `Other` | List view, list filter. |
| **Certifying Body** | `certifying_body` | Data |  |  |  |  |
| **Validity (Months)** | `certification_validity_months` | Int |  | 12 |  |  |

### Training Requirements

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Initial Training Hours** | `initial_training_hours` | Int |  |  |  |  |
| **Monthly Maintenance Hours** | `monthly_maintenance_hours` | Int |  |  |  |  |
| **Min Proficiency Score (%)** | `minimum_proficiency_score` | Percent |  | 80 |  |  |
| **Recertification Requirements** | `recertification_requirements` | Small Text |  |  |  |  |

### Training Aids

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Standard Training Aids** | `training_aids` | Table |  |  | -> K9 Training Aid Item |  |
| **Description** | `description` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Training Supervisor | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v | v |

## Linked DocTypes

- [K9 Training Aid Item](k9-training-aid-item.md): via `training_aids (table)`

## Behaviour

- Named by `specialization_name`; `track_changes` is on. No controller logic.

## Related pages

- [K9 Specialization Item](k9-specialization-item.md)
- [K9 Certification](k9-certification.md)
- [K9 Training Program Template](k9-training-program-template.md)
- [Reference index](README.md)
