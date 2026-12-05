---
title: Hotel web app
order: 50
---

Hoteli has two user interfaces on the same data. **Desk** is the standard Frappe/ERPNext back office (lists, forms, reports and settings). The **Hotel web app** is a purpose-built application for front desk, housekeeping, restaurant and management staff: large buttons, a day board, live kitchen screens and a role-based menu. This page explains how to reach each one, what the Hotel web app looks like, and how it decides what a user may open.

## Addresses

| Interface | Address | Notes |
|---|---|---|
| Hotel web app | `https://<site>/Hotel` | Any page below it, for example `/Hotel/reservations`, can be bookmarked. |
| Desk | `https://<site>/desk` | Open the **Hotel** workspace for shortcuts to every hotel DocType and report. |

The Hotel web app uses the same login as Desk. A visitor who is not signed in is sent to `/login?redirect-to=/Hotel/<page>` and returns to the page after signing in. The menu entry **Open Desk** in the web app goes to Desk, and **Logout** ends the session.

The web app can be installed as an application on a phone, tablet or desktop browser: it ships a web manifest named *Hoteli* that starts at `/Hotel` in standalone mode.

## The layout

![Hotel web app Settings page with the sidebar](../images/hotel-app-access-01-settings-page.png)

- **Sidebar** on the left, grouped as **Front Desk** (Reservations, Guests, Shifts), **Rooms** (Day Board, Room Overview, Room Types, Housekeeping, Inventory & Supplies), **Restaurant** (Restaurant POS, Kitchen KDS, Bar KDS, Chef Dashboard), **Events** (Event Bookings, Banquet Halls), **Finance** (Invoices, Payments, Refund Approvals, Petty Cash), **Reports** (Daily Operations, Occupancy, Revenue, Guest Analytics, Performance KPIs, Events Analytics, Kitchen Analytics, Bar & Restaurant) and **Admin** (Settings, Staff Management). Each user sees only the groups that their roles unlock; see [Roles and permissions](roles-and-permissions.md).
- **Badges** next to some entries are counts of work waiting: today's arrivals (Reservations), dirty rooms (Housekeeping), pending refunds (Refund Approvals), open kitchen tickets (Kitchen KDS) and open bar tickets (Bar KDS). They refresh every time you change page. A badge is hidden if the user cannot read the underlying DocType. The counts also appear in the **Notifications** entry at the top of the sidebar.
- **Breadcrumb bar** above the page for navigating back up a level.
- **Account menu** (top of the sidebar): Settings (for managers), Open Desk, Light or Dark Mode, Logout. The dark/light choice is remembered in the browser.
- On a phone the sidebar becomes a drawer opened with the menu button at the top left.

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| Cmd+K or Ctrl+K | Opens **Search pages**: type to jump to any page the user can open. |
| Cmd+B or Ctrl+B | Collapses or expands the sidebar (the state is remembered). |
| Alt+H | Home |
| Alt+R | Reservations |
| Alt+G | Guests |
| Alt+M | Room Overview |
| Alt+I | Inventory & Supplies |
| Alt+P | Restaurant POS |
| Alt+T | Bar KDS |
| Alt+C | Chef Dashboard |
| Alt+E | Event Bookings |
| Alt+B | Banquet Halls |

## What each user sees

Every page checks the user's *sections*, computed on the server from the role fields in Restaurant Settings (see [Roles and permissions](roles-and-permissions.md)). A user who opens an address they have no section for is returned to the home page. The check is for convenience: the server checks roles again on every action.

A typical set-up:

| Job | Roles | Opens |
|---|---|---|
| Receptionist | Front Desk | Reservations, Guests, Shifts, Day Board, Room Overview, Room Types, Invoices, Payments, Refund Approvals, Petty Cash |
| Housekeeper | Housekeeping | Housekeeping |
| Waiter | Restaurant Staff | Restaurant POS |
| Cashier | Restaurant Cashier | Restaurant POS and the finance pages |
| Chef | Kitchen Staff | Kitchen KDS, Chef Dashboard |
| Cook | Kitchen User | Kitchen KDS only |
| Manager | Restaurant Manager (the Manager Role) | Everything |

## Related pages

- [Roles and permissions](roles-and-permissions.md)
- [Hotel settings](hotel-settings.md)
- [Installation](installation.md)
- [Architecture](../developer/architecture.md)
