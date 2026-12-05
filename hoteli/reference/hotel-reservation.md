---
title: Hotel Reservation
order: 100
---

A Hotel Reservation is the booking and the stay in one record. It starts as a **Draft**, becomes **Check In Arrival** when confirmed, **Checked In** when the guest is given rooms, and **Checked Out** when the folio is settled; it can also end as **Cancelled** or **No Show**. It holds the dates, the rooms and their rates, the meal plan, the guest counts, the advance payments, the invoices raised for the stay and the check-in and check-out details. Billing is done with standard Sales Invoices that the reservation links to, so the reservation shows the amounts but does not replace the invoices. The step-by-step use is in [Reservations](../workflows/reservations.md), [Check-in](../workflows/check-in.md), [Stay extensions and room changes](../workflows/stay-extensions-and-room-changes.md) and [Check-out and folio invoicing](../workflows/check-out-and-folio-invoicing.md).

![Hotel Reservation form in Desk showing guest, dates, status and reservation rooms](../images/hotel-reservation-01-form.png)

The image shows the upper part of the form (it also carries the `Key Card` connection badge). Further sections, covering booking source, payment, check-in and check-out details and the invoice and charge tables, follow in the field table.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Customer | `customer` | Link | No | Link to **Customer**. |
| Guest | `guest` | Link | No | Link to **Hotel Guest**. |
| Guest Name | `guest_name` | Data | Yes | Fetched from `guest.guest_name`. Read-only. |
| Check In Type | `check_in_type` | Select | Yes | Options: `Individual`, `Corporate`. Default `Individual`. |
| Corporate Customer | `corporate_customer` | Link | No | Link to **Customer**. Shown when `eval:doc.check_in_type == 'Corporate'`. |
| Phone | `phone` | Data | No | Format: Phone. |
| Guest ID | `guest_id` | Data | No |  |
| Email | `email` | Data | No | Format: Email. |
| Arrival Date | `arrival_date` | Date | Yes |  |
| Departure Date | `departure_date` | Date | Yes |  |
| Nights | `nights` | Int | No | Read-only. |
| Status | `status` | Select | Yes | Options: `Draft`, `Check In Arrival`, `Checked In`, `Checked Out`, `Cancelled`, `No Show`. Default `Draft`. Read-only. |
| Cancellation Reason | `cancellation_reason` | Small Text | No | Shown when `eval:doc.status == 'Cancelled'`. |
| **Room Details** *(section break)* | | | | |
| Reservation Rooms | `reservation_rooms` | Table | Yes | Rows of **Reservation Room**. |
| **Guest Details** *(section break)* | | | | |
| Adults | `adults` | Int | No | Default `1`. |
| Children | `children` | Int | No | Default `0`. |
| Infants | `infants` | Int | No | Default `0`. |
| Special Requests | `special_requests` | Small Text | No |  |
| Dietary Restrictions | `dietary_restrictions` | Small Text | No |  |
| Meal Plan | `meal_plan` | Select | No | Meal plan included with the reservation. Options: `Room Only`, `Bed & Breakfast`, `Half Board`, `Full Board`. Default `Room Only`. |
| Meal Plan Notes | `meal_plan_notes` | Small Text | No | Special meal preferences or dietary notes for kitchen. Shown when `eval:doc.meal_plan && doc.meal_plan !== 'Room Only'`. |
| Accessibility Needs | `accessibility_needs` | Small Text | No |  |
| **Booking Information** *(section break)* | | | | |
| Booking Source | `booking_source` | Select | No | Options: `Direct`, `Online Travel Agency`, `Travel Agent`, `Corporate`, `Walk-in`, `Phone`. |
| Booking Reference | `booking_reference` | Data | No |  |
| Travel Agent | `travel_agent` | Link | No | Link to **Supplier**. |
| Guaranteed | `guaranteed` | Check | No | Default `0`. |
| Guarantee Type | `guarantee_type` | Select | No | Options: `Credit Card`, `Cash Deposit`, `Corporate Guarantee`, `Travel Agent`. |
| Credit Card Info | `credit_card_info` | Small Text | No |  |
| **Check-in/Check-out** *(section break)* | | | | |
| Estimated Arrival Time | `estimated_arrival_time` | Time | No |  |
| Actual Arrival Time | `actual_arrival_time` | Datetime | No |  |
| Assigned Rooms | `assigned_rooms` | Small Text | No |  |
| Estimated Departure Time | `estimated_departure_time` | Time | No |  |
| Actual Departure Time | `actual_departure_time` | Datetime | No |  |
| Checkout Remarks | `checkout_remarks` | Small Text | No |  |
| Guest Signature | `signature` | Signature | No | Shown when `eval:doc.status=='Checked Out'`. |
| **Billing Information** *(section break)* | | | | |
| Total Rooms | `total_rooms` | Int | No | Read-only. |
| Total Guests | `total_guests` | Int | No | Read-only. |
| Room Rate | `room_rate` | Currency | No |  |
| Subtotal | `subtotal` | Currency | No | Read-only. |
| Taxes | `taxes` | Currency | No | Read-only. |
| Additional Person Charges | `additional_person_charges` | Currency | No | Total additional charges for extra guests. Read-only. |
| Total Amount | `total_amount` | Currency | No | Read-only. |
| **Payment Information** *(section break)* | | | | |
| Paid Amount | `paid_amount` | Currency | No | Read-only. |
| Outstanding Amount | `outstanding_amount` | Currency | No | Read-only. |
| Payment Status | `payment_status` | Select | No | Options: `Unpaid`, `Partially Paid`, `Paid`, `Refunded`. Default `Unpaid`. Read-only. |
| Sales Invoice | `sales_invoice` | Link | No | Link to **Sales Invoice**. Read-only. |
| Auto Extension Count | `auto_extension_count` | Int | No | Number of times this reservation has been automatically extended. Default `0`. Read-only. |
| Reservation Invoices | `reservation_invoices` | Table | No | All invoices linked to this reservation. Rows of **Reservation Invoice**. |
| Total Advance Amount | `total_advance_amount` | Currency | No | Read-only. |
| Advance Payment Entries | `advance_payment_entries` | Text | No | Read-only. Hidden. |
| Deposit Amount | `deposit_amount` | Currency | No |  |
| Deposit Date | `deposit_date` | Date | No |  |
| Deposit Refundable | `deposit_refundable` | Check | No | Default `1`. |
| **Additional Charges** *(section break)* | | | | |
| Additional Charges | `additional_charges` | Table | No | Laundry, room service and other additional charges. Rows of **Reservation Additional Charge**. |
| **Check-in Details** *(section break)* | | | | |
| Day Check-In | `is_day_checkin` | Check | No | Subsidised flat rate for guests checking in between 6 AM and 12 PM for a short refresh stay. Default `0`. |
| Check-in Notes | `checkin_notes` | Small Text | No | Notes recorded during check-in. |
| **Check-out Details** *(section break)* | | | | |
| Room Condition at Checkout | `room_condition` | Select | No | Options: `Good`, `Minor Damage`, `Major Damage`, `Needs Repair`. Shown when `eval:doc.status=='Checked Out'`. |
| Keys Returned | `keys_returned` | Check | No | Default `0`. Shown when `eval:doc.status=='Checked Out'`. |

