---
title: Restaurant Section
order: 260
---

A Restaurant Section is a named dining area of the restaurant, such as the main dining room or the terrace, with its manager, total capacity, location and opening hours. It is a master list for the people who set up the restaurant. The tables themselves are grouped by the text in the **Section** field of each [Restaurant Table](restaurant-table.md), and the POS Opening and Closing Entries carry a section name as plain text (field **Restaurant Section**), so the name you enter here should match the text used there. See [Tables and table reservations](../workflows/tables-and-table-reservations.md).

**Open it:** `/desk/restaurant-section`. The DocType defines no role permission rows, so Frappe's default applies and the records are opened with the Administrator account. To let a role such as Restaurant Manager use them, add the role in the Role Permissions Manager.

![Restaurant Section form with section name, description, manager, capacity, location and opening hours](../images/restaurant-section-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Section Name | `section_name` | Data | Yes | Name of the dining area, for example `Terrace`. Shown in the list. Use the same text in the **Section** field of the tables in this area. |
| Description | `description` | Small Text | No | What the area is for. |
| Is Active | `is_active` | Check | No | Default `1`. |
| Manager | `manager` | Link | No | Link to **Employee**. The person responsible for the area. |
| Total Capacity | `capacity` | Int | No | Total number of seats in the area. |
| Location | `location` | Data | No | Where the area is, for example "first floor". |
| Opening Time | `opening_time` | Time | No | Time the area opens. |
| Closing Time | `closing_time` | Time | No | Time the area closes. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash), so the record name is a short random code. Track changes is on (version history) and renaming is allowed. Default sort `modified` DESC. Links to: **Employee**. No other DocType links to Restaurant Section.

## Permissions

No role permissions are defined in the DocType JSON. Grant them in the Role Permissions Manager if other roles must read or edit sections.

## Controller behaviour

The controller is empty: there are no validations, automatic changes or error messages, and no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Restaurant Table](restaurant-table.md), [Table Reservation](table-reservation.md), [Restaurant Settings](restaurant-settings.md).
- [Tables and table reservations](../workflows/tables-and-table-reservations.md), [POS sessions and closing](../workflows/pos-sessions-and-closing.md).
