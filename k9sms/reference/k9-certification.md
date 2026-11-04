---
title: K9 Certification
order: 20
---

A submittable certification of a K9 for a specialization (certificate number, dates, certifying body, hours, proficiency). Status is computed from the expiry date.

**Module:** K9 Training. **Kind:** submittable, tracks changes.

![K9 Certification list view](../images/k9-certification-01-list.png)

![K9 Certification form](../images/k9-certification-02-form.png)

## Naming

Naming series (`naming_series` field), default `CERT-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `CERT-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Specialization** | `specialization` | Link | v |  | -> K9 Specialization | List view, list filter. |
| **Certification Date** | `certification_date` | Date | v | Today |  | List view. |
| **Expiry Date** | `expiry_date` | Date | v |  |  | List view, list filter. |
| **Certifying Body** | `certifying_body` | Data | v |  |  | List view. |

### Certification Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Certificate Number** | `certificate_number` | Data |  |  |  |  |
| **Instructor/Examiner Name** | `instructor_name` | Data |  |  |  |  |
| **Training Hours Completed** | `training_hours_completed` | Float |  |  |  |  |
| **Proficiency Score** | `proficiency_score` | Percent |  |  |  |  |

### Status

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Days Until Expiry** | `days_until_expiry` | Int |  |  |  | Read-only, list view. |
| **Status** | `status` | Select |  | Valid | `Valid`, `Expiring Soon`, `Expired` | Read-only, list view, list filter. |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Training Supervisor | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  | v |  |  | v | v | v |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [K9 Specialization](k9-specialization.md): via `specialization`

## Behaviour

- `validate()` requires `expiry_date >= certification_date`.
- `before_save()` sets `days_until_expiry` and `status`: `Expired` when the expiry is in the past, `Expiring Soon` at 30 days or fewer, otherwise `Valid`.
- `on_submit()` copies the latest certification status to the K9 Profile (`certification_status`). `events.certification.update_status` and `update_profile_status` are registered in `doc_events` as well.
- The daily job `check_certification_expiry` re-evaluates certifications expiring within 30 days and logs/emails notifications; the notification fixture `K9 Certification Expiring` fires 30 days before expiry.

## Validations and messages

| Message | Raised when |
|---|---|
| Expiry date cannot be before certification date | validate |

## Related pages

- [K9 Profile](k9-profile.md)
- [K9 Specialization](k9-specialization.md)
- [K9 Certification Status](../reports/k9-certification-status.md)
- [Reference index](README.md)
