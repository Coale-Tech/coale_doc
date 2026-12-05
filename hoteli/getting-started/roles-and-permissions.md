---
title: Roles and permissions
order: 40
---

Hoteli uses standard Frappe roles. Access is controlled in three places: the role permissions on each DocType (what the Desk and the REST API allow), a role check inside most whitelisted functions (what the Hotel web app can do), and the **User Roles Configuration** in Restaurant Settings (which parts of the Hotel web app a user sees). This page explains all three and lists the roles each DocType grants.

## Roles created by Hoteli

When the app is installed it creates these roles (if they do not exist) and gives them desk access, except where noted:

| Role | Purpose |
|---|---|
| Restaurant Manager | Manager role of the restaurant and, by default, of the whole Hotel web app. |
| Restaurant Staff | Waiters: restaurant POS. |
| Kitchen Staff | Chefs: kitchen dashboard and kitchen display. |
| Restaurant Cashier | Cashiers: restaurant POS and finance screens. |
| Housekeeping | Housekeepers: housekeeping tasks and supplies. |
| Housekeeping Supervisor | Housekeeping supervisors. |
| Can Request Item | Lightweight requesters, for example restaurant floor staff, who raise a Material Issue request against the Consumables item group and have POS access; created without desk access. |

The remaining roles that appear in the tables below (Hotel Manager, Hotel Reception, Front Desk, Hotel User, Maintenance and others) are created by Frappe when the DocTypes are installed, because they are named in the DocType permissions. Roles from ERPNext (System Manager, Accounts Manager, Accounts User, Stock Manager, Stock User, Purchase Manager, POS User, Cashier) are used as they are.

## Which roles may call which functions

Most functions behind the Hotel web app start with a role check. A user who holds none of the roles raises the message `You need one of these roles to do this: <list>` (HTTP 403), and a user who is not logged in sees `Login required`. System Manager and Administrator always pass. The role groups are:

| Group | Roles | Typical use |
|---|---|---|
| Front desk | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Reservations, check-in and check-out, guests, shifts, rooms. |
| Managers | Hotel Manager, Accounts Manager, Restaurant Manager | Approvals, settings, management reports. |
| Finance | Accounts Manager, Accounts User, Hotel Manager | Invoices, payments, refunds, petty cash. |
| Inventory | Stock Manager, Stock User, Purchase Manager, Hotel Manager | Stock take, requisitions, supplies. |
| Restaurant | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager | Restaurant POS and kitchen functions. |
| Housekeeping | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff | Housekeeping tasks. |

The [API reference](../developer/api-reference.md) shows the exact roles behind each endpoint.

## What each user sees in the Hotel web app

The Hotel web app (see [Hotel web app](hotel-app-access.md)) asks the server which *sections* the signed-in user may open. The server answers from the role fields in **Restaurant Settings > User Roles Configuration**. You choose which role stands for each job; the default values on a new installation are blank, and the sample site used for this documentation is configured as in the table.

![User Roles Configuration in Restaurant Settings](../images/restaurant-settings-roles-02-user-roles.png)

| Restaurant Settings field | Role on the sample site | Sections it unlocks |
|---|---|---|
| Chef Role | Kitchen Staff | `kitchen`: Kitchen display, Chef dashboard, kitchen report |
| Cook Role | Kitchen User | `kds_only`: Kitchen display only |
| Waiter Role | Restaurant Staff | `pos`: Restaurant POS |
| Cashier Role | Restaurant Cashier | `pos`: Restaurant POS |
| Receptionist Role | Front Desk | `front_desk` (reservations, guests, shifts, check-in, check-out, invoices, payments, refunds, petty cash) and `rooms` (day board, room overview, room types) |
| Housekeeper Role | Housekeeping | `housekeeping` |
| Manager Role | Restaurant Manager | `management` (Settings, Staff Management; the report pages accept it by address) and `all` |

Fixed rules that do not depend on those fields:

- `all` (every page, every menu item) is granted to the Manager Role and to System Manager.
- `pos` is also granted to the role **Can Request Item**; `procurement` (Inventory & Supplies) goes to Purchase Manager, Stock Manager, System Manager and Can Request Item.
- `finance` is also granted to Accounts Manager, Accounts User and the Restaurant Cashier role.
- The Bar display is unlocked by the `bar_kds_only` key, which the server grants to users with the Stock Manager role.
- The sidebar items **Event Bookings**, **Banquet Halls** and the **Reports** group are tied to the keys `halls_events` and `reports` (and the Bar display also to `bar_display`), which the server never grants. These menu items therefore appear only for users with `all` access (Manager Role or System Manager); the Bar display also appears for Stock Managers.

The section check in the browser only hides menu items and redirects to the home page; the server still checks roles on every call, so hiding a menu item is never the only protection.

> **Unverified:** the Hotel Manager role does not appear in the section mapping, so a user who only has Hotel Manager gets the Desk permissions in the tables below and passes the server role checks, but sees no sections in the Hotel web app until the Manager Role field in Restaurant Settings names a role that the user holds (or the user is also a System Manager).

## Roles by DocType

Letters: **R** read, **W** write, **C** create, **D** delete, **S** submit, **X** cancel. These are the permissions defined in each DocType; they are the same for the Desk and for the REST API. A DocType not listed here (a child table) takes the permissions of its parent.

