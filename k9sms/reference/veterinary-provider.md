---
title: Veterinary Provider
order: 440
---

Directory of veterinary clinics, hospitals, mobile vets and specialists used in medical records and medical leave.

**Module:** K9 Health. **Kind:** tracks changes.

![Veterinary Provider list view](../images/veterinary-provider-01-list.png)

![Veterinary Provider form](../images/veterinary-provider-02-form.png)

## Naming

By field `provider_name`: the document name is the value of `provider_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Provider Name** | `provider_name` | Data | v |  |  | Unique, list view. |
| **Provider Type** | `provider_type` | Select | v |  | `Veterinary Clinic`, `Animal Hospital`, `Emergency Vet`, `Mobile Vet`, `Specialist` | List view, list filter. |
| **License Number** | `license_number` | Data |  |  |  |  |
| **Approved Provider** | `is_approved` | Check |  | 1 |  |  |
| **24/7 Emergency Services** | `is_emergency` | Check |  |  |  |  |

### Contact Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Address** | `address` | Small Text |  |  |  |  |
| **Phone** | `phone` | Data |  |  | `Phone` |  |
| **Emergency Phone** | `emergency_phone` | Data |  |  | `Phone` |  |
| **Email** | `email` | Data |  |  | `Email` |  |
| **GPS Location** | `geolocation` | Geolocation |  |  |  |  |

### Services

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Specialties** | `specialties` | Small Text |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Veterinarian | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v | v |

## Behaviour

- No controller logic. Named by `provider_name`.

## Related pages

- [K9 Medical Record](k9-medical-record.md)
- [K9 Medical Leave](k9-medical-leave.md)
- [Reference index](README.md)