## Child table: Reservation Rooms (`reservation_rooms`, DocType Reservation Room)

Each row is one room type booked for the stay, with its quantity, adults and children, optional rate plan, rate per night and, for per-bed room types, the beds selected. At check-in the rows are matched in order to the rooms the clerk assigns.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Room Type | `room_type` | Link | Yes | Link to **Room Type**. |
| Room Number | `room` | Link | No | Assign a specific room to this reservation. Link to **Hotel Room**. |
| Quantity | `quantity` | Int | Yes | Default `1`. |
| Rate Plan | `rate_plan` | Link | No | Optional: Select a rate plan to override room type rates. Link to **Room Rate Plan**. |
| Rate per Night | `rate` | Currency | No | Rate based on meal plan, rate plan, or room type default. |
| Adults | `adults` | Int | No | Number of adults in this room. Default `1`. |
| Children | `children` | Int | No | Number of children in this room. Default `0`. |
| Additional Person Charges | `additional_person_charges` | Currency | No | Calculated extra charges for additional guests. Read-only. |
| **Bed Selection** *(section break)* | | | | |
| Beds Selected | `beds_selected` | Int | No | Number of beds booked in this room (for per-bed pricing). Default `1`. |
| Persons Per Bed | `persons_per_bed` | Int | No | Number of persons sharing each bed (for calculating additional person charges). Default `1`. |
| Bed Rate Total | `bed_rate_total` | Currency | No | Total rate calculated from per-bed pricing. Read-only. |

