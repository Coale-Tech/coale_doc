---
title: Web frontend
order: 30
---

The web app is a Vue 3 single-page application built with Vite and the `frappe-ui` component library. It is served by Frappe at `/guardaops` and is also the surface the Android app was originally designed to wrap. This page covers the structure, every route, the server methods each screen uses, and which screens exist in the build deployed on the sandbox site.

## Stack and layout

| Item | Value |
|---|---|
| Framework | Vue 3.5, vue-router 4, pinia, `frappe-ui` 0.1.x, Tailwind CSS 3, `vite-plugin-pwa` |
| Source | `frontend/` in the app repository |
| Entry | `frontend/src/main.js` (registers pinia, the router and `FrappeUI`; sets the resource fetcher to `frappeRequest`) and `App.vue` |
| Pages | `frontend/src/pages/*.vue` (30 files) |
| Router | `frontend/src/router/index.js`, history mode with base `/guardaops` |
| State | `frontend/src/data/session.js`: `user` from `window.frappe_user`, `isLoggedIn` true unless the user is empty or `Guest` |
| Locale helper | `frontend/src/composables/useLocale.js` (`fr-FR` if the page or browser language starts with `fr`, else `en-GB`) |
| Build output | `coale_guardaops/public/frontend/` (hashed bundles, `index.html`, PWA manifest and service worker) |
| HTML entry | `coale_guardaops/www/guardaops.html` (copied from the build by `yarn copy-html-entry`) |

`App.vue` draws a black top bar with links to Roster, Incidents and Coverage, the routed page in a `max-w-lg` column, and a floating red **SOS** button on every screen that links to `/sos`.

## Authentication and context

The page is rendered by Frappe, not by Vite, so the user is known on first paint: `www/guardaops.py` puts `csrf_token` and `frappe_user` into the template, which sets `window.csrf_token` and `window.frappe_user`. The router's `beforeEach` guard sends a guest to `/login?redirect-to=/guardaops`. Server calls go through `frappe-ui` (`createResource`, `frappe.call`) with the session cookie and CSRF token.

There is no role gate in the router: all routes are open to any logged-in user. The role headings in the router file (Supervisor, Ops Manager and so on) only describe the intended audience and the Android navigation (see [Mobile app](mobile-app.md)). The server's methods do not check roles either (see [API reference](../administration/api-reference.md)).

## Routes and screens

29 routes plus one redirect (`/` goes to `/dashboard`), and one component (`EscalationFeed.vue`) that no route uses. **In sandbox build** marks screens present in the deployed bundle on the sandbox site (the built assets there contain only these chunks: Dashboard, MyRoster, CheckIn, Occurrences, NewOccurrence, Coverage and SOS, plus the main bundle with the router; all other routes would not load).

