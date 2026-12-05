---
title: Event Booking
order: 60
---

An Event Booking is a customer's booking of one or more [Banquet Halls](banquet-hall.md) for one or more days, priced per person. It carries the event days, the internal cost items, the commission agreement and the link to the Sales Invoice. A booking starts as a Draft, becomes Confirmed when you submit it, and is Closed after every event day is completed. The full process is in [Events and banquets](../workflows/events-and-banquets.md); refunds after a cancellation go through an [Advance Refund Approval](advance-refund-approval.md).

![Event Booking form for a three-day leadership retreat showing customer, hall, rate per person, event days table and totals](../images/event-booking-02-form.png)

![Event Booking list showing event name, status and ID for the sample bookings](../images/event-booking-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | No | Options: `EVENT-.YYYY.-.#####`. Default `EVENT-.YYYY.-.#####`. |
| Event Name | `event_name` | Data | Yes |  |
| Event Type | `event_type` | Data | Yes |  |
| Customer | `customer` | Link | Yes | Link to **Customer**. |
| Customer Name | `customer_name` | Data | No | Fetched from `customer.customer_name`. Read-only. |
| Contact Person | `contact_person` | Data | Yes |  |
| Contact Number | `contact_number` | Data | Yes |  |
| Contact Email | `contact_email` | Data | No |  |
| Status | `status` | Select | Yes | Options: `Draft`, `Confirmed`, `Preparation`, `In Progress`, `Closed`, `Cancelled`. Default `Draft`. |
| Banquet Hall | `banquet_hall` | Link | Yes | Link to **Banquet Hall**. |
| Hall Name | `banquet_hall_name` | Data | No | Fetched from `banquet_hall.hall_name`. Read-only. |
| Rate Per Person | `rate_per_person` | Currency | Yes | Fixed rate charged per person (inclusive of venue and all services). |
| Total Expected Guests | `total_expected_guests` | Int | No | Sum of expected guests across all event days. Read-only. |
| Total Actual Guests | `total_actual_guests` | Int | No | Sum of actual guests from completed days. Read-only. |
| Days Completed | `days_completed` | Int | No | Default `0`. Read-only. |
| Closure Date | `closure_date` | Date | No | Read-only. |
| Closed By | `closed_by` | Link | No | Link to **User**. Read-only. |
| **Event Days** *(section break)* | | | | |
| Event Days | `event_days` | Table | Yes | Rows of **Event Booking Day**. |
| **Event Items (Non-BOM)** *(section break)* | | | | |
| Event Items | `event_items` | Table | No | Rows of **Event Booking Item**. |
| **Pricing & Totals** *(section break)* | | | | |
| Discount (%) | `discount_percent` | Float | No | Discount percentage applied to total. |
| Tax Amount (Included) | `tax_amount` | Currency | No | Tax amount extracted from inclusive total. Read-only. |
| Total Amount (Tax Inclusive) | `total_amount` | Currency | Yes | Final amount including all taxes and charges. |
| Hall Cost | `hall_cost` | Currency | No | Additional hall rental cost (separate invoice item). |
| Grand Total | `grand_total` | Currency | No | Same as Total Amount (for frontend compatibility). Read-only. |
| Advance Amount | `advance_amount` | Currency | No |  |
| Balance Amount | `balance_amount` | Currency | No | Read-only. |
| **Event Details** *(section break)* | | | | |
| Event Description | `event_description` | Text | No |  |
| Special Requirements | `special_requirements` | Text | No |  |
| Cancellation Reason | `cancellation_reason` | Small Text | No | Reason provided when booking was cancelled. Read-only. |
| **Payment & Terms** *(section break)* | | | | |
| Payment Terms | `payment_terms` | Text | No |  |
| Payment Schedule | `payment_schedule` | Text | No |  |
| Cancellation Policy | `cancellation_policy` | Text | No |  |
| Refund Policy | `refund_policy` | Text | No |  |
| Contract Signed | `contract_signed` | Check | No | Default `0`. |
| Deposit Received | `deposit_received` | Check | No | Default `0`. |
| Final Payment Due | `final_payment_due` | Date | No |  |
| **Attachments** *(section break)* | | | | |
| Contract Attachment | `contract_attachment` | Attach | No |  |
| Floor Plan | `floor_plan` | Attach | No |  |
| Menu Card | `menu_card` | Attach | No |  |
| Other Attachments | `other_attachments` | Attach | No |  |
| **Commission** *(section break)* | | | | |
| Contact Person Entitled for Commission | `has_commission` | Check | No | Default `0`. |
| Commission Agent (Supplier) | `commission_agent` | Link | Conditional | Link to **Supplier**. Shown when `has_commission`. Required when `has_commission`. |
| Commission Type | `commission_type` | Select | No | Options: `Percentage`, `Fixed Amount`. Default `Percentage`. Shown when `has_commission`. |
| Commission Rate (%) | `commission_rate` | Float | No | Shown when `eval:doc.has_commission && doc.commission_type=='Percentage'`. |
| Commission Amount | `commission_amount` | Currency | No | Calculated from rate or enter fixed amount. Shown when `has_commission`. |
| Commission Status | `commission_status` | Select | No | Options: `Pending`, `Approved`, `Paid`. Shown when `has_commission`. |
| Commission Payment Entry | `commission_payment_entry` | Link | No | Link to **Payment Entry**. Shown when `has_commission`. Read-only. |
| Commission Notes | `commission_notes` | Small Text | No | Shown when `has_commission`. |
| **Accounting** *(section break)* | | | | |
| Sales Invoice | `sales_invoice` | Link | No | Link to **Sales Invoice**. Read-only. |

## Child table: Event Days (`event_days`, DocType Event Booking Day)

Each row is one day of the event: its date, hall, start and end time and number of guests. **Actual Guests** is entered when you complete the day, and **Day Amount** is calculated from the rate per person and the guests.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Day Number | `day_number` | Int | Yes |  |
| Event Date | `event_date` | Date | Yes |  |
| Banquet Hall | `banquet_hall` | Link | No | Link to **Banquet Hall**. |
| Hall Name | `hall_name` | Data | No | Fetched from `banquet_hall.hall_name`. Read-only. |
| **Time Schedule** *(section break)* | | | | |
| Start Time | `start_time` | Time | No |  |
| End Time | `end_time` | Time | No |  |
| Expected Guests | `expected_guests` | Int | Yes |  |
| Actual Guests | `actual_guests` | Int | No |  |
| Day Status | `day_status` | Select | No | Options: `Pending`, `Completed`. Default `Pending`. |
| **Amount** *(section break)* | | | | |
| Day Amount | `day_amount` | Currency | No | Read-only. |

## Child table: Event Items (`event_items`, DocType Event Booking Item)

Each row is an item (food, drink, décor) the event consumes. Rows are an internal cost record and are not billed to the customer; **Stock Issued** and **Stock Entry** show whether stock has been issued for the row.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item Code | `item_code` | Link | Yes | Link to **Item**. |
| Item Name | `item_name` | Data | No | Fetched from `item_code.item_name`. Read-only. |
| Item Category | `item_category` | Link | Yes | Link to **Item Group**. |
| UOM | `uom` | Link | No | Link to **UOM**. Fetched from `item_code.stock_uom`. Read-only. |
| **Quantity & Rate** *(section break)* | | | | |
| Quantity | `qty` | Float | Yes | Default `1`. |
| Rate | `rate` | Currency | Yes |  |
| Amount | `amount` | Currency | No | Read-only. |
| **Day & Stock Tracking** *(section break)* | | | | |
| Event Day | `event_day` | Int | No | Day number this item belongs to (0 = all days). |
| Stock Issued | `stock_issued` | Check | No | Whether stock has been issued for this item. Default `0`. Read-only. |
| Stock Entry | `stock_entry` | Link | No | Stock Entry created for this item. Link to **Stock Entry**. Read-only. |

## Naming, structure and links

Module `hoteli`. Naming: `naming_series:`. Submittable (Draft, Submitted, Cancelled). Track changes is on (version history). Title field `event_name`. Default sort `modified` DESC. Links to: **Banquet Hall**, **Customer**, **Payment Entry**, **Sales Invoice**, **Supplier**, **User**.

`Event Booking Day`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `day_number` ASC. Links to: **Banquet Hall**.

`Event Booking Item`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC. Links to: **Item**, **Item Group**, **Stock Entry**, **UOM**.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

**On save (validate):**

- Event days: `At least one event day is required`; `Row {n}: Event Date is required`; `Row {n}: Expected Guests must be greater than 0`; `Row {n}: Invalid time format`; `Row {n}: End time must be after start time`; `Row {n}: Expected guests ({guests}) exceed hall capacity ({capacity})`.
- Hall availability: each day is checked against the hall's [availability rules](banquet-hall.md): `Day {n}: Selected hall {hall} is not available - {reason}`.
- Totals: each day's amount is Rate Per Person × guests (Actual Guests when entered, otherwise Expected Guests). The **Discount (%)** is applied, then tax is taken from the tax settings (VAT, and the tourism levy when it is switched on). **Grand Total** is the total plus **Hall Cost** (plus tax when the rate is tax-exclusive) and **Balance Amount** is Grand Total minus **Advance Amount**.
- Payment: `Advance amount cannot exceed the grand total`.
- Commission: when **Contact Person Entitled for Commission** is ticked and no agent is set, a Supplier named after the contact person is created and set as the agent (message `Created supplier {name} for commission agent`). Then: `Commission Agent is required when commission is enabled. Please specify a commission agent or contact person.`; `Commission Rate is required for percentage based commission`; `Commission Rate must be between 0 and 100`; `Commission Amount is required for fixed amount commission`; `Commission amount cannot exceed total booking amount`.

**On submit:** the status becomes Confirmed and a draft Sales Invoice is created with one "Event Booking - {name}" line per day and a "Hall Rental" line; the invoice is stored in **Sales Invoice**. A confirmation e-mail is sent to **Contact Email**. When commission applies, **Commission Status** is set to Pending.

**On cancel:** the status becomes Cancelled. Refunds are never automatic; they are created only when you cancel through the web app with **Process Refund** ticked (see [Advance Refund Approval](advance-refund-approval.md)).

**Closing an event:** `Cannot close event. The following days are not completed: Day {n}` lists the days still Pending. When all days are completed, closing updates the draft invoice with the actual guests, submits it, sets the status to Closed and records **Closure Date** and **Closed By**. From the web app, closing also issues stock for event items that have not been issued.

**Web app actions:**

| Action | Messages and errors |
|---|---|
| Submit booking | `Only draft bookings can be submitted` |
| Edit booking | `Cannot modify a submitted booking. Please amend instead.` |
| Complete a day (enter actual guests) | `Only open, submitted bookings can be updated`; `Actual guests must be greater than 0`; `Event day not found` |
| Cancel event | `Booking is already cancelled` |
| Create invoice | `Sales Invoice already exists: {invoice}`; `Event Booking must be submitted before creating invoice`; `Nothing to invoice for this booking` |
| Create invoice payment | `No sales invoice found for this booking`; `Invoice {invoice} is already fully paid or has no outstanding amount` |
| Approve commission | `This booking does not have commission enabled`; `Commission has already been paid`; `Please select a commission agent (supplier) first`; `Commission amount must be greater than zero` |
| Create commission payment (Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User) | `No commission agent found for this booking`; `Commission payment already created`; `Payment amount must be between 0 and the commission amount` |

Creating an invoice payment updates **Advance Amount** and **Balance Amount**; creating a commission payment sets **Commission Status** to Paid and stores the Payment Entry in **Commission Payment Entry**.

## Related pages

- [Events and banquets](../workflows/events-and-banquets.md): the booking life cycle, commission and cancellation.
- [Banquet Hall](banquet-hall.md): halls, rates and availability.
- [Advance Refund Approval](advance-refund-approval.md): refunds requested when you cancel a booking.
- [Hotel Settings](hotel-settings.md): company and tax defaults used by the invoice.
- [Hotel Analytics](../reports/hotel-analytics.md): the Events analytics page.
