---
title: Hotel analytics
order: 130
---

The Hotel web app has five analytics pages under **Reports** in the sidebar. Each shows cards and charts for a period you choose. They read the same reservations, invoices and event bookings as the Desk reports, so their totals follow the figures in the [Occupancy Report](occupancy-report.md) and the [Daily Revenue Report](daily-revenue-report.md).

## Period controls

Every page has period buttons **7 Days**, **14 Days**, **30 Days** and **Custom**, a **From** and **To** date picker, and **Refresh**. The Occupancy page also has **Today** and **90 Days**. Choosing **Custom** lets you type or pick the two dates. If a page cannot load, it shows an error with **Try Again**.

## Occupancy Analytics (`/Hotel/reports/occupancy`)

- **Booking Trends** chart: Occupancy Rate, Revenue and RevPAR over the period.
- Cards: **Occupancy Rate**, **RevPAR** (revenue per available room), **ADR** (average daily rate), **Avg Length of Stay** and **Total Revenue** with the number of bookings.
- **Revenue by Room Type** chart and the **Room Type Revenue Breakdown** table (revenue, share and average rate per room type).
- Operational panels: room availability by housekeeping status (clean, dirty available rooms), booking patterns by day of the week, booking sources, housekeeping impact on occupancy and breakfast cost analysis.

## Revenue Report (`/Hotel/reports/revenue`)

- Cards: **Today's Revenue**, **Period Revenue** (with change against the previous period), **Year to Date** and **Outstanding**.
- Charts: **Daily Revenue** (revenue and invoice count), **Monthly Revenue**, **Payment Methods**, **Revenue Sources** (Rooms, F&B and Events) and a **Payment Status Summary**.
- A **Top Customers** table and a revenue-by-room-type chart.

## Guest Analytics (`/Hotel/reports/guests`)

- Cards: **Total Guests**, **New This Period**, **Active (30 Days)** and **Avg Revenue/Guest**.
- Charts: **Guest Acquisition Trend** (new against returning guests), **Guest Segments**, **Guest Nationalities**, **Hourly Check-in Distribution**, guest distribution by floor and wing, room-type preferences by segment, and a guest retention analysis.
- **Top Guests by Revenue** table.

## Performance KPIs (`/Hotel/reports/kpis`)

- Cards: **Occupancy Rate**, **RevPAR**, **ADR** and **Total Revenue**, each with its change against the previous period.
- **KPI Trends** chart of occupancy, RevPAR and ADR.
- Panels: **Operational** (Total Rooms, Rooms Sold, Pending Maintenance), **Financial** (Avg Booking Value, Profit Margin) and **Customer Experience** (Repeat Guest Rate, Repeat Guests, Total Guests for the period).
- A **KPI Targets** table compares each KPI with its target.

## Events Analytics (`/Hotel/reports/events`)

- Cards: **Total Events**, **Total Revenue**, **Material Costs**, **Gross Margin**, **Avg Event Value** and **Outstanding**.
- Charts: **Monthly Event Trends**, **Events by Type**, a **Status Breakdown** and **Material Cost by Event Type**.
- **Hall Utilization** table, **Top Events by Revenue**, and a **Commission Analysis** with **Total Commission** and **Events with Commission**. Events come from [Event Bookings](../reference/event-booking.md); see [Events and banquets](../workflows/events-and-banquets.md).

## Export

These pages are for viewing and printing from the browser. To export rows, use the Desk reports linked above.

> **Unverified:** no screenshots of these pages are included, because on the sample site they display the totals of the whole database and not only sample records.

See also [Daily operations report](../workflows/daily-operations-report.md).
