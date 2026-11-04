---
title: Approved Vendor
order: 50
---

An **Approved Vendor** is a vetted accommodation, transport, security or medical supplier. Accommodation rows on a Journey Plan are matched to vendors by provider name in the [Vendor Performance](../reports/vendor-performance.md) report.

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vendor Name | `vendor_name` | Data | Yes | Shown in list view. |
| Vendor Type | `vendor_type` | Select | Yes | Options: Accommodation, Transport, Security, Medical, Other. Shown in list view. |
| Country | `country` | Link | No | Link to Country. |
| City | `city` | Data | No |  |
| Contact Number | `contact_number` | Data | No |  |
| Email | `email` | Data | No |  |
| Website | `website` | Data | No |  |

### Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Address | `address` | Small Text | No |  |
| Rating | `rating` | Select | No | Options: Excellent, Good, Satisfactory, Poor; the first (empty) option is blank. |
| Vetted Date | `vetted_date` | Date | No |  |
| Notes | `notes` | Text Editor | No |  |
| Active | `active` | Check | No | Default: `1`. Shown in list view. |

## Naming and document type

Autoname `field:vendor_name`. Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | Yes | Yes |
| TRM Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Security Officer | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- No controller logic. `active` is on by default and the [Vendor Performance](../reports/vendor-performance.md) report lists only active vendors.

## Related pages

- [Reference index](./README.md)
- [Vendor Performance](../reports/vendor-performance.md)
