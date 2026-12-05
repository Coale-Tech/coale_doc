---
title: Kenya County and Sub County
order: 110
---

**Kenya County** and **Kenya Sub County** hold the geography used on the Student form and on Education Settings. The 47 counties are seeded on install; Sub Counties are added by the school.

![Kenya County list with the 47 counties](../images/kenya-county-01-county-list.png)

![Kenya Sub County list](../images/kenya-county-02-sub-county-list.png)

## Fields

### Kenya County

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| County Code | `county_code` | Data | Yes | Unique. Becomes the document name. List column. |
| County Name | `county_name` | Data | Yes | List column. |
| Region | `region` | Select | | Coast, North Eastern, Eastern, Central, Rift Valley, Western, Nyanza or Nairobi. List column. |
| Capital Town | `capital_town` | Data | | |

### Kenya Sub County

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sub-County Name | `sub_county_name` | Data | Yes | List column. |
| County | `county` | Link → Kenya County | Yes | List column. |
| Constituency | `constituency` | Data | | |
| Ward | `ward` | Data | | |

## Naming and type

- **Kenya County** is named by **County Code** (`field:county_code`).
- **Kenya Sub County** has no naming rule of its own, so Frappe gives each record a generated name; use **Sub-County Name** and **County** to find it.
- Neither is submittable. Both track changes. Neither has controller code.
- Linked from: Student (`kenya_county`, `kenya_sub_county`) and Education Settings (`kenya_county`, `kenya_sub_county`).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share |
| All | Yes | | | | |

## Related

- [Learner identifiers and profiles](../workflows/learner-identifiers-and-profiles.md)
- [Education Settings](../getting-started/education-settings.md)
- [Fixtures and seed data](../administration/fixtures-and-seed-data.md)
