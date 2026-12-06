---
title: Web Application Source
order: 74
---

The web application served at `/coale-fleet` is a Vue 3 single-page application in the app's `frontend/` folder. This page covers its structure, how it talks to the server, and how to build it. For user-facing screens see [Web Application Guide](../workflows/spa-guide.md) and [Frontend Access](../getting-started/frontend-access.md).

## Stack

| Part | Package |
|---|---|
| Framework | Vue 3.5 with the Composition API |
| Router | Vue Router 4, history base `/coale-fleet/` |
| State | Pinia 3 |
| UI | frappe-ui 1.x with Tailwind CSS 3 |
| Build | Vite 5 |
| Tests | Vitest 2 |

## Folder map

| Path | Content |
|---|---|
| `src/main.js` | Creates the app, registers Pinia, the router and frappe-ui components, sets the resource fetcher to `frappeRequest` |
| `src/router/` | One route module per area: `fleet`, `fuel`, `tyre`, `maintenance`, `infrastructure`, `alerts`, `incident`; `index.ts` joins them and installs the auth guard |
| `src/pages/` | One folder per feature (`trips`, `vehicles`, `drivers`, `fuel-management`, `tyre-management`, `work-orders`, `inspections`, `alerts`, `dashboards` and others) with `List`, `Form` and `Detail` views |
| `src/components/` | Shared pieces: layout, list, tables, dialogs, wizard, dashboard widgets, `LinkField`, `GoogleMap` |
| `src/composables/` | Data access per feature: `useTrips`, `useVehicles`, `useDrivers`, `useFuel`, `useTyres`, `useInspections`, `useWorkOrders`, `useTelematics`, `useDashboard` and others |
| `src/stores/` | Pinia stores: `auth`, `vehicles`, `drivers`, `telematicsDevices`, plus lookup stores for companies, employees, locations, routes, suppliers, tyres, warehouses and fuel pumps |
| `src/utils/` | Formatters, lookups, constants and design tokens |
| `tests/unit/stores/` | Unit tests for the auth, vehicles and drivers stores |

## Authentication

The router guard calls `frappe.auth.get_logged_user` once. When no user is logged in the browser is sent to `/login?redirect-to=<path>`; after login Frappe returns to the requested SPA route. The host page (`www/coale-fleet.py`) injects a CSRF token and disables caching so that each page load carries a valid token.

## Talking to the server

Pages use frappe-ui `createResource` or `call` against two kinds of endpoints:

- Frappe REST/RPC such as `frappe.client.get_list` for DocType data (subject to DocType permissions).
- The app's own whitelisted methods under `coale_fleet....` for dashboards, reconciliation, mobile and telematics (see [API Reference](../administration/api-reference.md)).

Calls to methods whose path starts with `coale_fleet.` pass through the `guard_api` hook, so a user needs a fleet role; calls to Frappe's own methods rely on DocType permissions.

## Build and deploy

```bash
cd apps/coale_fleet/frontend
npm install        # or yarn
npm run build      # vite build && node postbuild.js
```

| Step | Result |
|---|---|
| `vite build` | Writes the bundle to `coale_fleet/public/frontend` with asset base `/assets/coale_fleet/frontend/` |
| `postbuild.js` | Copies the built `index.html` to `coale_fleet/www/coale-fleet.html` (title set to `CoaleFleet`) so asset hashes are current |

Commit both the `public/frontend` output and `www/coale-fleet.html`; the site serves them without a frontend build step on the server.

## Development server

```bash
npm run dev
```

Vite listens on port 8080 and proxies `/desk`, `/app`, `/login`, `/api`, `/assets` and `/files` to the bench web port (read from `sites/common_site_config.json`). Add `"ignore_csrf": 1` to the development site's `site_config.json` while using the dev server.

| Script | Purpose |
|---|---|
| `npm run dev` | Dev server with hot reload |
| `npm run build` | Production build and host page sync |
| `npm run test:run` | Unit tests once |
| `npm run typecheck` | `vue-tsc --noEmit` |
| `npm run analyze` | Bundle analysis |

## Adding a screen

1. Create the page under `src/pages/<feature>/`.
2. Add a data composable in `src/composables/` if the feature needs one.
3. Add the route to the matching `src/router/*.routes.ts` module.
4. If it needs a new server method, add a whitelisted function and list it in the [API Reference](../administration/api-reference.md).
5. Run `npm run build` and commit the output.
