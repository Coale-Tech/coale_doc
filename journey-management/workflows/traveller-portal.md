---
title: Traveller Portal Use
order: 70
---

This page walks through the traveller portal (JourneyGuard, `/journeyguard`) as a traveller would use it: sign in, find a journey, check in, read briefings, find emergency numbers, press SOS and view the profile. For each page it says what the code is meant to do and what happens today on a Frappe 16.26.3 site. How the portal is built is in the [developer page](../developer/portal.md).

## Goal

Let a traveller on a live journey check in, reach help and see their journey details from a phone.

## Prerequisites

- The portal is built and deployed (`yarn install`, `yarn build`, `bench build --app journey_management`); see [Installation](../getting-started/installation.md).
- The person has a User, a Contact, a Traveler Profile and a Client Travelers row on the journey; see [Traveller portal access](../getting-started/traveller-portal-access.md).
- The journey is submitted and its **Journey Status** is *In-Progress* (needed for check-in).

**Read this first.** On the sandbox only the **Check-in** page can work for a non-administrator; all other pages show an error or an empty state because of the defects in the table at the end. Do not give the portal to travellers until they are fixed, or use the Desk alternatives given in each step.

## Steps

### 1. Sign in

Open `https://<site>/journeyguard`. Guests are sent to `/login`; sign in, then open `/journeyguard` again. The top bar shows **JourneyGuard**, a red **SOS** pill and **Profile**.

### 2. My Journeys (`/journeyguard/journeys`)

Intended: a list of the traveller's journeys with tabs **All, Upcoming, Active, Completed**, each card showing title, risk rating and dates.

![Portal journeys on desktop](../images/portal-desktop-01-journeys.png)

Today: **No journeys found**. The page asks the server for the fields `start_date` and `end_date`, which Journey Plan does not have (`departure_date` and `return_date` are the real ones), and the server answers `Field not permitted in query: start_date`. Desk alternative: the Journey Plan list.

### 3. Journey Detail (`/journeyguard/journeys/<id>`)

Intended: tabs **Overview, Itinerary, Team, Briefings** and a button to the check-in page.

![Portal journey detail](../images/portal-desktop-07-journey-detail.png)

Today: **Failed to load journey details.** for every user except Administrator (`AttributeError: module 'frappe' has no attribute 'has_role'` raised by `get_journey_tracking`), and even when it loads, the template reads keys the API does not return. Desk alternative: the Journey Plan form, and the TRM Command Center for staff.

### 4. Check in (`/journeyguard/journeys/<id>/checkin`)

1. Open the journey's check-in page. The round **Check In** button is idle.
2. Tap it. The browser asks for location permission; allow it (high accuracy, 10 seconds).
3. The page calls `journey_management.api.tracking.checkin` with the journey and coordinates. On success it shows the time and, if the position is outside an Inclusion zone or inside an Exclusion zone of the journey, a **geofence breach warning** for each breach (zone, type, distance).

![Portal check-in](../images/portal-desktop-02-check-in.png)

What the server does: validates the coordinates and the journey status (`In-Progress` only), updates **Last Check-in** and **Last Known Location** on the journey (a normal check-in adds no comment), evaluates geofences and, for each breach, adds an Info comment, an Error Log entry and an SMS to TRM Managers and Security Officers. See [Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md).

Errors shown on the page: `Location permission denied. Please enable GPS access.`, `Location unavailable. Please check your GPS settings.`, `Location request timed out. Please try again.`, or the server message (for example the In-Progress rule).

### 5. Briefings (`/journeyguard/briefings`)

Intended: the assigned briefings; tap one to read it and **Acknowledge Briefing**.

![Portal briefings](../images/portal-desktop-03-briefings.png)

Today: the empty state **No briefings assigned**, because the page queries `briefing`, `status` and `contact` on Briefing Assignment (the real fields are `traveler_briefing`, `acknowledged`, `assigned_to`) and reads a DocType called `Briefing` (the real one is Traveler Briefing). Desk alternative: tick **Acknowledged** on the Briefing Assignment; see [Briefings and training](./briefings.md).

### 6. Emergency numbers (`/journeyguard/emergency`)

Intended: numbers by destination with call buttons, cached for offline use.

![Portal emergency numbers](../images/portal-desktop-04-emergency.png)

Today: **Failed to load contacts. Showing cached data if available.** (the page requests fields `contact_name`, `phone_number`, `type`, which Emergency Number does not have; it also has no permission). A fixed hotline card at the top is a hard-coded label and number in the page source, shown whatever the data is.

### 7. SOS (`/journeyguard/sos`)

Intended: tap the red button, tap again within 5 seconds to confirm; the app gets the position (5 seconds) and sends the alert, and if there is no GPS it sends the SOS anyway with coordinates 0, 0.

![Portal SOS](../images/portal-desktop-05-sos.png)

Today: the page always sends an empty journey name, so the server answers `Journey Plan  does not exist.` and **no SOS is raised from the portal**. The server API works when called with a journey name; how it behaves is in [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md). Advise travellers to phone the control room.

### 8. Profile (`/journeyguard/profile`)

Intended: the traveller's profile (name, nationality, languages, masked passport) with editing and **Sign out**.

![Portal profile showing the load error](../images/portal-desktop-06-profile.png)

Today: **Failed to load profile. Please try again.** (the page filters Traveler Profile on a field `email`, which does not exist; `Field not permitted in query: email`). This screenshot shows the failure, not a working page. Desk alternative: Traveler Profile.

### 9. On a phone

The pages are laid out for a narrow column (the mobile screenshots are 390 by 844 pixels); a browser may offer to install the portal as an app.

![Portal journeys on a phone](../images/portal-mobile-01-journeys.png)

## What happens in the background

Every portal call is an ordinary `POST /api/method/...` with the CSRF token, executed with the user's permissions. The service worker, the offline SOS queue and the manifest icons are present in the source but not wired up (no registration code, no icon files); see the [developer page](../developer/portal.md#offline-and-installability).

## Verify

- Open `/journeyguard/journeys/<id>/checkin` for an In-Progress journey and tap **Check In** from a browser that allows location. Afterwards the journey's **Last Check-in** in Desk is the new time.

  [INFERENCE: the success path writes to the journey and was not run for this documentation.]

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Check-in: `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.` | `journey_status` is not In-Progress | Set it on the journey before submission |
| `Latitude must be between -90 and 90.` | Bad coordinates from the device or test | Retry with valid GPS |
| `You do not have permission to submit an SOS for this Journey Plan.` / `... check in ...` | User not linked to the journey | Complete the Contact-User link and the Client Travelers row |
| `AttributeError ... has_role` | Known issue in `tracking.py` | See [Troubleshooting](../administration/troubleshooting.md#1-attributeerror-module-frappe-has-no-attribute-has_role) |
| Empty or failed pages | Field mismatch and permissions | Table above; [Troubleshooting](../administration/troubleshooting.md#4-portal-pages-that-cannot-load-their-data) |
| Stale page after a rebuild | Cached assets | `bench build --app journey_management`, hard reload |

## Related pages

- [Traveller portal access](../getting-started/traveller-portal-access.md)
- [Traveller portal (developer)](../developer/portal.md)
- [Check-ins and geofence tracking (developer)](../developer/check-ins-and-geofences.md)
