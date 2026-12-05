---
title: Occupancy Report
order: 100
---

The Occupancy Report counts how many rooms were occupied each day, and lists the stays behind the numbers by room, by stay or by guest. It reads [Hotel Reservations](../reference/hotel-reservation.md) and [Hotel Rooms](../reference/hotel-room.md).

**Open it:** `/desk/query-report/Occupancy Report`. **Roles:** System Manager, Hotel Manager, Hotel Reception, Accounts Manager.

## Filters

| Filter | Meaning |
|---|---|
| **From Date** | First day of the period (default: first day of the current month). |
| **To Date** | Last day of the period (default: today). |
| **View** | **Daily Summary**, **By Room**, **Guest Stays** or **Guest Report**. |
| **Guest** | Limit to one guest. |
| **Reservation Status** | **Checked In** or **Checked Out**. Left empty, both are counted. |
| **Room Type** | Limit to one room type. |
| **Floor** | Limit to one floor (text). |
| **Room Check-in Status** | **All Rooms**, **With Check-ins** or **Without Check-ins**. Shown for **By Room** only. |

`Please set From Date and To Date` and `From Date cannot be after To Date` are shown when the dates are missing or reversed.

## Columns and how the numbers are calculated

Only reservations that are **Checked In** or **Checked Out** are counted unless you filter by status.

**Daily Summary** has one row per day: **Date**, **Total Rooms**, **Occupied**, **Available**, **Occupancy %**, **Total Guests**, **Check-ins**, **Check-outs** and **Room Revenue**.

- **Total Rooms** is the number of rooms whose status is not Out of Order.
- A reservation occupies a day when its arrival date is on or before that day and its departure date is after it. Each such reservation adds its number of rooms (one when not set) to **Occupied**.
- **Occupancy %** is **Occupied** divided by **Total Rooms**, times 100, to one decimal.
- **Total Guests** is adults plus children.
- **Room Revenue** is the reservation's invoiced amount (its total amount when there is no invoice) divided by its number of nights, summed for the day.

**By Room** is a tree: each room, with its stays beneath it. Columns: **Room / Guest**, **Room Type**, **Reservation**, **Actual Check-in**, **Actual Check-out**, **Checked-in By**, **Nights**, **Amount**, **Paid**, **Balance**, **Payment Mode**, **Received By** and **Status**.

**Guest Stays** has one row per stay: **Guest**, **Reservation**, **Room**, **Room Type**, **Check-in**, **Check-out**, **Nights**, **Adults**, **Children**, **Status** and **Amount**.

**Guest Report** has one row per guest: **Guest**, **Guest Name**, **Total Stays**, **Total Nights**, **Rooms Used**, **Room Types**, **Last Check-in**, **Last Check-out**, **Current Status**, **Reservation Amt** and **Invoiced Amt**.

**Charts:** a stacked bar of occupied and available rooms for Daily Summary; **Amount** and **Paid** for the first 20 rows of By Room; **Stays** and **Nights** for the first 20 rows of Guest Report.

![Occupancy Report in Daily Summary view for three days with the occupied and available chart](../images/occupancy-report-01-daily-summary.png)

## Export

Use **Actions > Export** (CSV or Excel) or the print icon in the report toolbar. For the web-app version of these figures, with trend charts, see [Hotel analytics](hotel-analytics.md).

See also [Check-in](../workflows/check-in.md), [Check-out and folio invoicing](../workflows/check-out-and-folio-invoicing.md) and [Daily Revenue Report](daily-revenue-report.md).
