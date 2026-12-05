---
title: Hotel Amenity
order: 70
---

A Hotel Amenity is a facility or comfort the hotel offers: free Wi-Fi, a pool, same-day laundry pressing. It records the amenity type, whether it is free or paid, its price, hours, restrictions and a feature list. Amenities are listed on the Hotel Amenities page of the web app; unlike a [Hotel Service](hotel-service.md) they are descriptive and are not posted to folios by themselves. See [Services and amenities](../workflows/services-and-amenities.md).

![Hotel Amenity form in Desk for a free Wi-Fi amenity](../images/hotel-amenity-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Amenity Name | `amenity_name` | Data | Yes | Unique. |
| Amenity Type | `amenity_type` | Select | Yes | Options: `Room`, `Hotel`, `Dining`, `Recreation`, `Business`, `Other`. |
| Is Free | `is_free` | Check | No | Default `1`. |
| Charge Amount | `charge_amount` | Currency | No | Currency from `currency`. Shown when `eval:!doc.is_free`. |
| Currency | `currency` | Link | No | Link to **Currency**. |
| Description | `description` | Small Text | No |  |
| Usage Instructions | `usage_instructions` | Small Text | No |  |
| Availability Hours | `availability_hours` | Data | No |  |
| Restrictions | `restrictions` | Small Text | No |  |
| Features | `features` | JSON | No |  |

## Naming, structure and links

Module `hoteli`. Naming: `field:amenity_name`. Title field `amenity_name`. Default sort `modified` DESC. Links to: **Currency**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes |  |  |  |  |  |  |  |  |

## Controller behaviour

`hotel_amenity.py` has one hook, `before_validate`: the web app sends the **Features** checklist as a list, and because the field is a JSON field it is converted to a JSON string first. The **Charge Amount** field is hidden while **Is Free** is ticked. There are no other validations and no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Services and amenities](../workflows/services-and-amenities.md).
- [Hotel Service](hotel-service.md).