| Path | Screen file | In sandbox build | Server calls |
|---|---|---|---|
| `/dashboard` | `Dashboard.vue` | Yes | `api.mobile.get_coverage_dashboard` |
| `/roster` | `MyRoster.vue` | Yes | `api.mobile.get_my_roster`, `api.mobile.check_out` |
| `/checkin/:id` | `CheckIn.vue` | Yes | `api.mobile.check_in` (browser geolocation; on failure shows the server message or `Check-in failed. You may be outside the geofence.`) |
| `/occurrences` | `Occurrences.vue` | Yes | `frappe.client.get_list` on Occurrence |
| `/occurrences/new` | `NewOccurrence.vue` | Yes | `frappe.client.get_list` on Client Site, `api.mobile.report_occurrence` |
| `/coverage` | `Coverage.vue` | Yes | `api.mobile.get_coverage_dashboard` |
| `/sos` | `SOS.vue` | Yes | `api.mobile.send_sos` |
| `/profile` | `Profile.vue` | No | `frappe.client.get_list` on Employee and Guard Face Enrollment |
| `/team` | `Team.vue` | No | `frappe.client.get_list` on Employee, Guard Team, Guard Deployment |
| `/more` | `More.vue` | No | none (menu) |
| `/reports` | `Reports.vue` | No | none (menu) |
| `/supervisor` | `SupervisorDashboard.vue` | No | `get_coverage_dashboard`, `api.reports.get_reconciliation_report`, `api.reports.approve_replacement` |
| `/attendance-review` | `AttendanceReview.vue` | No | `frappe.client.get_list` on Face Verification Log |
| `/standby-pool` | `StandbyPool.vue` | No | `frappe.client.get_list` on Standby Guard |
| `/multi-site` | `MultiSiteCoverage.vue` | No | `frappe.client.get_list` on Client Site, `get_coverage_dashboard` |
| `/no-shows` | `NoShowTracker.vue` | No | `frappe.client.get_list` on Guard Deployment |
| `/reports/deployment` | `DeploymentReport.vue` | No | `api.reports.get_deployment_report` |
| `/reports/reconciliation` | `ReconciliationReport.vue` | No | `api.reports.get_reconciliation_report` |
| `/reports/hours` | `HoursSummary.vue` | No | `api.reports.get_hours_summary` |
| `/reports/compliance` | `MonthlyCompliance.vue` | No | `api.reports.get_hours_summary` (not `get_monthly_compliance`) |
| `/national` | `NationalSummary.vue` | No | none: shows national coverage 0% and an empty site ranking (refs initialised to 0 and an empty list, never filled) |
| `/overview` | `Overview.vue` | No | `get_coverage_dashboard`, `frappe.client.get_list` on Client Site |
| `/kpis` | `KPIDashboard.vue` | No | none: static placeholder numbers hard-coded in the template (Total Guards 1,200+, Active Sites 24, Avg Coverage 94.2%, Open Incidents 7) |
| `/escalations` | `Escalations.vue` | No | `frappe.client.get_list` on Occurrence |
| `/devices` | `DeviceManagement.vue` | No | `frappe.client.get_list` on Mobile Device |
| `/enrollment-audit` | `EnrollmentAudit.vue` | No | `frappe.client.get_list` on Guard Face Enrollment |
| `/sync` | `SyncManagement.vue` | No | `frappe.client.get_list` on Offline Sync Log |
| `/audit` | `AuditTrail.vue` | No | `frappe.client.get_list` on Activity Log |
| `/config` | `Config.vue` | No | `frappe.client.get_list` on a Settings DocType under the product's older name, which does not exist in the app (the mobile API refers to "GuardForce Settings"; neither is defined) |

`NationalSummary.vue` and `KPIDashboard.vue` make no server call: the first never populates its data and the second shows fixed example figures. Do not present either as live data. The Android app's Overview and KPI screens do call `api.dashboard.get_national_overview`.

The `frappe.client.get_list` calls respect Frappe's permission system, so a Guard who opens an admin screen sees only what the role's DocType permissions allow (usually an error or an empty list).

## Developing

```bash
cd apps/coale_guardaops/frontend
yarn install
yarn dev        # Vite on port 8082, proxy to the bench site
yarn build      # vite build --base=/assets/coale_guardaops/frontend/ && copy index.html to www/guardaops.html
```

`vite.config.js` sets the dev server port to 8082 with `allowedHosts: true`, a proxy generated from the bench configuration (`getProxyOptions`), and the `frappe-ui` Vite plugin with `lucideIcons: true` and the HTML entry path `coale_guardaops/www/guardaops.html`. The PWA plugin (`registerType: autoUpdate`) generates `manifest.webmanifest` (name and short name from the product's older brand name, theme colour `#1a1a1a`, standalone display, start URL `/guardaops`, icons `icon-192.png` and `icon-512.png` under `public/images`) and `registerSW.js`.

After `yarn build`, run `bench build --app coale_guardaops` or `bench --site <site> clear-cache` so the new hashed files are served, and commit the output in `public/frontend/` and `www/guardaops.html`; the repository stores the build. The sandbox's deployed bundle is older than the source (seven screens against 30), so rebuild before documenting or testing a screen that is missing there.

## Adding a screen

1. Create `frontend/src/pages/<Name>.vue` using `createResource({ url: "coale_guardaops.api.<module>.<method>" })` or `frappe.call`.
2. Add a route in `router/index.js` using a lazy import, `() => import("@/pages/<Name>.vue")`.
3. Add navigation: a link in `More.vue`, and for the Android shell an entry in `RoleNavConfig.kt` if it must be in a role's bottom bar.
4. Use `__("text")` from `frappe-ui` for strings; add the French in `translations/fr.csv` (server strings) as needed.
5. Rebuild.

## Related

- [Architecture and data flow](architecture.md), [Mobile app](mobile-app.md), [API reference](api-reference.md)
