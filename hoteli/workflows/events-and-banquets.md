---
title: Events and banquets
order: 320
---

Events cover weddings, conferences, dinners and other bookings of the hotel's [Banquet Halls](../reference/banquet-hall.md). You set up halls once, then take [Event Bookings](../reference/event-booking.md) that run over one or more days, are priced per person, are invoiced when the event is closed, and can carry a commission for the agent who brought the customer.

**Goal:** hold a hall for a customer, run each event day, close the event and collect payment, and pay the commission when one is agreed.

**Who can do it:** Hotel Manager and System Manager can create, edit and submit event bookings. Creating a commission payment is open to Hotel Manager, Accounts Manager, Restaurant Manager and Accounts User. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- Create the customer as a Customer record. For commission, the agent is a Supplier (one is created from the contact person's name when none is chosen).
- Set the company and tax defaults in [Hotel Settings](../reference/hotel-settings.md); the invoice uses them.

## Steps

### 1. Set up a hall

1. Open **Events > Banquet Halls** (`/Hotel/banquet-halls`). The page lists the halls in the tabs **All**, **Active** and **Inactive**, with Hall Statistics, a search box and the row actions **Deactivate**, **View** and **Edit**.

   ![Banquet Hall Management list with hall statistics](../images/events-and-banquets-01-halls.png)

2. Click **Add Hall** and fill in the hall type, location or floor, maximum capacity, base hourly and daily rates, the minimum booking hours, setup and cleanup hours, and the weekend and peak-season surcharges.
3. Add the **Facilities** (name, type, quantity and an optional extra charge), the **Operating Hours** for each day of the week (a day can be marked closed), the **Restrictions** (catering, alcohol, outside catering, pets, decoration hours, parking spaces, noise rules) and the **Blackout Dates**.

   ![Hall operating hours with Sunday closed](../images/events-and-banquets-02-hall-operating-hours.png)

   ![Hall restrictions and policies](../images/events-and-banquets-03-hall-restrictions.png)

   ![Hall facilities with an optional extra charge](../images/events-and-banquets-04-hall-facilities.png)

4. Use **Deactivate** to stop a hall being booked without deleting it. On the hall page, **Book Event** starts a new booking for that hall.

A hall is offered for a day only when it passes the availability rules described in [Banquet Hall](../reference/banquet-hall.md): it is active, the day is not a blackout date, it is open at that time, the booking is long enough and it does not overlap another booking, including the setup and cleanup hours.

### 2. Create a booking

1. Open **Events > Event Bookings** (`/Hotel/event-bookings`). The page shows Today's Events, Upcoming Events, Pending Payments and This Month Revenue, a **List** and **Calendar** toggle, filters for status, hall and dates, and the tabs **All Bookings**, **Upcoming**, **Today**, **Closed** and **Cancelled**.

   ![Event Bookings list filtered by date](../images/events-and-banquets-05-bookings-list.png)

2. Click **New Booking**. The form has the tabs **Event Details**, **Customer Info**, **Event Items**, **Pricing**, **Commission**, **Terms** and **Files**.
3. **Event Details:** enter the **Event Name** and **Event Type**. Click **Add Day** for each day and set **Event Date**, **Start Time**, **End Time**, **Banquet Hall** and **Expected Guests**. Enter the **Rate Per Person** (tax-inclusive), and optional description and special requirements.

   ![New Event Booking form with event days and per-person pricing](../images/events-and-banquets-06-new-booking.png)

4. **Customer Info:** choose the customer and enter the contact person, number and e-mail.
5. **Event Items:** add the items the event will consume (food, drink, décor). These are an internal cost record and are not billed.
6. Click **Create Booking**. The booking is saved as a **Draft**.

![Draft event booking with the Submit Booking button](../images/events-and-banquets-13-draft-event.png)

### 3. Submit the booking

Open the draft (`/Hotel/event-bookings/<id>`) and click **Submit Booking** (use **Edit** first to change a draft). The status becomes **Confirmed**.

The detail page has the tabs **Overview**, **Event Days**, **Event Items**, **Pricing**, **Services**, **Commission**, **Documents** and **Timeline**, with a progress bar of completed days.

![Booking detail overview with header statistics and progress](../images/events-and-banquets-07-detail-overview.png)

The **Pricing** tab shows the cost breakdown (including the discount and the tax), the amount paid and the balance.

![Pricing tab with cost breakdown and payment status](../images/events-and-banquets-09-pricing.png)

### 4. Run the event days

1. On each event day open **Event Days** and complete the day, entering the **Actual Guests**.
2. The progress bar and "Days Completed" count update. Items can be issued from stock and a material request raised for the kitchen with **Create MR** while the booking is Confirmed or in Preparation.

![Event Days tab with a completed day and pending days](../images/events-and-banquets-08-event-days.png)

### 5. Take payments

On the **Pricing** tab, **Payment History & Actions** shows advance payments received and the **Make Payment** button. The button **Create Invoice** appears when the booking has no invoice (the invoice normally exists from submit). Use **Make Payment** to record a payment against the invoice; the booking's advance and balance amounts update.

### 6. Close the event

1. When every day is Completed, click **Close Event** and confirm.
2. The system updates the invoice with the actual guests, submits it, sets the status to **Closed** and records the closure date and user. Stock for event items that has not been issued is issued at this point.

![A closed event with the final invoice and balance](../images/events-and-banquets-12-closed-event.png)

### 7. Commission

1. On the booking, tick **Contact Person Entitled for Commission** (or use the **Commission** tab), then set **Commission Agent** (a Supplier), **Commission Type** (Percentage or Fixed Amount) and the **Rate** or **Amount**.
2. After the event, open the **Commission** tab and click **Create Commission Payment**. Enter the amount (up to the commission) and confirm.
3. The commission status changes from **Pending** to **Approved** to **Paid**, and the Payment Entry is stored on the booking.

![Commission tab with agent, type, rate and amount](../images/events-and-banquets-10-commission.png)

### 8. Cancel a booking

1. Click **Cancel Event**. Choose a **Cancellation Reason**, tick **Notify Customer** to send a cancellation e-mail, and tick **Process Refund** ("Automatically create refund approval request") when money was paid. Add **Cancellation Notes** and confirm the warning that the action is irreversible.
2. The booking becomes **Cancelled**. When **Process Refund** is ticked an [Advance Refund Approval](../reference/advance-refund-approval.md) is created for a manager to decide (see [Refund approvals](refund-approvals.md)).

![Cancel Event dialog with reason, notification and refund options](../images/events-and-banquets-11-cancel-dialog.png)

## What the system does

- **Validation on save:** at least one event day; each day needs a date and more than 0 guests; end time after start time; guests must not exceed hall capacity; the hall must be available on each day; the advance cannot exceed the grand total.
- **Totals:** the amount for each day is rate per person × guests, less the discount, with VAT (and tourism levy when switched on) taken from the tax settings. The grand total adds any hall cost.
- **On submit:** a draft Sales Invoice is created (one line for each day and one for hall rental), a confirmation e-mail goes to the contact, and the commission status is set to Pending when commission applies.
- **On close:** the invoice is finalised with actual guests. The invoice cannot be created before the booking is submitted.
- **Cancel:** refunds are created only when you tick **Process Refund**.

## Verify

- A submitted booking shows **Confirmed**, an invoice number and the correct total on the **Pricing** tab.
- After closing, the booking is on the **Closed** tab and the invoice is submitted.
- The [Events analytics](../reports/hotel-analytics.md) page counts the event, and the [Daily Revenue Report](../reports/daily-revenue-report.md) with Revenue Source "Event" lists the invoice.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `At least one event day is required` | Add a day. |
| `Row {n}: Expected Guests must be greater than 0` | Enter the number of guests. |
| `Row {n}: End time must be after start time` | Correct the times. |
| `Row {n}: Expected guests ({g}) exceed hall capacity ({c})` | Reduce the guests or choose a bigger hall. |
| `Day {n}: Selected hall {hall} is not available - {reason}` | Choose another date or hall; the reason names the rule that failed. |
| `Advance amount cannot exceed the grand total` | Lower the advance. |
| `Commission Agent is required when commission is enabled...` | Choose an agent or give a contact person. |
| `Commission Rate must be between 0 and 100` | Correct the percentage. |
| `Commission amount cannot exceed total booking amount` | Lower the commission. |
| `Cannot close event. The following days are not completed: Day {n}` | Complete the listed days first. |
| `Only draft bookings can be submitted` | The booking is already submitted. |
| `Cannot modify a submitted booking. Please amend instead.` | Submitted bookings cannot be edited. |
| `Booking is already cancelled` | Nothing more to cancel. |
| `Event Booking must be submitted before creating invoice` | Submit the booking. |
| `Sales Invoice already exists: {invoice}` | Use the existing invoice. |
| `Invoice {invoice} is already fully paid or has no outstanding amount` | No payment is due. |
| `Commission payment already created` / `Commission has already been paid` | The commission is settled. |
| `Payment amount must be between 0 and the commission amount` | Enter a valid amount. |

See also [Event Booking](../reference/event-booking.md), [Banquet Hall](../reference/banquet-hall.md), [Refund approvals](refund-approvals.md) and [Hotel Analytics](../reports/hotel-analytics.md).