## Child table: Reservation Invoices (`reservation_invoices`, DocType Reservation Invoice)

Each row links one Sales Invoice to the stay. `Primary` is the room invoice created at check-in; `Supplementary` rows are invoices raised later for extra charges, extra guests, extended nights and restaurant bills; `Credit Note` rows record reversals.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sales Invoice | `invoice` | Link | Yes | Link to **Sales Invoice**. |
| Invoice Type | `invoice_type` | Select | Yes | Options: `Primary`, `Supplementary`, `Credit Note`. |
| Created Date | `created_date` | Date | Yes |  |

## Child table: Additional Charges (`additional_charges`, DocType Reservation Additional Charge)

Each row is one extra charge posted to the room (laundry or another service) with quantity, rate and date. A row is `Invoiced` once a Sales Invoice has been created for it, and then carries the invoice number.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Charge Type | `charge_type` | Select | Yes | Options: `Laundry`, `Service`. |
| Service Name | `service_name` | Data | Yes | Display name for the service (e.g., Laundry Services). |
| Item Code | `item_code` | Link | No | Actual item code from inventory. Link to **Item**. |
| Item Name | `item_name` | Data | No | Fetched from `item_code.item_name`. Read-only. |
| Quantity | `quantity` | Float | Yes | Default `1`. |
| Rate | `rate` | Currency | Yes |  |
| Amount | `amount` | Currency | No | Read-only. |
| Service Date | `service_date` | Date | No | Default `Today`. |
| Notes | `notes` | Small Text | No |  |
| Invoice | `invoice` | Link | No | Link to **Sales Invoice**. Read-only. |
| Invoiced | `invoiced` | Check | No | Default `0`. Read-only. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash). Track changes is on (version history). Title field `guest_name`. Default sort `modified` DESC. Links to: **Customer**, **Hotel Guest**, **Sales Invoice**, **Supplier**.

`Reservation Room`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC. Links to: **Hotel Room**, **Room Rate Plan**, **Room Type**.

`Reservation Invoice`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC. Links to: **Sales Invoice**.

`Reservation Additional Charge`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC. Links to: **Item**, **Sales Invoice**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`hotel_reservation.py` is the heart of the front desk process.

**On every save (`validate`)**

1. **Status cannot be edited by hand.** `Status can only change by confirming, checking in, checking out, cancelling or marking no show.` The transitions below set the status themselves.
2. **Dates.** `Departure date must be after arrival date`. For a draft or confirmed stay, `Arrival date cannot be in the past` (the confirm step lifts this check so a booking made for yesterday can still be confirmed). `nights` is set to the number of days between arrival and departure.
3. **Occupancy.** For each room row the adults plus children must not exceed the Room Type's **Max Occupancy**: `Room type '<type>': Total guests (<n>) exceeds maximum occupancy (<max>)` (title *Occupancy Limit Exceeded*).
4. **Meal plan is locked after check-in.** `Cannot change meal plan from '<old>' to '<new>' after check-in. Meal plan is locked once checked in.` (title *Meal Plan Locked*).
5. **Rates.** Each room row's rate is taken, in this order: per-bed pricing (beds selected multiplied by the Room Type's meal-plan rate) if the Room Type has it; the row's [Room Rate Plan](room-rate-plan.md) if it is active and today is inside its validity window; the [Room Type](room-type.md) rate for the meal plan; finally the room-only rate. Day check-ins keep their flat rate. A new reservation without a meal plan gets the **Default Meal Plan** from [Hotel Settings](hotel-settings.md) (`Room Only` if none).
6. **Extra guests.** When **Enable Additional Person Pricing** is on in Hotel Settings, adults above the base occupancy and every child are charged at the rate-plan, room-type or settings rate, multiplied by rooms and nights. The amount is stored per row and as **Additional Person Charges**.
7. **Totals.** `subtotal` is the sum of rate x quantity x nights per row (a room change splits a row into two segments whose quantities add up to the nights). `total_amount` is the subtotal plus extra-person charges; rates already include tax, so `taxes` stays 0. `outstanding_amount` is the total minus paid and advance amounts, and `payment_status` becomes `Paid`, `Partially Paid` or `Unpaid`.
8. **Guest details are copied** from the Hotel Guest: guest name always, and phone, email and special requests when empty.