| DocType | Roles and permissions |
|---|---|
| [Advance Refund Approval](../reference/advance-refund-approval.md) | System Manager: RWCD; Front Desk: RWC; Hotel Manager: RW; Accounts Manager: RW |
| [Banquet Hall](../reference/banquet-hall.md) | System Manager: RWCD; Hotel Manager: RWC |
| [Chef Settings](../reference/chef-settings.md) | System Manager: RWCD; Stock Manager: RWC; Stock User: RW |
| [Cleaning Supplies](../reference/cleaning-supplies.md) | System Manager: RWCD; Housekeeping Manager: RWCD; Housekeeping Staff: RWC |
| [Daily Operations Report](../reference/daily-operations-report.md) | Hotel Manager: RWCD; Front Desk User: R |
| [Event Booking](../reference/event-booking.md) | System Manager: RWCDS; Hotel Manager: RWCS |
| [Hotel Amenity](../reference/hotel-amenity.md) | System Manager: RWCD; Hotel Manager: RWCD; Front Desk: R |
| [Hotel Announcement](../reference/hotel-announcement.md) | System Manager: RWCD; All: R |
| [Hotel Guest](../reference/hotel-guest.md) | System Manager: RWCD; Hotel Manager: RWCD; Front Desk: RWC |
| [Hotel Reservation](../reference/hotel-reservation.md) | System Manager: RWCD; Hotel Manager: RWCD; Front Desk: RWC |
| [Hotel Room](../reference/hotel-room.md) | System Manager: RWCD; Hotel Manager: RWCD; Front Desk: RWC |
| [Hotel Service](../reference/hotel-service.md) | System Manager: RWCD; Hotel Manager: RWCD; Front Desk: R |
| [Hotel Settings](../reference/hotel-settings.md) | System Manager: RWCD; Hotel Manager: RW; Hotel Reception: R |
| [Housekeeping Checklist Template](../reference/housekeeping-checklist-template.md) | Hotel Manager: RWCD; Housekeeping Supervisor: RWCD; Housekeeping: R |
| [Housekeeping Settings](../reference/housekeeping-settings.md) | Hotel Manager: RWCD; Housekeeping: R; Front Desk: R |
| [Housekeeping Task](../reference/housekeeping-task.md) | Hotel Manager: RWCD; Housekeeping: RWCD; Front Desk: RWC |
| [Housekeeping Zone](../reference/housekeeping-zone.md) | Hotel Manager: RWCD; Housekeeping: R |
| [Key Card](../reference/key-card.md) | System Manager: RWCD; Front Desk: RWC; Hotel Manager: RWC |
| [Kitchen Bar Order](../reference/kitchen-bar-order.md) | System Manager: RWCD; Restaurant Manager: RWC; POS User: RWC |
| [Kitchen Order Status](../reference/kitchen-order-status.md) | System Manager: RWCD |
| [Maintenance Task](../reference/maintenance-task.md) | Hotel Manager: RWCD; Maintenance: RWC; Housekeeping: RC; Front Desk: RC |
| [Petty Cash Replenishment Request](../reference/petty-cash-replenishment-request.md) | System Manager: RWCD; Accounts Manager: RWCD; Cashier: RWC |
| [Petty Cash Settings](../reference/petty-cash-settings.md) | System Manager: RWCD; Accounts Manager: RWC; Accounts User: R |
| [Production Log](../reference/production-log.md) | System Manager: RWCD; Restaurant Manager: RWC; Kitchen User: R |
| [Public Area](../reference/public-area.md) | Hotel Manager: RWCD; Housekeeping: RWC; Front Desk: R |
| [Restaurant Section](../reference/restaurant-section.md) |  |
| [Restaurant Settings](../reference/restaurant-settings.md) | System Manager: RWCD; Restaurant Manager: RW |
| [Restaurant Table](../reference/restaurant-table.md) | System Manager: RWCD; Restaurant Manager: RWCD; Restaurant Staff: RW |
| [Room Rate Plan](../reference/room-rate-plan.md) | System Manager: RWCD; Hotel Manager: RWCD; Hotel User: R |
| [Room Type](../reference/room-type.md) | System Manager: RWCD; Hotel Manager: RWCD |
| [Shift Handover Note](../reference/shift-handover-note.md) | System Manager: RWCD; Hotel Manager: RWCD; Hotel Reception: RWC |
| [Staff Account Transaction](../reference/staff-account-transaction.md) | System Manager: RWCD; Hotel Manager: RWC; Restaurant Manager: R |
| [Table Reservation](../reference/table-reservation.md) | System Manager: RWCD; Restaurant Manager: RWCD; Restaurant Staff: RWC |
| [User Warehouse Assignment](../reference/user-warehouse-assignment.md) | System Manager: RWCD; Purchase Manager: RWCD; Restaurant Manager: R |
| [Waiter Secret Key](../reference/waiter-secret-key.md) | System Manager: RWCD; Restaurant Manager: RWCD |

## Record-level restrictions

Two DocTypes limit which *records* a user sees, in addition to the role permissions:

- **Housekeeping Task**: users with System Manager, Hotel Manager, Housekeeping, Housekeeping Manager, Housekeeping Supervisor or Housekeeping Staff see every task. Any other user sees only the tasks assigned to them (`assigned_to` is the user).
- **Hotel Reservation**: if the user has **User Permissions** on the **Territory** DocType, only reservations whose customer belongs to one of those territories are listed and opened. Customers with no territory stay visible unless *Apply Strict User Permissions* is on in System Settings. A user with no territory permissions sees all reservations.

## Giving a user access

1. In Desk, open **User** and add the roles from the list above (for example **Front Desk** for a receptionist).
2. Make sure the role is the one named in **Restaurant Settings > User Roles Configuration** for that job, otherwise the Hotel web app will not show the matching menu.
3. For front desk staff who also take payments, add **Accounts User** so that the finance pages open.
4. Ask the user to sign out and in again; roles are read at sign-in.

## Related pages

- [Hotel web app](hotel-app-access.md)
- [Restaurant Settings](../reference/restaurant-settings.md)
- [First-run checklist](first-run-checklist.md)
- [API reference](../developer/api-reference.md)
