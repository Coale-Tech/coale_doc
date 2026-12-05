---
title: Hoteli
order: 10
---

Hoteli (app `hoteli`, publisher CoaleTech) is a Frappe application for running a hotel on ERPNext. It covers reservations, check-in and check-out with folio billing through Sales Invoices, rooms, room types and rate plans, key cards, restaurant and bar point of sale with kitchen displays, housekeeping and maintenance, events and banquets, front desk shifts, petty cash and a daily operations report. It requires `frappe`, `erpnext`, `hrms` and `tax_integration`, and gives staff two interfaces: the Hotel web app at `/Hotel` for daily work, and the standard Frappe Desk for configuration and records.

![The Hotel workspace in Desk](images/hotel-workspace-01-desk-workspace.png)

## Who uses it

| Role | Typical work |
|---|---|
| Hotel Manager | Runs the hotel: settings, rates, approvals, reports and every desk below. |
| Front Desk, Front Desk User, Hotel Reception | Reservations, check-in and check-out, guests, rooms, shifts, key cards. |
| Housekeeping, Housekeeping Supervisor | Cleaning tasks, room readiness, supplies. |
| Restaurant Manager, Restaurant Staff, Restaurant Cashier | Restaurant and bar POS, tables, staff accounts. |
| Kitchen Staff | Kitchen display and chef dashboard. |
| Accounts Manager, Accounts User | Invoices, payments, refunds, petty cash. |
| System Manager | Installs and configures the application. |

The full matrix is in [Roles and permissions](getting-started/roles-and-permissions.md).

## Module map

| Area | Records | Page |
|---|---|---|
| Bookings | Hotel Reservation, Hotel Guest | [Reservations](workflows/reservations.md), [Guests](workflows/guests.md) |
| Arrival and departure | Hotel Reservation, Key Card, Sales Invoice | [Check-in](workflows/check-in.md), [Stay extensions and room changes](workflows/stay-extensions-and-room-changes.md), [Check-out and folio invoicing](workflows/check-out-and-folio-invoicing.md), [Key cards](workflows/key-cards.md) |
| Rooms and prices | Hotel Room, Room Type, Room Rate Plan | [Rooms and room status](workflows/rooms-and-room-status.md), [Room types and rate plans](workflows/room-types-and-rate-plans.md) |
| Extras | Hotel Service, Hotel Amenity | [Services and amenities](workflows/services-and-amenities.md) |
| Front desk control | Shift handover, Advance Refund Approval | [Front desk shifts and handover](workflows/front-desk-shifts-and-handover.md), [Refund approvals](workflows/refund-approvals.md) |
| Housekeeping and maintenance | Housekeeping Task, Zone, Checklist, Maintenance Task | [Housekeeping](workflows/housekeeping.md), [Maintenance](workflows/maintenance.md) |
| Events | Event Booking, Banquet Hall | [Events and banquets](workflows/events-and-banquets.md) |
| Restaurant and bar | Restaurant Table, Kitchen Bar Order, Table Reservation | [Restaurant POS](workflows/restaurant-pos.md), [Kitchen and bar displays](workflows/kitchen-and-bar-displays.md), [Tables and table reservations](workflows/tables-and-table-reservations.md), [POS sessions and closing](workflows/pos-sessions-and-closing.md) |
| Kitchen and stock | Production Log, Chef Settings | [Chef dashboard and production](workflows/chef-dashboard-and-production.md) |
| Money | Staff Account Transaction, Petty Cash | [Staff accounts](workflows/staff-accounts.md), [Petty cash](workflows/petty-cash.md) |
| Management | Daily Operations Report | [Daily operations report](workflows/daily-operations-report.md), [Reports](reports/README.md) |

## How the documentation is organised

| Section | Use it to |
|---|---|
| [Getting started](getting-started/README.md) | Install, configure and give people access. |
| [Workflows](workflows/README.md) | Follow a task from start to finish. |
| [Reference](reference/README.md) | Look up every field of every record. |
| [Reports](reports/README.md) | Understand the reports and dashboards. |
| [Administration](administration/README.md) | Run scheduled jobs, logs and troubleshooting. |
| [Developer](developer/README.md) | Extend the app or work on its code. |

Hoteli bills through standard ERPNext Sales Invoices and Payment Entries, so your accounts, taxes and KRA eTIMS signing stay in one ledger.
