---
title: Banquet Hall
order: 20
---

A Banquet Hall is a bookable venue: a hall, conference room, ballroom or outdoor area with a capacity, hourly and daily rates, opening hours, facilities and dates when it is closed. Every day of an [Event Booking](event-booking.md) names one hall, and the hall's capacity, opening hours, existing bookings and blackout dates decide whether that day can be booked. Halls are managed in the web app at **Events > Banquet Halls** (`/Hotel/banquet-halls`) or in the Desk. See [Events and banquets](../workflows/events-and-banquets.md) for the booking process.

![Banquet Hall form for a garden pavilion with capacity, rates, facilities, operating hours and a blackout date](../images/banquet-hall-02-form.png)

![Banquet Hall list showing the sandbox hall](../images/banquet-hall-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Hall Name | `hall_name` | Data | Yes | Unique. |
| Hall Type | `hall_type` | Select | Yes | Options: `Banquet Hall`, `Conference Room`, `Ballroom`, `Outdoor Venue`, `Meeting Room`, `Wedding Hall`. |
| Location/Floor | `location` | Data | No | Where the hall is, for example "Garden level". |
| Maximum Capacity | `capacity` | Int | Yes | Number of guests the hall holds. Must be greater than 0. |
| Is Active | `is_active` | Check | No | Default `1`. Only active halls are offered when you pick a hall for an event day. |
| Description | `description` | Text | No |  |
| **Facilities & Amenities** *(section break)* | | | | |
| Facilities | `facilities` | Table | No | Rows of **Banquet Hall Facility**. |
| **Pricing & Booking Rules** *(section break)* | | | | |
| Base Hourly Rate | `base_hourly_rate` | Currency | No | Tax-inclusive price for one hour. Must be greater than 0 when set. |
| Base Daily Rate | `base_daily_rate` | Currency | No | Tax-inclusive price for a full day (8 hours or more). |
| Minimum Booking Hours | `minimum_booking_hours` | Int | No | Default `2`. Shorter bookings are refused. |
| Setup Time (Hours) | `setup_time_hours` | Float | No | Default `1`. Blocked before each event. |
| Cleanup Time (Hours) | `cleanup_time_hours` | Float | No | Default `1`. Blocked after each event. |
| Weekend Surcharge (%) | `weekend_surcharge_percent` | Percent | No | Default `25`. Added on Saturday and Sunday. |
| Peak Season Surcharge (%) | `peak_season_surcharge_percent` | Percent | No | Default `30`. Added for events in June, July, August and December. |
| Last Renovation Date | `last_renovation_date` | Date | No |  |
| Next Maintenance Date | `next_maintenance_date` | Date | No |  |
| **Images** *(section break)* | | | | |
| Hall Images | `images` | Attach Image | No |  |
| **Availability & Scheduling** *(section break)* | | | | |
| Operating Hours | `operating_hours` | Table | No | Rows of **Banquet Hall Operating Hours**. |
| Blackout Dates | `blackout_dates` | Table | No | Rows of **Banquet Hall Blackout Date**. |
| **Restrictions & Policies** *(section break)* | | | | |
| Max Decoration Hours Before Event | `max_decoration_hours` | Int | No | Default `24`. |
| Noise Restrictions | `noise_restrictions` | Text | No |  |
| Parking Spaces Available | `parking_available` | Int | No |  |
| Catering Required | `catering_required` | Check | No | Default `0`. |
| Alcohol Allowed | `alcohol_allowed` | Check | No | Default `1`. |
| Outside Catering Allowed | `outside_catering_allowed` | Check | No | Default `0`. |
| Pets Allowed | `pet_allowed` | Check | No | Default `0`. |
| Smoking Allowed | `smoking_allowed` | Check | No | Default `0`. |

## Child table: Facilities (`facilities`, DocType Banquet Hall Facility)

Each row is one item or service that comes with the hall, such as a sound system, stage or set of furniture, with its quantity and any extra charge.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Facility Name | `facility_name` | Data | Yes |  |
| Facility Type | `facility_type` | Select | Yes | Options: `AV Equipment`, `Furniture`, `Decorations`, `Kitchen Equipment`, `Lighting`, `Sound System`, `Stage`, `Dance Floor`, `Other`. |
| Quantity | `quantity` | Int | No | Default `1`. |
| Is Available | `is_available` | Check | No | Default `1`. |
| Additional Cost | `additional_cost` | Currency | No | Extra charge for using the facility. |

## Child table: Operating Hours (`operating_hours`, DocType Banquet Hall Operating Hours)

Each row sets the opening and closing time of the hall for one weekday, or marks that weekday as closed. A weekday with no row has no time restriction.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Day of Week | `day_of_week` | Select | Yes | Options: `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday`. |
| Opening Time | `opening_time` | Time | No |  |
| Closing Time | `closing_time` | Time | No |  |
| Is Closed | `is_closed` | Check | No | Default `0`. |

## Child table: Blackout Dates (`blackout_dates`, DocType Banquet Hall Blackout Date)

Each row is a date on which the hall cannot be booked, for example a renovation day or a public holiday. A recurring row applies to the same day and month every year.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Blackout Date | `blackout_date` | Date | Yes |  |
| Reason | `reason` | Data | No | Shown in the availability message. |
| Is Recurring Annually | `is_recurring` | Check | No | Default `0`. |

## Naming, structure and links

Module `hoteli`. Naming: `field:hall_name`. Track changes is on (version history). Title field `hall_name`. Default sort `modified` DESC.

`Banquet Hall Facility`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC.

`Banquet Hall Operating Hours`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC.

`Banquet Hall Blackout Date`: Module `hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Default sort `modified` DESC.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

**On save (validate):**

- Capacity must be positive: `Capacity must be greater than 0`. A non-numeric value gives `Invalid capacity value. Please enter a valid number`.
- The hourly rate, when entered, must be positive: `Base hourly rate must be greater than 0`. A non-numeric value gives `Invalid base hourly rate. Please enter a valid number`.
- Minimum booking hours must be positive: `Minimum booking hours must be greater than 0`. A non-numeric value gives `Invalid minimum booking hours. Please enter a valid number`.
- In each operating-hours row with both times, the closing time must be later than the opening time: `Closing time must be after opening time for {day}`.
- Empty minimum booking hours, setup time and cleanup time are set to 2, 1 and 1.

**After save:** when **Is Active** is cleared, every facility row is marked **Is Available** = 0.

**Availability check.** The hall is tested for a date, start time, end time and number of guests, in this order. The first failing test returns its message:

1. The hall does not exist or is not active.
2. Capacity: `Hall capacity ({capacity}) is less than expected guests ({guests})`.
3. Minimum hours: `Booking duration ({hours}h) is less than minimum required ({minimum}h)`.
4. Closed day: `Hall is closed on {weekday}` (an operating-hours row with **Is Closed**).
5. The booking starts before opening time or ends after closing time on that weekday.
6. Conflict with another booking: `Conflicts with existing booking '{event name}' ({booking}) from {start} to {end}`. Only submitted bookings with status Confirmed or In Progress count, and the setup and cleanup times are added around them.
7. Blackout: `Hall is blocked on this date: {reason}`. A recurring row matches on month and day.

Event Booking runs the same check for every event day when you save, and refuses a day with `Day {n}: Selected hall {hall} is not available - {reason}`.

**Rate calculation.** The hourly and daily rates already include tax:

- Duration shorter than the minimum booking hours returns `Minimum booking hours is {n}`.
- A duration of 8 hours or more uses the daily rate when one is set; otherwise the amount is the hourly rate multiplied by the hours.
- On Saturday or Sunday the weekend surcharge percentage is added; in months 6, 7, 8 and 12 the peak surcharge percentage is added (both apply when both match).
- The tax rate comes from the tax settings; the net amount is the total divided by one plus the tax rate, and the difference is the tax.

For example, a 4-hour weekday booking in March of a hall with a rate of 5,000 per hour is 20,000 including tax.

**Desk form buttons.** **Check Availability** and **Calculate Rate** ask for the event date and times and show the results above; **View Facilities** lists the facility rows that are marked available.

## Related pages

- [Events and banquets](../workflows/events-and-banquets.md): creating halls, checking availability and taking bookings.
- [Event Booking](event-booking.md): the booking that uses a hall for each event day.
- [Hotel Settings](hotel-settings.md).
