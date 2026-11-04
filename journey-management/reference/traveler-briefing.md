---
title: Traveler Briefing
order: 240
---

A **Traveler Briefing** is a reusable piece of briefing content (security, health, cultural, legal or emergency-procedure guidance) for a country and risk level. It is delivered to travellers through a [Briefing Assignment](./briefing-assignment.md).

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes |  |
| Country | `country` | Link | No | Link to Country. |
| Risk Level | `risk_level` | Select | No | Options: All, Low, Moderate, Medium, High, Extreme. |
| Topic | `topic` | Select | No | Options: General, Security, Health, Cultural, Legal, Emergency Procedures. |
| Content | `content` | Text Editor | No |  |
| Attachment | `attachment` | Attach | No |  |

## Naming and document type

Autoname `field:title`. Title field: `title`. Not submittable.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Journey Security Officer | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- No controller logic. Content is plain rich text; an optional file can be attached.

## Related pages

- [Reference index](./README.md)
- [Briefings](../workflows/briefings.md)
