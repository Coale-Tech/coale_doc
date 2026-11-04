---
title: Client sites and guard posts
order: 10
---

A **Client Site** is a place where the firm guards a customer's premises under a contract. It holds the GPS position and geofence radius used at check-in, the contract dates and value, the client's notification preference, contacts, and the list of **Guard Posts** (a gate, a reception, a patrol) with headcount and billing rates. Every roster, deployment, incident and report refers to a site.

## Goal

Create a site that is ready for rostering: location, geofence, posts with rates, contacts and notification level.

## Prerequisites

- A **Company** and a **Customer** (ERPNext) exist. Both are required on the site.
- Shift Types exist if posts will carry a default shift.
- Role: GuardForce Ops Manager or Admin (create/write). Supervisors, Guards, Country Managers and Regional Directors can read. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Steps

1. Open **GuardForce Operations > Sites & Teams > Client Site** (`/app/client-site`) and click **Add Client Site**. The site is named after **Site Name** (`field:site_name`), which must be unique.
2. Fill **Company** and **Customer**; choose an **Address** if one exists; keep **Status** `Active` (other values: `Suspended`, `Closed`).
3. In the GPS section set **Latitude**, **Longitude** and **Geofence Radius (meters)** (default 200). Coordinates are required for the geofence to work; with no coordinates the check-in distance test is skipped.
4. Enter the contract: **Contract Start Date**, **Contract End Date**, **Contract Value**, **Contracted Daily Hours**, **Contracted Posts Count**, **SLA Response Time (minutes)** and **SLA Document**. **Contract Status** is read-only and is computed on save.
5. Set **Client Notification Level**: `All`, `High and Critical`, `Critical Only` or `None` (default). This decides which occurrences e-mail the client; see [Incidents](incidents-and-sla-notifications.md).
6. Set **Special Requirements**. A **Supervisor PIN** (password field) can be stored for the supervisor override at face check; see [Biometric consent and face verification](biometric-consent-and-face-verification.md).
7. In the **Guard Posts** table add one row per post: **Post Name** (required), **Shift Type**, **Required Headcount** (default 1), **Billing Type** (`Hourly`, `Monthly`, `Per-Shift`), **Standard Rate**, **Negotiated Rate**, **Overtime Rate**, **Required Skills**, **Is Armed**.
8. In the **Site Contacts** table add contacts: **Contact Name** (required), **Email**, **Phone**, **Role**, **Receives Notifications** (default on).
9. Save.

![Client Site form, top](../images/client-site-01-form-part1.png)

![Client Site form, bottom](../images/client-site-01-form-part2.png)

![Guard Posts grid](../images/guard-post-01-posts-grid.png)

![Site Contacts grid](../images/site-contact-01-contacts-grid.png)

![Client Site list](../images/client-site-03-list.png)

Field details: [Client Site](../reference/client-site.md), [Guard Post](../reference/guard-post.md), [Site Contact](../reference/site-contact.md).

## What the system does

- **On save** (`ClientSite.validate`): computes **Contract Status**. No end date gives `Active`; an end date in the past gives `Expired`; 90 days or fewer to the end gives `Expiring`; otherwise `Active`.
- **Form header**: the indicator is green for Active, orange for Suspended, grey for Closed. The form has dashboard links to Guard Deployment, Roster Schedule, Standby Pool and Occurrence. When coordinates exist a **View Site on Map** button opens Google Maps at the position. A headline alert says "Contract has expired!" (red) or "Contract expires on <date>" (orange, within 30 days).
- **Translation**: on every save the `special_requirements` text is queued for automatic English/French translation ([Translation](../administration/translation.md)).
- **Reads elsewhere**: the check-in method reads the coordinates and radius; the daily coverage job reads each Active site's posts and headcount; billing reads post rates; occurrence e-mails read the contacts; the Android site screen shows the SLA minutes.

## Verify

1. Reopen the site: **Contract Status** matches the end date.
2. Click **View Site on Map**: the pin is at the right place.
3. Run the [Contract Expiry](../reports/contract-expiry.md) report: the site is listed when inside the threshold.
4. Open the [Forward Deployment Plan](../reports/forward-deployment-plan.md) after rostering to confirm posts match.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Guard checks in from far away without refusal | Latitude or longitude empty | Fill both; check the sign (southern latitudes are negative) |
| Guards at the gate are refused with `You are <n>m from the site` | Radius too small for the gate position or coordinates wrong | Adjust **Geofence Radius (meters)** or move the pin; see [Check-in and check-out](check-in-and-check-out.md) |
| Client gets no e-mail | Level `None`, no contact with **Receives Notifications** and an e-mail, or no outgoing e-mail account | See [Notifications](../administration/notifications.md) |
| Daily coverage never reports gaps | Site status not `Active` or no posts | Set status and add posts |
| Contract shows `Expired` unexpectedly | **Contract End Date** in the past | Correct the date; save to recompute |
