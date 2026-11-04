---
title: K9 Vaccine Type
order: 410
---

Master list of vaccines (code, category, validity in months, reminder lead time). Seeded from the `k9_vaccine_type.json` fixture on install.

**Module:** K9 Health. **Kind:** tracks changes.

![K9 Vaccine Type list view](../images/k9-vaccine-type-01-list.png)

![K9 Vaccine Type form](../images/k9-vaccine-type-02-form.png)

## Naming

By field `vaccine_name`: the document name is the value of `vaccine_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Vaccine Name** | `vaccine_name` | Data | v |  |  | Unique, list view. |
| **Code** | `vaccine_code` | Data | v |  |  |  |
| **Category** | `category` | Select | v |  | `Core`, `Non-Core`, `Required by Law` | List view, list filter. |
| **Validity (Months)** | `validity_months` | Int | v | 12 |  |  |
| **Reminder Days Before** | `reminder_days_before` | Int |  | 30 |  |  |
| **Description** | `description` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Veterinarian | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v | v |

## Behaviour

- No controller logic. `validity_months` and `reminder_days_before` are required.

> **Unverified:** no DocType in the app has a Link field to `K9 Vaccine Type`. The `K9 Vaccination Due` notification fixture reads `K9 Profile.next_vaccination_due`, not this master.

## Related pages

- [Health and vet records workflow](../workflows/health-welfare-and-veterinary-records.md)
- [Reference index](README.md)
