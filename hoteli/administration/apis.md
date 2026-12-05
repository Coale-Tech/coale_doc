---
title: APIs and integrations
order: 20
---

Hoteli exposes its server logic as standard Frappe whitelisted methods. The Hotel web app, the Desk client scripts and any external system you connect (a channel manager, a reporting tool, a kiosk) all use the same calls. This page explains how to authenticate, how to call them, what the answers look like and how access is controlled. The complete list of functions, with arguments, role gates and the screens that call them, is in the [API reference](../developer/api-reference.md).

## Authentication

None of the Hoteli endpoints allows guest access: every call needs a signed-in user.

- **Browser session**: the Hotel web app calls the endpoints with the session cookie of the signed-in user and the CSRF token that the `/Hotel` page provides.
- **API key and secret** (recommended for integrations): in Desk open the integration user, use **API Access > Generate Keys**, and send the header `Authorization: token <api_key>:<api_secret>`. Create a dedicated user for each integration and give it only the roles that the calls need (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

## Calling an endpoint

Every function is reachable at `/api/method/<dotted path>`. Use `POST` for anything that changes data; read-only functions also accept `GET`.

```bash
curl -X POST "https://<site>/api/method/hoteli.hoteli.api.dashboard.get_nav_counts" \
  -H "Authorization: token <api_key>:<api_secret>"
```

The answer is JSON. Frappe wraps the return value of the function in a `message` key:

```json
{"message": {"arrivals_today": 4, "dirty_rooms": 6, "pending_refunds": 0, "kitchen_orders": 2, "bar_orders": 1}}
```

Arguments are sent as form fields or as a JSON body with the argument names listed in the API reference. A list or object argument can be sent as a JSON string; most functions accept both.

## Response shapes

Hoteli's functions answer in one of three ways:

| Shape | When |
|---|---|
| The plain value or dictionary the function returns, for example a list of rooms. | Most read functions. |
| A dictionary with `success: true` or `false` and a `message`, plus the data. | Many write functions in the reservation, restaurant, POS and inventory modules, so that the web app can show a friendly message without handling an HTTP error. |
| The standard envelope `{"success": true, "timestamp": ..., "user": ..., "data": ..., "message": ..., "meta": ...}` or, on failure, `{"success": false, "error": {"message", "code", "details"}}`. | Functions that use the `api_endpoint` helper (daily report and restaurant kitchen functions). Error codes are `VALIDATION_ERROR` (HTTP 400), `NOT_FOUND`, `PERMISSION_DENIED` and `API_ERROR`; an unexpected exception answers `INTERNAL_ERROR` (HTTP 500). |

A function that stops with `frappe.throw` instead answers with HTTP 417 and the text in `_server_messages`; a missing role answers with HTTP 403 and the text `You need one of these roles to do this: ...`. The messages are listed in [Error messages](error-messages.md).

## How access is checked

1. **Whitelist**: only functions marked `@frappe.whitelist()` can be called over HTTP; none is open to guests.
2. **Role gate**: most functions start with `require_roles(...)`, which accepts System Manager and Administrator and otherwise needs one of a short list of roles per area.
3. **DocType permissions**: reads and writes through Frappe documents still obey the permissions of the DocType and the record-level rules for housekeeping tasks and reservations.

## Areas

| Area | Modules | Typical uses |
|---|---|---|
| Reservations and front desk | `reservation_api`, `room_api`, `room_type_api`, `rack_api`, `guest_api`, `front_desk_shift`, `key_card_api` | Availability, create, check in, check out, extend, cancel; day board; shifts; key cards. |
| Billing and payments | `advance_payment_api`, `additional_charges_api`, `payment_processing_api`, `staff_account_api`, `petty_cash_api`, `mpsa_integration` | Advance payments and refunds, extra charges, payments, staff accounts, petty cash, M-Pesa. |
| Restaurant | `restaurant_core_api`, `restaurant_pos_api`, `restaurant_kitchen_api`, `pos_*`, `waiter_auth_api`, `chef_api` | Tables, orders, kitchen and bar display, POS sessions, waiter PIN sign-in, production. |
| Operations | `housekeeping_api`, `cleaning_supplies_api`, `inventory_api`, `event_booking_api`, `banquet_hall_api` | Housekeeping, supplies, stock take and requisitions, events and halls. |
| Reporting | `daily_report`, `dashboard`, `public_api` | The Daily Operations Report, dashboards and analytics. |

## Real-time events

The web app listens to Frappe's socket.io events to refresh screens without reloading. Hoteli publishes: `new_restaurant_order`, `restaurant_order_created`, `table_status_updated`, `new_kitchen_order`, `kitchen_order_updated`, `kitchen_order_cancelled`, `production_completed`, `pos_session_started`, `pos_session_closed`, `restaurant_session_closed`, `restaurant_settings_updated`, `advance_refund_approval_request`, `advance_refund_approval_update` and `auto_extension_alert`. A client must be connected to the site's socket.io service (`bench start` or the production socketio process) to receive them.

## Printing

Kitchen and bar tickets, material requests and stock entries can print on a network printer. Hoteli overrides Frappe's `print_by_server` method so that it also supports raw (ESC/POS) print formats; the printer is chosen through a **Network Printer Settings** record and needs `pycups` and a CUPS server. If `pycups` is missing the print call answers `You need to install pycups to use this feature!`.

## Related pages

- [API reference](../developer/api-reference.md)
- [Error messages](error-messages.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
- [Troubleshooting](troubleshooting.md)
