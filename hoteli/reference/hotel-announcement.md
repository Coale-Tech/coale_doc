---
title: Hotel Announcement
order: 80
---

A Hotel Announcement is a short notice shown on the Hotel web app home page: a chef's special, a newsletter item, a maintenance notice or an event. You control when it shows with the active tick and an optional start and end date, and you control the order with the priority.

![Hotel Announcement form for a chef special showing title, type, colour, icon, priority, dates and content](../images/hotel-announcement-02-form.png)

![Hotel Announcement list showing the sample announcements](../images/hotel-announcement-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes |  |
| Type | `announcement_type` | Select | Yes | Options: `Chef Special`, `Newsletter`, `Notice`, `Event`. |
| Color | `color` | Select | No | Options: `blue`, `green`, `orange`, `purple`, `red`. Default `blue`. |
| Icon | `icon` | Data | No | Feather icon name (e.g. award, bell, coffee, calendar). |
| Active | `is_active` | Check | No | Default `1`. |
| Priority | `priority` | Int | No | Higher number = shown first. Default `0`. |
| Start Date | `start_date` | Date | No |  |
| End Date | `end_date` | Date | No |  |
| **Content** *(section break)* | | | | |
| Content | `content` | Small Text | No |  |

## Naming, structure and links

Module `hoteli`. Naming: `format:ANN-{####}`. Title field `title`. Default sort `priority` DESC.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| All | Yes |  |  |  |  |  |  |  |  |

## Controller behaviour

The controller has no code. An announcement appears on the Hotel web app home page (`/Hotel/`) when **Active** is ticked, **Start Date** is empty or on or before today, and **End Date** is empty or on or after today. Cards are ordered by **Priority** (highest first) and then by newest, and up to 20 are shown. Each card shows the title, the **Type** as a badge and up to three lines of **Content**. The badge is blue, green or red when **Color** is blue, green or red, and grey for any other colour. The home page does not read **Icon**. Only System Manager can create or change announcements; every user can read them.

## Related pages

- [Hotel Settings](hotel-settings.md): the other site-wide hotel configuration.
