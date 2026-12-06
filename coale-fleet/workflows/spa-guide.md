---
title: Web app guide
order: 420
---

Find your way around the Coale Fleet web app (the Vue single-page app at `/coale-fleet`): sign-in, the sidebar, the home page and what each screen does.

## Sign in

Open `https://<your-site>/coale-fleet`. The app asks the server who you are (`frappe.auth.get_logged_user`) and then loads your user record. If you are not signed in, it sends you to `/login?redirect-to=...` and brings you back to the page you asked for after you sign in. Access, first-run setup and the roles that may use the server methods are in [Frontend access](../getting-started/frontend-access.md) and [Roles and permissions](../getting-started/roles-and-permissions.md).

The router has no role check of its own. Every screen can be opened by any signed-in user, and the server decides what the user may read and change. A user outside the fleet roles gets `Not permitted` from the API calls the page makes.

## Sidebar

The sidebar groups the screens:

| Group | Entries |
|---|---|
| (top) | Dashboard |
| Fleet Management | Fleet Hub, Alerts |
| Fuel | Fuel Hub, Tank Calibration Charts |
| Maintenance | Maintenance Hub |
| Tyre Management | Tyre Hub, Tyre Retread Management |
| Trip Management | Trip Hub, Trip Reports |
| Telematics | Live Tracking |
| Reports | Fuel Reconciliation, Maintenance |
| System | Settings |

The **Collapse** control at the bottom folds the sidebar to icons. On narrow screens the sidebar behaves differently; see [Web app on phones and tablets](mobile-spa.md).

## Home page

The Dashboard opens with four stat cards above the lists shown here.

![Web app home page showing the Recent Trips list, Quick Actions and Recent Events](../images/spa-guide-01-home.png)

| Card | Meaning |
|---|---|
| Total Vehicles | Number of Vehicle records (`Fleet size`) |
| Active Drivers | Drivers with the status Active (`Currently available`) |
| Active Trips | Trips with the status In Progress (`In progress`) |
| Recent Events | Telematics Events from the last 24 hours (`Last 24 hours`) |

Below the cards:

- **Recent Trips**, with **View All**.
- **Quick Actions**: **New Trip**, **Add Driver**, **Fuel Entry**, **Work Order** and **View all settings**.
- **Recent Events**: the latest telematics events.
- **Active Drivers** and **Vehicles** lists.

The page reads the standard list and count methods, so each number follows the records the signed-in user may read.

## Screens

The sidebar entries open hubs and list screens; records open on detail pages, and `/new` addresses open the creation form as a dialog over the screen you came from.

| Area | Route | What it does |
|---|---|---|
| Fleet | `/fleet` | Fleet Hub with tabs for vehicles and drivers (`/vehicles/<name>`, `/drivers/<name>` detail pages) |
| Driver performance | `/driver-behavior-logs`, `/driver-badges`, `/coaching-sessions`, `/driver-performance-reviews` | Lists and detail pages for the matching DocTypes |
| Fuel | `/fuel-management`, `/tank-calibration-list`, `/fuel-reconciliation-list` | Fuel Hub, tank calibration charts and reconciliation records; detail pages under `/fuel/<id>`, `/fuel-pumps/<id>`, `/tank-calibration/<id>`, `/fuel-reconciliation/<id>` |
| Fuel reconciliation run | `/fuel-reconciliation` | Starts a reconciliation for a period |
| Maintenance | `/maintenance`, `/maintenance-dashboard` | Maintenance Hub and the maintenance dashboard; `/work-orders/<id>`, `/inspections/<id>` |
| Tyres | `/tyre-management`, `/tyre-retread-list` | Tyre Hub and retread list; `/tyres/<id>`, `/tyre-movements/<id>`, `/tyre-inspections/<id>`, `/tyre-config/<id>`, `/tyre-retread/<name>` |
| Trips | `/trip-management`, `/trips`, `/trip-reports` | Trip Hub, trip list and the report tabs described in [SPA and API reports](../reports/spa-and-api-reports.md); `/trips/<id>`, `/routes/<id>`, `/locations/<id>` |
| Incidents | `/breakdowns`, `/accidents`, `/insurance`, `/damage-assessments`, `/regions`, `/expenses` | Lists and detail pages |
| Alerts | `/alerts`, `/alerts/<id>` | Open [Fleet Alerts](../reference/fleet-alert.md) with **Acknowledge** and **Resolve** |
| Telematics | `/live-tracking`, `/devices/<IMEI>`, `/events/<id>` | See [Live tracking](live-tracking.md) |
| Settings | `/settings` | Application settings |

All routes are served under `/coale-fleet`. The Home page links **View All** for Active Drivers and Vehicles to `/drivers` and `/vehicles`, which have no screen of their own; use the Fleet Hub tabs.

### Alerts

The Alerts screen calls `alerts_api.get_active_alerts` and lists the open and acknowledged alerts. **Acknowledge** and **Resolve** call `acknowledge_alert` and `resolve_alert`. The hourly job that raises alerts is described in [Scheduled jobs](../administration/scheduled-jobs.md).

### Fuel Reconciliation

The reconciliation run screen at `/fuel-reconciliation` calls `run_reconciliation` (needs write permission on Fuel Entry). The sidebar entry **Fuel Reconciliation** opens the list of reconciliation records. See [Daily Fuel Reconciliation](../reference/daily-fuel-reconciliation.md).

### Settings

The Settings screen has the tabs Google Maps API, General, Fleet, Notifications, Security, Integrations, Maintenance and Reporting. The Fleet tab saves to [Fleet Settings](../getting-started/fleet-settings.md) with the standard set-value call. The other tabs load and save through `get_settings` and `save_settings`, which write to the site configuration and accept the change only from a user with write access to Fleet Settings or the System Manager role; anyone else sees `Only System Managers or Fleet Managers can modify settings`.

Some buttons on the Settings screen, in the Live Tracking Devices tab and on the device page contact Ruptela when you press them. Use them only when you mean to run an import; see [Ruptela telematics](ruptela-telematics.md).

## Offline use

The web app has no service worker and keeps no offline queue. Mobile configuration values for sync are described in [Mobile app and offline sync](mobile-offline-sync.md).

## See also

- [Live tracking](live-tracking.md)
- [Web app on phones and tablets](mobile-spa.md)
- [Frontend developer guide](../developer/frontend.md)
- [Frontend access](../getting-started/frontend-access.md)