**Before a reservation is first saved**, a blacklisted guest is refused: `Guest <name> is blacklisted: <reason>`.

**Status transitions**

| Action | From | To | Rules and messages |
|---|---|---|---|
| Confirm | Draft | Check In Arrival | `Only draft reservations can be confirmed`. A room type with no rooms gives the alert `No rooms are configured for room type <type>; room assignment will need to be done manually.` Blacklisted guests are refused. |
| Check in | Check In Arrival | Checked In | Needs an open front desk shift when **Require Shift for Check-in** is on: `An active front desk shift is required to check in guests. Please open a shift first.` `Only reservations with Check In Arrival status can be checked in`. `Cannot check in more than 1 day before arrival date` (late arrivals are allowed). `Select the rooms to check the guest into`. Rooms must be ready: `Room <n> is dirty. Clean it or pick a ready room.` and `Room <n> is <status> and cannot be assigned.` On success the primary invoice is created as a draft; if it cannot be created the whole check-in is rolled back with `Invoice creation failed, so the check-in was not completed. Fix the invoice problem and try again.` |
| Check out | Checked In | Checked Out | Needs an open shift when required (`...to check out guests...`). `Only checked-in guests can be checked out`. Invoices must be submitted and settled (see below). Rooms are released and set to Dirty, a housekeeping checkout task is created when [Housekeeping Settings](housekeeping-settings.md) says so, and the guest's statistics are refreshed. |
| Cancel | any except Checked Out and Cancelled | Cancelled | `Cannot cancel <status> reservation`. Rooms the stay holds are released (reserved rooms become Available; occupied rooms are checked out). The cancellation reason is stored. |
| Mark no show | Check In Arrival | No Show | `Only reservations with Check In Arrival status can be marked as no show`; `Cannot mark as no show before arrival date`. Rooms are released. |

**Check-out billing rules** (`reservation_billing.validate_invoices_for_checkout`): if the stay has no primary invoice, one is created. Every non-corporate invoice must be submitted (`Invoice <n> must be submitted before checkout (only corporate invoices can remain draft)`). Advance payments are then allocated to the submitted invoices; any amount left over is flagged for refund approval (`Excess advance payment of <amount> has been flagged for refund approval.`, see [Advance refund approval](advance-refund-approval.md)). If advances do not cover the balance, `Invoice <n> has outstanding amount of <amount>. Please process payment before checkout.` Corporate-group invoices may stay draft or unpaid.

**Permissions beyond roles.** If the user has Territory user permissions, reservation lists and rows are limited to customers in those territories (customers with no territory remain visible unless strict user permissions are on). Users with no territory permissions are unrestricted. `hooks.py` registers this through `permission_query_conditions` and `has_permission` for Hotel Reservation; there are no `doc_events` for it.

## Related pages

- [Reservations](../workflows/reservations.md), [Check-in](../workflows/check-in.md), [Stay extensions and room changes](../workflows/stay-extensions-and-room-changes.md), [Check-out and folio invoicing](../workflows/check-out-and-folio-invoicing.md).
- [Hotel Guest](hotel-guest.md), [Hotel Room](hotel-room.md), [Room Type](room-type.md), [Room Rate Plan](room-rate-plan.md), [Key Card](key-card.md), [Hotel Settings](hotel-settings.md), [Advance refund approval](advance-refund-approval.md).
