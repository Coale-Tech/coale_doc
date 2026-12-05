---
title: Hotel Settings
order: 130
---

Hotel Settings is the single configuration record for the hotel side of Hoteli: the default company and accounts used on invoices, the warehouses that supply material requests, front desk shift rules, extra-person pricing, key cards, day check-ins, automatic stay extension, the Daily Operations Report e-mail and the M-Pesa expiry rule. It is a Single DocType, so there is one record and no list view. Open it in Desk at **Hotel > Settings > Hotel Settings**, or in the Hotel web app under **Settings** (the tabs General, Front Desk, Stays & Pricing and Housekeeping edit the same record; see [Hotel settings](../getting-started/hotel-settings.md) for a field-by-field guide to what each setting changes). Restaurant behaviour is configured separately in [Restaurant Settings](restaurant-settings.md), housekeeping scheduling in [Housekeeping Settings](housekeeping-settings.md).

![Hotel Settings form showing General Settings, Invoice Settings and Material Request Settings](../images/hotel-settings-01-form-top.png)

The form is one long page of sections; the sections further down are shown in [Hotel settings](../getting-started/hotel-settings.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **General Settings** *(section break)* | | | | |
| Default Company | `company` | Link | No | Link to **Company**. |
| Default Customer Group | `default_customer_group` | Link | No | Link to **Customer Group**. No server code in this release reads this value; it is stored with the settings. |
| Default Territory | `default_territory` | Link | No | Link to **Territory**. No server code in this release reads this value; it is stored with the settings. |
| Default Currency | `default_currency` | Link | No | Link to **Currency**. |
| Default Price List | `default_price_list` | Link | No | Link to **Price List**. No server code in this release reads this value; it is stored with the settings. |
| Petty Cash Replenishment Threshold | `petty_cash_replenishment_threshold` | Currency | No | Petty cash replenishment requests are rejected while the petty cash balance is at or above this amount. Default `5000`. |
| **Invoice Settings** *(section break)* | | | | |
| Default Room Booking Item | `default_room_booking_item` | Link | No | Default item to use for room bookings on invoices. Will be auto-created if not set. Link to **Item**. |
| Auto Create Invoice Items | `auto_create_invoice_items` | Check | No | Automatically create missing items (Room Types) when generating invoices. Default `1`. |
| Default Income Account | `default_income_account` | Link | No | Default income account for room bookings. Link to **Account**. |
| **Material Request Settings** *(section break)* | | | | |
| Main Store Warehouse | `main_store_warehouse` | Link | No | Primary warehouse for inventory sourcing. Link to **Warehouse**. |
| Kitchen Warehouse | `kitchen_warehouse` | Link | No | Target warehouse for kitchen/BOM material requests. Link to **Warehouse**. |
| Housekeeping Warehouse | `housekeeping_warehouse` | Link | No | Source warehouse for housekeeping supply issues (linens, toiletries, cleaning supplies). Link to **Warehouse**. |
| Bar Warehouse | `bar_warehouse` | Link | No | Target warehouse for bar/beverage material requests. Link to **Warehouse**. |
| Events Warehouse | `events_warehouse` | Link | No | Target warehouse for event items material requests. Link to **Warehouse**. |
| Basement Warehouse | `basement_warehouse` | Link | No | Secondary trusted warehouse (e.g. for drinks/beverages). Used as a fallback valuation source after Main Store. Link to **Warehouse**. |
| Event Item Groups | `event_item_groups` | Small Text | No | Item Groups allowed for event items (one per line). E.g., Consumable, Beverage. Default `Consumable Beverage`. |
| **Additional Person Pricing** *(section break)* | | | | |
| Enable Additional Person Pricing | `enable_additional_person_pricing` | Check | No | Charge extra for guests beyond base occupancy. Default `0`. |
| Base Occupancy for Pricing | `base_occupancy_for_pricing` | Int | No | Number of persons included in base room rate (default 1). Default `1`. |
| Default Additional Adult Rate | `default_additional_adult_rate` | Currency | No | Default charge per extra adult per night. Default `500`. |
| Default Additional Child Rate | `default_additional_child_rate` | Currency | No | Default charge per extra child per night. Default `0`. |
| **Front Desk Shift Settings** *(section break)* | | | | |
| Max Cash Variance % | `max_cash_variance_percentage` | Percent | No | Cash variance above this percentage will be flagged for review. Default `2.0`. |
| Default Shift Duration (Hours) | `default_shift_duration_hours` | Int | No | Default shift duration in hours (for reference). Default `8`. No server code in this release reads this value; it is stored with the settings. |
| Require Shift for Check-in | `require_shift_for_checkin` | Check | No | Require an active front desk shift for check-in operations. Default `0`. |
| Allow Shift Overlap | `allow_shift_overlap` | Check | No | Allow multiple shifts to be open at the same time for handover. Default `1`. No server code in this release reads this value; it is stored with the settings. |
| **Housekeeping Settings** *(section break)* | | | | |
| Auto Create Housekeeping Tasks | `auto_create_housekeeping_tasks` | Check | No | Automatically create housekeeping tasks on checkout. Default `1`. No server code in this release reads this value; it is stored with the settings. |
| Default Housekeeping Priority | `default_housekeeping_priority` | Select | No | Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. No server code in this release reads this value; it is stored with the settings. |
| Checkout Room Status | `checkout_room_status` | Select | No | Room status after checkout. Options: `Available`, `Dirty`, `Maintenance`. Default `Dirty`. No server code in this release reads this value; it is stored with the settings. |
| **Notifications** *(section break)* | | | | |
| Variance Notification Email | `variance_notification_email` | Data | No | Email to notify when cash variance exceeds threshold. Format: Email. No server code in this release reads this value; it is stored with the settings. |
| Send Shift Report Email | `send_shift_report_email` | Check | No | Automatically email shift report on close. Default `0`. No server code in this release reads this value; it is stored with the settings. |
| **Daily Operations Report Email** *(section break)* | | | | |
| Send Daily Report Email | `send_daily_report_email` | Check | No | Automatically email the Daily Operations Report to recipients. Default `1`. |
| Daily Report Send Time | `daily_report_send_time` | Time | No | Time to send the daily report email (sends previous day's report). Default `04:00`. No server code in this release reads this value; it is stored with the settings. |
| Daily Report Recipients | `daily_report_recipients` | Table | No | Email addresses to receive the daily operations report. Rows of **Daily Report Recipient**. |
| **Room Maintenance** *(section break)* | | | | |
| Clear Stuck Rooms | `clear_stuck_rooms_html` | HTML | No |  |
| Room Status Info | `room_status_info` | HTML | No | Read-only. |
| **Meal Plan Settings** *(section break)* | | | | |
| Default Meal Plan | `default_meal_plan` | Select | No | Default meal plan for new reservations. Options: `Room Only`, `Bed & Breakfast`, `Half Board`, `Full Board`. Default `Room Only`. |
| **Key Card Settings** *(section break)* | | | | |
| Enable Key Card System | `enable_key_card_system` | Check | No | Enable electronic key card encoding for room access. Default `0`. |
| Hotel Card ID | `hotel_card_id` | Data | No | 8-character hotel identifier used for key card encoding (Digi lock protocol). Default `JJJJPAYL`. |
| Card Bridge URL | `card_bridge_url` | Data | No | URL of the local card bridge application for USB card reader communication. Default `http://127.0.0.1:5000`. |
| Card Expiry Time | `default_card_expiry_time` | Time | No | Time when key cards expire on departure date (checkout time). Default `12:00`. |
| **Day Check-In Settings** *(section break)* | | | | |
| Day Check-In Rate | `day_checkin_rate` | Currency | No | Flat rate charged for day check-ins (6 AM - 12 PM). Applies to all room types. If guest stays past noon, reservation reverts to normal room rate. Default `0`. |
| **Stay Extension Settings** *(section break)* | | | | |
| Enable Auto Extension | `enable_auto_extension` | Check | No | Automatically extend checked-in guests' stays daily if they haven't checked out. Default `1`. |
| Hotel Day Start Time | `hotel_day_start_time` | Time | No | Time when the hotel operational day starts (check-in becomes available). Default `06:00`. No server code in this release reads this value; it is stored with the settings. |
| Auto Extension Time | `auto_extension_time` | Time | No | Time of day when auto-extension runs for overdue reservations. Default `12:00`. |
| Extension Notification Roles | `extension_notification_roles` | Table MultiSelect | No | User roles to notify when auto-extensions occur. Rows of **Hotel Settings Role**. |
| **M-Pesa Payment Settings** *(section break)* | | | | |
| Enable M-Pesa Expiry Check | `enable_mpesa_expiry_check` | Check | No | When enabled, M-Pesa payments older than the configured days will be marked as expired. Default `1`. |
| M-Pesa Expiry Days | `mpesa_expiry_days` | Int | No | Number of days after which M-Pesa payments are considered expired. Default `3`. Shown when `enable_mpesa_expiry_check`. |

## Child table: Daily Report Recipients (`daily_report_recipients`, DocType Daily Report Recipient)

Each row is one e-mail address that receives the Daily Operations Report e-mail.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Email | `email` | Data | Yes | Format: Email. |

## Child table: Extension Notification Roles (`extension_notification_roles`, DocType Hotel Settings Role)

Each row is one role. Users who hold the role are notified when automatic stay extension extends reservations.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Role | `role` | Link | Yes | Link to **Role**. |

## Naming, structure and links

Module `hoteli`. Single DocType (one record, no list). Track changes is on (version history). Default sort `modified` DESC. Links to: **Account**, **Company**, **Currency**, **Customer Group**, **Item**, **Price List**, **Territory**, **Warehouse**.

`Daily Report Recipient`: Module `Hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Track changes is on (version history). Default sort `modified` DESC.

`Hotel Settings Role`: Module `Hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Track changes is on (version history). Default sort `modified` DESC. Links to: **Role**.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes |  |  |  |  |  |
| Hotel Reception | Yes |  |  |  |  |  |  |

## Controller behaviour

The controller has no validation: saving the settings only stores the values. It adds two whitelisted functions behind the **Room Maintenance** section of the form, which draws a **Check for Stuck Rooms** button and, once stuck rooms are found, a **Release Stuck Rooms** button:

- `get_stuck_rooms_count` lists every room whose status is Occupied or Partially Occupied but which has lost its reservation. A room counts as stuck when it has no reservation linked (reason `No reservation linked`), when the linked reservation does not exist (`Reservation not found`), when that reservation is Checked Out, Cancelled or No Show (`Reservation is <status>`), or when the reservation is Checked In but the room is not in its assigned rooms (`Not in reservation's assigned rooms`).
- `release_stuck_rooms` requires one of the front desk or manager roles (see [Roles and permissions](../getting-started/roles-and-permissions.md)); otherwise it raises *You need one of these roles to do this: ...*. For each stuck room it sets the status to Available and the housekeeping status to Dirty, clears the current guest, the reservation reference and the bed counters, and sets the check-out date to the current time. It then reports `Released <n> stuck room(s)`, followed by the room numbers, and `Errors: <n>` if any room could not be saved (each failure is written to the Error Log with the title `release_stuck_rooms`).

The **Room Status Info** block next to the button shows the current counts of Available, Occupied and Reserved rooms.

## Related pages

- [Hotel settings (getting started)](../getting-started/hotel-settings.md)
- [First-run checklist](../getting-started/first-run-checklist.md)
- [Restaurant Settings](restaurant-settings.md)
- [Housekeeping Settings](housekeeping-settings.md)
- [Hotel Room](hotel-room.md)
- [Key Card](key-card.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
