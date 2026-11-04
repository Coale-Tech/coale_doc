---
title: Traveler Profile
order: 270
---

A **Traveler Profile** extends a Contact (linked to a Customer) with the data that travel risk management needs: threat profile, risk score modifier, passport, medical, language, emergency contact and insurance information. The threat profile and modifier feed the traveller score of every Journey Plan that includes the person.

## Screenshots

![Traveler Profile form](../images/traveler-profile-01-form.png)

![Traveler Profile form part 2](../images/traveler-profile-02-form-part-2.png)

![Traveler Profile list](../images/traveler-profile-03-list.png)

## Field reference

### Personal Information

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contact | `contact` | Link | Yes | Link to Contact. Shown in list view. |
| Customer | `customer` | Link | Yes | Link to Customer. Shown in list view. |
| Full Name | `full_name` | Data | Yes | Fetched from `contact.full_name`. Shown in list view. |
| Date of Birth | `date_of_birth` | Date | No |  |
| Nationality | `nationality` | Link | No | Link to Country. |
| Blood Group | `blood_group` | Select | No | Options: A+, A-, B+, B-, O+, O-, AB+, AB-; the first (empty) option is blank. |
| Active | `active` | Check | No | Default: `1`. |

### Travel Documents

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Passport Number | `passport_number` | Password | No | Password-type field (encrypted). |
| Passport Expiry | `passport_expiry` | Date | No |  |

### Risk Profile

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Threat Profile | `threat_profile` | Select | Yes | Options: Standard, Elevated, High-Profile, VIP. Default: `Standard`. Shown in list view. |
| Travel Experience Level | `travel_experience_level` | Select | No | Options: Low, Moderate, High. |
| Risk Score Modifier | `risk_score_modifier` | Float | No | Added to the threat-profile base score (positive or negative). Default: `0`. |
| Known Threats | `known_threats` | Text Editor | No |  |

### Medical Information

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Medical Conditions | `medical_conditions` | Small Text | No |  |
| Allergies | `allergies` | Small Text | No |  |

### Languages

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Languages Spoken | `languages_spoken` | Table | No | Table of [Traveler Language](./traveler-language.md). |

### Emergency Contacts

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Emergency Contacts | `emergency_contacts` | Table | No | Table of [Traveler Emergency Contact](./traveler-emergency-contact.md). |

### Insurance

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Travel Insurance Provider | `travel_insurance_provider` | Data | No |  |
| Travel Insurance Policy | `travel_insurance_policy` | Data | No |  |
| Insurance Emergency Number | `insurance_emergency_number` | Data | No |  |

## Naming and document type

Autoname `field:full_name` (the document name equals Full Name). Title field: `full_name`. Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | Yes | Yes |
| TRM Manager | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Security Officer | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Passport expiry.** `validate` shows an orange message `Passport for <full name> has expired on <date>` when `passport_expiry` is in the past; it does not block saving.
- **Base risk score.** `get_base_risk_score()` returns `Standard` 10, `Elevated` 30, `High-Profile` 50, `VIP` 70 (unknown values 10) plus `risk_score_modifier`. The same table is applied by `calculate_traveler_risk_score` during risk assessment.
- `passport_number` is a **Password** field: it is stored encrypted and masked in the UI.

## Related pages

- [Reference index](./README.md)
- [Traveler Exposure](../reports/traveler-exposure.md)
- [Risk scoring algorithm](../developer/risk-scoring.md)
