---
title: Reference
order: 40
---

One page per DocType: every field with its type, options, defaults and dependencies, the permissions per role and what the controller does. Child tables are documented on the page of the DocType that holds them. Settings DocTypes come first.

## Settings

| Page | What it covers |
|------|----------------|
| [Hotel Settings](hotel-settings.md) | Default company and accounts, shift rules, extra-person pricing, key cards, day check-ins, stay extension, the daily report e-mail and M-Pesa expiry |
| [Housekeeping Settings](housekeeping-settings.md) | Automatic task creation, priorities, supervisor verification and maintenance follow-up |
| [Restaurant Settings](restaurant-settings.md) | Restaurant mode, POS defaults, kitchen and bar separation, kitchen display, accounts, notifications, stock takes and the roles of each restaurant user |
| [Chef Settings](chef-settings.md) | Kitchen and main store warehouses, batch size and low stock alerts |
| [Petty Cash Settings](petty-cash-settings.md) | Petty cash and bank accounts, imprest amount, replenishment trigger and the expense templates |

## Reservations, guests and the front desk

| Page | What it covers |
|------|----------------|
| [Hotel Reservation](hotel-reservation.md) | The booking and the stay in one record: dates, rooms, rates, advances, invoices and status |
| [Hotel Guest](hotel-guest.md) | Identity, contact details, preferences and running totals of one guest |
| [Key Card](key-card.md) | One electronic room card with its room, guest, reservation, validity and status |
| [Advance Refund Approval](advance-refund-approval.md) | A request to return an advance payment, approved or rejected by a second person |
| [Shift Handover Note](shift-handover-note.md) | A note left for the next front desk shift when a shift is closed |
| [Hotel Announcement](hotel-announcement.md) | A notice shown on the home page of the Hotel web app |

## Rooms, prices and extras

| Page | What it covers |
|------|----------------|
| [Hotel Room](hotel-room.md) | One physical room with its type, floor, wing and occupancy, housekeeping and maintenance status |
| [Room Type](room-type.md) | A category of room with meal-plan rates, maximum occupancy and extra-person rates |
| [Room Rate Plan](room-rate-plan.md) | A named price list for a room type that overrides its rates for a period or customer class |
| [Hotel Service](hotel-service.md) | A sellable extra such as a transfer or spa treatment, charged to a stay |
| [Hotel Amenity](hotel-amenity.md) | A facility or comfort the hotel offers, free or paid |

## Housekeeping and maintenance

| Page | What it covers |
|------|----------------|
| [Housekeeping Task](housekeeping-task.md) | One piece of cleaning or inspection work with checklist, supplies, issues and sign-off |
| [Housekeeping Zone](housekeeping-zone.md) | The floors one housekeeper and one supervisor are responsible for |
| [Housekeeping Checklist Template](housekeeping-checklist-template.md) | A reusable list of cleaning steps copied onto matching tasks |
| [Public Area](public-area.md) | A shared space cleaned on a schedule |
| [Maintenance Task](maintenance-task.md) | A repair or fault in a room or public area, tracked to verification |
| [Cleaning Supplies](cleaning-supplies.md) | A request for consumables, with the stock documents raised for it |

## Events

| Page | What it covers |
|------|----------------|
| [Banquet Hall](banquet-hall.md) | A bookable venue with capacity, rates, opening hours, facilities and blackout dates |
| [Event Booking](event-booking.md) | A customer's booking of one or more halls over one or more days, priced per person |

## Restaurant and kitchen

| Page | What it covers |
|------|----------------|
| [Restaurant Section](restaurant-section.md) | A named dining area with its manager, total capacity, location and opening hours |
| [Restaurant Table](restaurant-table.md) | One table with its section, capacity, status, layout position and current order |
| [Table Reservation](table-reservation.md) | An advance booking of one table for a party, checked against capacity and other bookings |
| [Waiter Secret Key](waiter-secret-key.md) | The personal six-digit key a waiter enters in the POS so the order is tied to that waiter |
| [Kitchen Bar Order](kitchen-bar-order.md) | The ticket telling the kitchen or the bar what to prepare for one restaurant order |
| [Kitchen Order Status](kitchen-order-status.md) | The progress card of one order in the kitchen or bar: New, In Progress, Ready, Served |
| [Production Log](production-log.md) | A note kept against a kitchen Work Order: item, status, operator, batch number |
| [User Warehouse Assignment](user-warehouse-assignment.md) | The warehouse a store user manages and sees in stock reconciliation |

## Money and management

| Page | What it covers |
|------|----------------|
| [Staff Account Transaction](staff-account-transaction.md) | A charge to, or repayment from, an employee's staff account |
| [Petty Cash Replenishment Request](petty-cash-replenishment-request.md) | A request to top the petty cash float back up, approved before the bank transfer |
| [Daily Operations Report](daily-operations-report.md) | The end-of-day summary of the whole hotel for one date |
| [Custom fields on standard DocTypes](custom-fields.md) | Custom fields, property setters and print formats that Hoteli adds to ERPNext |
