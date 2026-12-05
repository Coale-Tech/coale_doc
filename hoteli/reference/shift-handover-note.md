---
title: Shift Handover Note
order: 310
---

A Shift Handover Note is a message a front desk agent leaves for the next shift when closing a shift: a pending task, a guest request, a VIP arrival, a payment issue. Each note belongs to a POS Closing Entry, has a category and a priority, and can point to a reservation or a room. The next agent to open a shift must review and acknowledge the notes. The process is in [Front desk shifts and handover](../workflows/front-desk-shifts-and-handover.md).

![Shift Handover Note form showing closing entry, category, priority, description and the acknowledgement section](../images/shift-handover-note-02-form.png)

![Shift Handover Note list showing closing entry, category, priority and acknowledged tick](../images/shift-handover-note-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| POS Closing Entry | `pos_closing_entry` | Link | Yes | Link to **POS Closing Entry**. |
| Category | `category` | Select | Yes | Options: `Important`, `Pending Task`, `Guest Request`, `Maintenance`, `VIP Alert`, `Payment Issue`, `Other`. |
| Priority | `priority` | Select | Yes | Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. |
| Related Reservation | `related_reservation` | Link | No | Link to **Hotel Reservation**. |
| Related Room | `related_room` | Link | No | Link to **Hotel Room**. |
| Description | `description` | Text | Yes |  |
| **Acknowledgement** *(section break)* | | | | |
| Acknowledged | `acknowledged` | Check | No | Default `0`. |
| Acknowledged Time | `acknowledged_time` | Datetime | No | Read-only. |
| Acknowledged By | `acknowledged_by` | Link | No | Link to **User**. Read-only. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash). Track changes is on (version history). Default sort `modified` DESC. Links to: **Hotel Reservation**, **Hotel Room**, **POS Closing Entry**, **User**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Reception | Yes | Yes | Yes |  |  |  |  |  |  |

## Controller behaviour

Before each save, when **Acknowledged** is ticked and no acknowledgement time is stored, the system sets **Acknowledged Time** to now and **Acknowledged By** to the current user. There are no other validations. Notes are created by the web app when you close a shift (**Category** defaults to Other and **Priority** to Medium when you leave them blank), and they are listed to the next shift as pending notes until acknowledged.

## Related pages

- [Front desk shifts and handover](../workflows/front-desk-shifts-and-handover.md): writing, reviewing and acknowledging notes.
- [Hotel Reservation](hotel-reservation.md) and [Hotel Room](hotel-room.md): the records a note can point to.
