---
title: Period Type
order: 530
---

Period Type is a small master list of period categories (for example Month, Quarter, Year) that a Data Period refers to. Audit managers maintain it; the name you type is the record name.

**Module:** Mkaguzi. **Kind:** standard.

![Period Type list view with a sample record](../images/period-type-01-list.png)

![Period Type form, Details tab with sample data](../images/period-type-02-form.png)

## Naming

Named by the value of the `period_type_name` field.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Period Type Name** | `period_type_name` | Data | v |  |  | Unique name; becomes the record name. Unique. List view. |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  |
| Audit Manager | v | v | v |  |  |  |  |
| Auditor | v |  |  |  |  |  |  |

## Behaviour

- Naming: the record is named by Period Type Name, which is required and unique.
- The controller has no logic. The whitelisted helper `mkaguzi.mkaguzi.doctype.data_period.data_period.create_period_type(name, description='')` creates a Period Type when the caller has create permission; if the name exists it returns `Period Type already exists`, otherwise `Period Type created successfully`.

## Related pages

- [Reference index](README.md)
