---
title: Accessing the web app and the mobile app
order: 50
---

Coale GuardaOps is used from three places: Desk for the back office, the web app at `/guardaops` and the Android app. This page explains how to reach each, what a user sees, and which screens exist.

## Desk

1. Log in at the site address (for example `http://127.0.0.1:8046` on the reference site).
2. Open `/app/guardforce-operations`, or choose the app on the Apps screen. The tile and workspace appear for the Administrator user, System Manager and the six GuardForce roles.
3. The workspace has shortcuts (Roster Schedule, Guard Deployment, Standby Pool, Occurrence, Guard Kit, Guard Asset Issue, Site Profitability, Billing Exceptions, Contract Expiry, Today's No-Shows, Critical Incidents), six number cards (Active Sites, Guards On Duty, Open Occurrences, No-Shows Today, Pending Asset Issues, Standby Available) and four charts (Daily Deployments, Occurrence Status Distribution, Deployment Status Distribution, Occurrences by Severity).

![Desk workspace](../images/desk-workspace-01-guardforce-operations.png)

## The web app (`/guardaops`)

A Vue single-page app served by the site and installable as a PWA (name and short name come from the manifest in `vite.config.js`, start URL `/guardaops`, standalone display).

- **Login.** The page `guardaops` injects the CSRF token and the logged-in user. A visitor who is not logged in is redirected to `/login?redirect-to=/guardaops`. The web app uses the normal Frappe session; it has no login screen of its own.
- **Top bar.** Dashboard, Roster, Incidents and Coverage links, plus a floating red **SOS** button on every screen.
- **Employee link.** Roster, check-in, incident and SOS calls resolve the person from **Employee.User ID**. Without it the server answers `No Employee record linked to your user account`.
- **Language.** Dates use `fr-FR` when the page or browser language starts with `fr`, otherwise `en-GB`.

### Screens in the reference build

The reference site's built bundle has these 8 routes (plus the root redirect). They were exercised on the reference site.

| Route | Screen | What it shows or does | Server calls |
|---|---|---|---|
| `/` | redirect | Goes to `/dashboard` | none |
| `/dashboard` | Today's Overview | Coverage %, total deployments, on duty, no-shows, active incidents; buttons My Roster, Report Incident | `api.mobile.get_coverage_dashboard` |
| `/roster` | My Roster | The guard's deployments for the next 7 days with status badge, Check In and Check Out | `api.mobile.get_my_roster`, `check_out` |
| `/checkin/:id` | Check In | One button, reads GPS, checks the geofence | `api.mobile.check_in` |
| `/occurrences` | Incidents | The 50 latest occurrences with severity, category, site, status | `frappe.client.get_list` on Occurrence |
| `/occurrences/new` | Report Occurrence | Site, post, category, severity, description | `api.mobile.report_occurrence` |
| `/coverage` | Coverage Dashboard | Overall coverage and totals for today | `api.mobile.get_coverage_dashboard` |
| `/sos` | SOS | Big red button and optional message | `api.mobile.send_sos` |

![Dashboard](../images/web-app-and-mobile-app-01-dashboard.png)

![My Roster](../images/web-app-and-mobile-app-02-roster.png)

![Check In](../images/web-app-and-mobile-app-03-check-in.png)

![Incidents](../images/web-app-and-mobile-app-04-incidents.png)

![Report Occurrence](../images/web-app-and-mobile-app-05-report-incident.png)

![Coverage](../images/web-app-and-mobile-app-06-coverage.png)

![SOS](../images/web-app-and-mobile-app-07-sos.png)

### Screens in the source but not in the reference build

The router in `frontend/src/router/index.js` defines 21 more routes. The reference site's bundle did not contain them, so they were not seen running; they are described from the source. Rebuild the bundle (see [Installation](installation.md)) to get them.

| Group | Routes |
|---|---|
| Core | `/profile`, `/team`, `/more`, `/reports` |
| Supervisor | `/supervisor`, `/attendance-review`, `/standby-pool` |
| Ops Manager | `/multi-site`, `/no-shows` |
| Reports | `/reports/deployment`, `/reports/reconciliation`, `/reports/hours`, `/reports/compliance` |
| Country Manager | `/national`, `/overview` |
| Regional Director | `/kpis`, `/escalations` |
| Admin | `/devices`, `/enrollment-audit`, `/sync`, `/audit`, `/config` |

Several of these are thin: **KPI Dashboard** shows fixed numbers (1,200+ guards, 24 sites, 94.2% coverage, 7 incidents), **National Summary** and parts of **Overview** are placeholders, and **Configuration** is read-only and depends on a DocType that does not exist (see [Settings and configuration](settings-and-configuration.md)). Treat them as unfinished. [Inference: from reading the page templates.]

The web router performs no role check; any logged-in user can open any route, and the data calls are protected only by Frappe permissions. The phone hides screens by role (below).

## The Android app

Native Kotlin app (minimum Android 8 / SDK 26). Full administration is in [Mobile app administration](../administration/mobile-app-administration.md); the user-facing flow is:

1. **Site address.** On first launch enter the site address. The app pings `/api/method/frappe.ping` and expects `pong`.
2. **Log in.** User and password go to `coale_guardaops.api.auth.mobile_login`; the app stores the API key pair encrypted on the phone. A login is valid for 8 hours on the phone.
3. **Menu by role.** The bottom navigation depends on the first GuardForce role of the user (see [Roles and permissions](roles-and-permissions.md)). Each item loads a web-app route inside the app (for example Guard: Home `/guardaops/dashboard`, Roster, SOS, Profile).
4. **Native screens.** Check-in and check-out (`CheckInActivity`, `CheckOutActivity`), incident reporting, face enrollment and verification, team, deployment and standby pool creation are native screens that call the same server methods.
5. **Permissions asked.** Location, camera, SMS, notifications and internet.

The guard's first login also registers the phone as a [Mobile Device](../reference/mobile-device.md) record, visible in Desk under **Biometrics & Devices**.

See [Check-in and check-out](../workflows/check-in-and-check-out.md) for what the guard does each shift.
