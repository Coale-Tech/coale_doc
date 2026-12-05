---
title: Hotel Guest
order: 90
---

A Hotel Guest is the person record behind every stay: identity (name, passport or ID number and image), contact details, preferences, VIP and blacklist flags and running totals of stays, nights and spend. Front desk staff create it from the Guests page of the Hotel web app or while making a reservation; every [Hotel Reservation](hotel-reservation.md) links to one guest, and check-in uses the guest's ID details. The guest is not an ERPNext Customer; the **Linked Customer** field only joins the two when the hotel wants invoices to go to an existing customer. How front desk uses guests day to day is described in [Guests](../workflows/guests.md).

![Hotel Guest form in Desk showing the personal details, passport image and address sections](../images/hotel-guest-01-form.png)

The form is one long page; the image shows its upper part. The remaining sections (Preferences & Requirements, Guest History) are in the field table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Guest Name | `guest_name` | Data | Yes | Read-only. |
| First Name | `first_name` | Data | Yes |  |
| Last Name | `last_name` | Data | Yes |  |
| Email | `email` | Data | Yes | Format: Email. Unique. |
| Phone | `phone` | Data | Yes | Format: Phone. Unique. |
| Date of Birth | `date_of_birth` | Date | No |  |
| Gender | `gender` | Select | No | Options: `Male`, `Female`, `Other`. |
| Nationality | `nationality` | Link | No | Link to **Country**. |
| Passport Number | `passport_number` | Data | Yes | Unique. |
| Passport Image | `passport_image` | Attach Image | Yes |  |
| ID Verified | `id_verified` | Check | No | Default `0`. Read-only. |
| ID Verified By | `id_verified_by` | Link | No | Link to **User**. Shown when `id_verified`. Read-only. |
| ID Verified On | `id_verified_on` | Datetime | No | Shown when `id_verified`. Read-only. |
| **Address Information** *(section break)* | | | | |
| Address Line 1 | `address_line_1` | Data | No |  |
| Address Line 2 | `address_line_2` | Data | No |  |
| City | `city` | Data | No |  |
| State/Province | `state` | Data | No |  |
| Country | `country` | Link | No | Link to **Country**. |
| Postal Code | `postal_code` | Data | No |  |
| Company | `company` | Data | No |  |
| Designation | `designation` | Data | No |  |
| Loyalty Program | `loyalty_program` | Data | No |  |
| Loyalty Number | `loyalty_number` | Data | No |  |
| **Preferences & Requirements** *(section break)* | | | | |
| Preferred Room Type | `preferred_room_type` | Link | No | Link to **Room Type**. |
| Special Requests | `special_requests` | Small Text | No |  |
| Dietary Restrictions | `dietary_restrictions` | Small Text | No |  |
| Accessibility Needs | `accessibility_needs` | Small Text | No |  |
| VIP Status | `vip_status` | Check | No | Default `0`. |
| Blacklist Status | `blacklist_status` | Check | No | Default `0`. |
| Blacklist Reason | `blacklist_reason` | Small Text | No |  |
| **Guest History** *(section break)* | | | | |
| Total Stays | `total_stays` | Int | No | Default `0`. Read-only. |
| Total Nights | `total_nights` | Int | No | Default `0`. Read-only. |
| Total Spent | `total_spent` | Currency | No | Default `0`. Read-only. |
| Last Visit Date | `last_visit_date` | Date | No |  |
| Preferred Payment Method | `preferred_payment_method` | Select | No | Options: `Cash`, `Credit Card`, `Debit Card`, `Bank Transfer`, `Mobile Payment`. |
| Credit Card Info (Last 4 digits) | `credit_card_info` | Small Text | No |  |
| Emergency Contact | `emergency_contact` | Small Text | No |  |
| Linked Customer | `linked_customer` | Link | No | Link to **Customer**. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash). Track changes is on (version history). Title field `guest_name`. Default sort `modified` DESC. Links to: **Country**, **Customer**, **Room Type**, **User**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`hotel_guest.py` runs these steps every time a guest is saved (`validate`, then `before_save`):

1. **Guest Name is built for you.** `guest_name` is always `First Name` + a space + `Last Name`, trimmed. Typing it by hand has no effect; it is overwritten on save.
2. **Required fields.** Besides the fields marked required in the form, the server refuses a guest without a first name, last name, email, phone, passport number or passport image. Messages: `First Name is required`, `Last Name is required`, `Email is required`, `Phone is required`, `Passport Number is required`, `Passport Image is required`. A badly formed address gives `Invalid email address format`.
3. **Phone, email and passport number must be unique** across guests: `Phone number <value> already exists for another guest`, `Email <value> already exists for another guest`, `Passport number <value> already exists for another guest`. Use the existing guest instead of creating a second one.
4. **Totals default to zero.** `total_stays`, `total_nights` and `total_spent` are set to 0 when empty.

`update_guest_stats()` recomputes **Total Stays**, **Total Nights**, **Total Spent** and **Last Visit Date** from the guest's reservations. It is called at check-out (the room release in [Hotel Reservation](hotel-reservation.md) calls it, and a failure there never blocks the check-out). `get_guest_history()` returns the same figures plus the list of reservations; the Guests page uses it for the Stay History panel.

**ID verification.** The **ID Verified**, **ID Verified By** and **ID Verified On** fields are read-only in the form. They are written by the `verify_guest_id` API when front desk presses **Mark ID verified** on the check-in page, and only for users with a front desk role (Front Desk, Front Desk User, Hotel Reception or Hotel Manager).

**Blacklist.** Ticking **Blacklist Status** (with a reason) blocks new reservations, confirmation and check-in for that guest: `Guest <name> is blacklisted: <reason>` (or `no reason recorded`). See [Hotel Reservation](hotel-reservation.md).

There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Guests](../workflows/guests.md): searching, adding, editing and verifying guests.
- [Reservations](../workflows/reservations.md) and [Check-in](../workflows/check-in.md): where the guest record is used.
- [Hotel Reservation](hotel-reservation.md), [Room Type](room-type.md) (preferred room type).
