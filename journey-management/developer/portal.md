---
title: Traveller Portal
order: 60
---

The traveller portal (**JourneyGuard**) is a separate front end for travellers: a Vue 3 single-page, installable web app served at `/journeyguard`. It is not part of Desk. This page documents how it is built and served, every route and page, the API each page calls, the offline code, and the defects found when it was exercised against the sandbox.

Source: `apps/journey_management/frontend/` (Vue, Vite, frappe-ui 0.1.105, Tailwind, `vite-plugin-pwa`) and `journey_management/www/journeyguard.py` plus `journeyguard.html`.

## Entry point

| Piece | Behaviour |
|---|---|
| URL | `/journeyguard`. Any deeper path under `/journeyguard/` is routed to the same page by the `website_route_rules` entry in [Hooks reference](./hooks.md#website-route-rules) |
| `www/journeyguard.py` | `no_cache = 1`. `get_context` calls `frappe.sessions.get_csrf_token()`, commits, and puts `csrf_token`, `frappe_user` (the session user) and a `boot` dict (`site_name`, `frappe_user`) in the context |
| `www/journeyguard.html` | A copy of the Vite build's `index.html`: loads the hashed JS and CSS from `/assets/journey_management/frontend/assets/`, links `manifest.webmanifest`, creates `<div id="app">` and inline-sets `window.csrf_token`, `window.frappe_user` and `frappe.boot` from the context |
| Session | `src/data/session.js` builds `session = {user, isLoggedIn}` from `window.frappe_user`; `isLoggedIn` is false for no user or `Guest` |
| Guard | `router.beforeEach` redirects to `/login` when `session.isLoggedIn` is false. Authorisation is not checked in the browser; it is enforced by the server on each API call |

Because the HTML is a static copy, rebuilding the front end replaces `www/journeyguard.html` (the `copy-html-entry` script in `package.json` does `cp ../journey_management/public/frontend/index.html ../journey_management/www/journeyguard.html`). The hashed file names inside change with every build; commit both the `public/frontend/` output and the HTML.

### Build and development

| Task | Command (from `apps/journey_management/frontend`) |
|---|---|
| Install | `yarn install` |
| Dev server | `yarn dev` (Vite on port 8081; proxies `/app`, `/login`, `/api`, `/assets`, `/files`, `/private` to the bench web port from `sites/common_site_config.json`, using the request host name as the site) |
| Production build | `yarn build`, which runs `vite build --base=/assets/journey_management/frontend/` into `journey_management/public/frontend/` and then copies the HTML entry |

After a build run `bench build --app journey_management` or `bench clear-cache` if assets look stale. `INSTALL.md` lists the build (`yarn install`, `yarn build`) as installation step 4.

## Shell

`App.vue` shows a black top bar (only when logged in) with the **JourneyGuard** brand link to `/journeys`, a red **SOS** pill to `/sos`, and a **Profile** link. The main area is a centred column (`max-w-lg`). `InstallPrompt.vue` listens for the browser `beforeinstallprompt` event and offers an install banner.

## Routes and pages

The router uses HTML5 history with base `/journeyguard`. Pages are lazy-loaded.

| Route | Name | Page | Purpose |
|---|---|---|---|
| `/` | | redirect to `/journeys` | |
| `/journeys` | MyJourneys | `MyJourneys.vue` | List of journeys with tabs All, Upcoming, Active, Completed |
| `/journeys/:id` | JourneyDetail | `JourneyDetail.vue` | One journey with tabs Overview, Itinerary, Team, Briefings and a button to the check-in page |
| `/journeys/:id/checkin` | CheckIn | `CheckIn.vue` | Round **Check In** button; reads GPS and calls `checkin` |
| `/briefings` | Briefings | `Briefings.vue` | Assigned briefings; expand to read; **Acknowledge Briefing** |
| `/emergency` | EmergencyContacts | `EmergencyContacts.vue` | Emergency numbers grouped by destination, with `tel:` call buttons and an offline cache |
| `/sos` | SOS | `SOS.vue` | Two-tap SOS with optional message |
| `/profile` | Profile | `Profile.vue` | Traveller profile, edit of name, phone and nationality, sign out |

There is no link to `/briefings` or `/emergency` from the top bar; they are reached from inside the pages or by URL.

## API calls per page

The portal talks to Frappe through `frappe-ui` (`createResource`/`createListResource`, configured with `frappeRequest`), so all calls are `POST /api/method/...` with the CSRF token. Whitelisted app methods are in the [API reference](./api-reference.md); the rest are stock Frappe client methods that obey DocType permissions.

| Page | Call | Parameters |
|---|---|---|
| MyJourneys | `frappe.client.get_list` (via `createListResource`) on **Journey Plan** | fields `name, title, status, overall_risk_rating, start_date, end_date, docstatus`, order `start_date desc`, page length 20 |
| JourneyDetail | `journey_management.api.tracking.get_journey_tracking` | `journey_plan = route.params.id` |
| CheckIn | `journey_management.api.tracking.checkin` | `journey_plan`, `latitude`, `longitude` from `navigator.geolocation` (high accuracy, 10 s timeout) |
| Briefings | `createListResource` on **Briefing Assignment**, then `frappe.client.get` on **Briefing**, then `frappe.client.set_value` | list fields `name, briefing, journey_plan, status, acknowledged_on`, filter `contact = session.user`; get `doctype Briefing`; set `status = Acknowledged` |
| EmergencyContacts | `frappe.client.get_list` on **Emergency Number** | fields `name, contact_name, phone_number, type, parent, parenttype`, limit 100, order `parent asc, type asc` |
| SOS | `journey_management.api.tracking.sos_alert` | `journey_plan` (always the empty string), `latitude`, `longitude` (0, 0 when GPS is unavailable or fails), `message` (trimmed to 500 characters; default `SOS activated` or `SOS activated (no GPS)`) |
| Profile | `frappe.client.get_list` on **Traveler Profile**, then one `frappe.client.set_value` per edited field | filter `email = session.user`, fields `*`, limit 1; set `full_name`, `phone`, `nationality` |

### Check-in behaviour

States: idle, locating, checking_in, success, error. The button ignores clicks while locating or checking in. GPS errors map to messages: code 1 `Location permission denied. Please enable GPS access.`, 2 `Location unavailable. Please check your GPS settings.`, 3 `Location request timed out. Please try again.`, otherwise `Could not determine your location.` A server error shows the message from the API (for example the `In-Progress` rule); on success the page shows the check-in time and any `breaches` returned. See [Check-ins and geofence tracking](./check-ins-and-geofences.md).

![Portal check-in page for a sandbox journey](../images/portal-desktop-02-check-in.png)

### SOS behaviour

States: idle, confirming, locating, sending, sent, error. The first tap moves to *confirming* (auto-resets to idle after 5 seconds); the second tap requests GPS (`enableHighAccuracy`, 5 s timeout) and sends. If the browser has no geolocation or the request fails, the SOS is sent anyway with latitude and longitude 0 ("SOS is too important to block"). The on-screen hint reads "Press and hold or double-tap to activate" but the code implements tap, then tap again within 5 seconds. The page is styled for a dark background; in the shell's light grey (`bg-gray-50`) the heading and hint are white or pale grey and hard to read (see the screenshot).

![Portal SOS page](../images/portal-desktop-05-sos.png)

### Emergency contacts

Contacts are grouped by `parent` (the Destination Risk Profile that owns the [Emergency Number](../reference/emergency-number.md) row), sorted by destination, and coloured by `type` (Police blue, Medical green, Embassy purple, Fire orange). Results are cached in `sessionStorage` key `jg_emergency_contacts` (cleared when the browser session ends and by **Sign out**) and used when the browser is offline. A card with a fixed hotline and a `tel:` link is hard-coded in the template above the dynamic list; its label and number are literals in `EmergencyContacts.vue` and must be edited in the source for every deployment.

![Portal emergency contacts](../images/portal-desktop-04-emergency.png)

## Offline and installability

| Mechanism | Source | State |
|---|---|---|
| Web manifest | `vite.config.js` (`VitePWA`), output `public/frontend/manifest.webmanifest` | Name and short name JourneyGuard, `start_url /journeyguard`, display standalone, theme colour `#0A0A0A`. The manifest declares icons under `/assets/journey_management/manifest/`, but the source tree has no `public/manifest/` folder (only `css`, `frontend`, `images`, `js`), so the icon requests have nothing to serve |
| Service worker | `src/sw.js` (Workbox, `injectManifest`) | Precaches the app shell, network-first cache `api-cache` for `/api/` (50 entries, 1 day), cache-first `emergency-contacts` for URLs containing `Emergency Number` or `emergency` (20 entries, 7 days). The build config sets `injectRegister: null` and `main.js` contains no registration code, so nothing registers this worker |
| Offline SOS queue | `sw.js` message handler `QUEUE_SOS` stores the payload in IndexedDB `jg_offline`/`sos_queue`; a `sync` event tagged `flush-sos` replays them with `fetch` to `/api/method/journey_management.api.tracking.sos_alert` | Nothing in the pages posts `QUEUE_SOS` or registers a `flush-sos` sync, and the replay request sends no CSRF token. This is dead code today; an SOS pressed offline fails with the generic error `Failed to send SOS. Please try again.` |
| Emergency numbers | `sessionStorage` | Works for the cached copy only when a previous online load succeeded |

## Roles and access

The portal has no role of its own. Server calls use the logged-in user's normal permissions. The `Traveler` role is created by the `hooks.py` fixture filter (and by `utils/setup.py`), but no DocType grants it any permission (no permission row in the 28 DocType JSON files names `Traveler`), so a user whose only app role is `Traveler` can read nothing through `frappe.client.get_list`. For `checkin` and `sos_alert`, access also requires the narrower journey rule (Employee on the security team or Contact on the client travellers), see [API reference](./api-reference.md#access-rule-used-by-the-api).

## Known issues

Each was found by reading the page against the DocType JSON or by running the API as a non-administrator user on the sandbox (Frappe 16.26.3). The screenshots in `images/` were captured from the same sandbox.

| Page | Defect | Evidence |
|---|---|---|
| MyJourneys | Requests `start_date` and orders by `start_date`; Journey Plan has `departure_date` and `return_date` (and no `end_date` either). The list also filters tabs by `status`. The screenshot shows **No journeys found** for a sandbox user | `portal-desktop-01-journeys.png`; field list of `tabJourney Plan` |
| JourneyDetail | Calls `get_journey_tracking`, which fails with `AttributeError: module 'frappe' has no attribute 'has_role'` for non-administrators, so the page shows **Failed to load journey details.** Even after that is fixed, the template reads `status`, `start_date`, `end_date`, `risk_score`, `last_checkin_time`, `last_checkin_location`, `description`, `destinations`, `team_members`, `briefings`, none of which `get_journey_tracking` returns (it returns `journey_plan`, `title`, `journey_status`, `last_known_location`, `last_check_in`, `check_in_frequency`, `overall_risk_rating`, `geofences`, `recent_checkins`, `active_alerts`). The **Report Incident** modal's `submitIncident` is a placeholder that closes the modal and calls nothing | `portal-desktop-07-journey-detail.png`; `submitIncident` source |
| CheckIn | No mismatch found between the page and `checkin`'s signature. The validation errors were reproduced on the sandbox; the success path writes to the journey and was not run for this documentation | `portal-desktop-02-check-in.png` (idle state) |
| Briefings | Reads **Briefing Assignment** fields `briefing`, `status`, `contact` and the DocType **Briefing**; the real fields are `traveler_briefing`, `assigned_to`, `acknowledged` and `acknowledged_on`, and the briefing DocType is [Traveler Briefing](../reference/traveler-briefing.md). Acknowledging writes `status = Acknowledged`, a field that does not exist; the check box `acknowledged` is what the Compliance Dashboard counts. Calling it with `contact` as a filter returns `You do not have permission to access field: Briefing Assignment.contact` | `portal-desktop-03-briefings.png` shows only the empty state |
| EmergencyContacts | Requests `contact_name`, `phone_number`, `type`; [Emergency Number](../reference/emergency-number.md) has `service`, `number` and `notes`. Calling `frappe.get_list` on it as a TRM Manager user on the sandbox raises `PermissionError: Insufficient Permission for Emergency Number`. Result: the card **Failed to load contacts. Showing cached data if available.** | `portal-desktop-04-emergency.png` |
| SOS | Sends `journey_plan = ""`; the endpoint answers `Journey Plan  does not exist.` (two spaces), so an SOS from the portal can never succeed. Even with a journey id the endpoint then fails for non-administrators because of the `has_role` bug | Reproduced: `sos_alert("", 0, 0, "x")` raises `ValidationError: Journey Plan  does not exist.` |
| Profile | Filters Traveler Profile by `email` (the DocType has no such field; it links to a Contact through `contact`) and displays `email`, `phone` and `languages` from the result (the DocType has `languages_spoken` and has no `email` or `phone` field). **Failed to load profile. Please try again.** shows on the sandbox. The page masks the passport number client-side (all but the last four characters) | `portal-desktop-06-profile.png` |

Do not use the failed-state screenshots as illustrations of working features; they are included here only to document the defects.

Mobile screenshots of the same pages (390 x 844) are `images/portal-mobile-01-journeys.png` to `portal-mobile-07-journey-detail.png`.

## Fixing the portal (checklist)

1. Change `frappe.has_role` to `"TRM Manager" in frappe.get_roles(user)` (and the Security Officer check) in `tracking._user_has_journey_access`.
2. Rewrite MyJourneys to request `departure_date` and `return_date`; rewrite Briefings against `Briefing Assignment` (`traveler_briefing`, `assigned_to`, `acknowledged`, `acknowledged_on`) and `Traveler Briefing`.
3. Add a whitelisted method that returns the shape `JourneyDetail.vue` expects (or change the template to the real keys), and one for emergency numbers by destination.
4. Make SOS pick the active journey: add a method returning the user's `In-Progress` journey and pass its name.
5. Register the service worker (`registerSW` from `virtual:pwa-register`) and post `QUEUE_SOS` on offline failure, include a CSRF token in the replay, or remove the dead code.
6. Add the manifest icons to `public/manifest/`.
7. Rebuild (`yarn build`), commit `public/frontend/` and `www/journeyguard.html`, and run `bench build --app journey_management`.
