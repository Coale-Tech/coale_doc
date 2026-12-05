---
title: Hotel Service
order: 120
---

A Hotel Service is something the hotel sells to guests on top of the room: an airport transfer, a spa treatment, a business-centre session. The record holds the service type, base price, duration, capacity, how far ahead it must be booked, terms and a feature checklist. It is a catalogue entry used by the Hotel Services page of the web app; charges are posted to a stay through the Add charge dialog described in [Services and amenities](../workflows/services-and-amenities.md).

![Hotel Service form in Desk for an airport transfer service](../images/hotel-service-01-form.png)

The image shows the form down to the Terms section; the Features field and the rest are in the table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Service Name | `service_name` | Data | Yes | Unique. |
| Service Type | `service_type` | Select | Yes | Options: `Room Service`, `Concierge`, `Transportation`, `Spa & Wellness`, `Dining`, `Entertainment`, `Business`, `Other`. |
| Is Active | `is_active` | Check | No | Default `1`. |
| Base Price | `base_price` | Currency | No | Currency from `currency`. |
| Currency | `currency` | Link | No | Link to **Currency**. |
| Description | `description` | Small Text | No |  |
| **Availability** *(section break)* | | | | |
| Duration (minutes) | `duration_minutes` | Int | No |  |
| Available Hours | `available_hours` | Data | No |  |
| Max Capacity | `max_capacity` | Int | No |  |
| Requires Booking | `requires_booking` | Check | No | Default `0`. |
| Advance Booking (hours) | `advance_booking_hours` | Int | No | Shown when `requires_booking`. |
| **Terms** *(section break)* | | | | |
| Requirements | `requirements` | Small Text | No |  |
| Restrictions | `restrictions` | Small Text | No |  |
| Inclusions | `inclusions` | Small Text | No |  |
| Additional Charges | `additional_charges` | Small Text | No |  |
| Features | `features` | JSON | No |  |

## Naming, structure and links

Module `hoteli`. Naming: `field:service_name`. Title field `service_name`. Default sort `modified` DESC. Links to: **Currency**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes |  |  |  |  |  |  |  |  |

## Controller behaviour

`hotel_service.py` has one hook, `before_validate`: the Hotel web app sends the **Features** checklist as a list, and the field is a JSON field that accepts only text or an object, so the list is converted to a JSON string before validation. Nothing else is checked beyond the required fields (**Service Name** and **Service Type**), and the service name is the record name. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Services and amenities](../workflows/services-and-amenities.md).
- [Hotel Amenity](hotel-amenity.md), [Hotel Reservation](hotel-reservation.md) (Additional Charges table).
