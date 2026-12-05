---
title: Frontend
order: 50
---

The Sheria web app is a single-page application (SPA) written with Vue 3 and the frappe-ui component library. It lives in the `frontend/` folder of the app, is built into `sheria/public/frontend`, and is served by Frappe at `/sheria`. This page is for developers who need to build it, add a page or understand how it talks to the server. For using it see [Frontend access](../getting-started/frontend-access.md).

## Stack

| Piece | Used for |
|---|---|
| Vue 3.5 and vue-router 4 | Components and routing, with browser history at `/sheria`. |
| Pinia | State stores in `src/stores` (session, settings, meta, notifications, users, views and one store per dedicated entity). |
| frappe-ui 1.0.0-beta.29 | UI components, resource fetching (`frappeRequest`), and the Vite plugin. |
| vite-plugin-pwa | Web app manifest and service worker. |
| socket.io-client | Live refresh of cached resources (`refetch_resource` events). |
| vuedraggable, dompurify | Drag-and-drop views, and sanitising HTML before display. |
| Vitest with happy-dom, Playwright | Unit and end-to-end tests. |

The package is named `sheria-ui`. Packages are managed with `yarn` (there is a `yarn.lock`).

## Folder map

| Path | Contents |
|---|---|
| `frontend/src/main.js` | Creates the app, registers frappe-ui, Pinia, the router and the translation plugin, and opens the socket. |
| `frontend/src/router.js` | Routes. A guard sends Guest to `/login?redirect-to=/sheria`. |
| `frontend/src/config/` | One file per module (`doctypes.contracts.js`, `doctypes.esignature.js`, `doctypes.legal_advisory.js`, `doctypes.legal_opinion.js`, `doctypes.external_counsel.js` and others) and `doctypes.js`, which collects them into `DOCTYPES`, `SIDEBAR_GROUPS` and `REPORTS`. |
| `frontend/src/pages/` | Page components. Dedicated pages exist for Legal Case, Case Hearing, Legal Fee, Conveyancing Request, Contract detail, Home, Calendar, My Tasks, My Notes, Search, Data Import and Reports. The rest use the generic list, detail and form pages. |
| `frontend/src/components/` | Shared components: lists, filters, detail layouts, modals, settings, the command palette and notifications. |
| `frontend/src/utils/entityRoute.js` | Turns a DocType name and record name into a route, used by notifications, search and the command palette. |
| `frontend/src/translation.js` | The `__()` translation function, fed by the messages the server sends at boot. |
| `frontend/tests/unit`, `frontend/tests/e2e` | Vitest tests and Playwright specs. |

## How the server hosts it

1. `sheria/www/sheria.py` is the page controller. It checks that you are Administrator or hold System Manager, Legal Admin, Lawyer or Legal Assistant, and otherwise throws `You do not have permission to access Sheria`.
2. It sends a boot object to the page. The page copies these keys onto `window`: `frappe_version`, `default_route`, `site_name`, `socketio_port`, `read_only_mode`, `csrf_token`, `setup_complete`, `sysdefaults`, `is_demo_site`, `translated_doctypes`, `translated_messages` and `timezone`.
3. `sheria/www/sheria.html` is the built host page. It contains `<div id="app">`, `#modals` and `#popovers`, and loads the files from `/assets/sheria/frontend/`. Do not edit it by hand: `yarn build` overwrites it.
4. `hooks.py` maps `/sheria/<path:app_path>` to the `sheria` page, so every in-app route loads the same page, and adds an `/app/sheria` entry to the apps screen.

In development (`yarn dev`) the SPA asks `sheria.www.sheria.get_context_for_dev` for the same boot values. That method works only in developer mode.

## Build and run

Run these in `apps/sheria/frontend`:

| Command | What it does |
|---|---|
| `yarn dev` | Starts the Vite dev server, using the frappe-ui Vite plugin to proxy Frappe. |
| `yarn build` | Runs `vite build --base=/assets/sheria/frontend/`, then `yarn copy-html-entry`. |
| `yarn copy-html-entry` | Copies `sheria/public/frontend/index.html` to `sheria/www/sheria.html`. |
| `yarn serve` | Previews the built files. |
| `yarn test` or `yarn test:run` | Runs the Vitest unit tests (watch mode and single run). |
| `yarn test:coverage` | Runs them with coverage for the four utility files listed in `vitest.config.js`. |
| `yarn test:e2e` | Runs the Playwright specs; `yarn test:e2e:ui` opens the interactive runner. |

The build writes into `sheria/public/frontend` and empties the folder first. After a build, run `bench build --app sheria` or restart so Frappe serves the new files, and clear the cache.

The end-to-end tests need a running bench. They read `SHERIA_E2E_BASE_URL` (default `http://localhost:8051`), `SHERIA_E2E_ADMIN_USER` and `SHERIA_E2E_ADMIN_PASSWORD`, log in once, and reuse the saved session. They cover the command palette, navigation and notifications.

## Talking to the server

Pages call whitelisted Python methods. Most calls go through the generic API in `sheria/api.py`:

| Method | Purpose |
|---|---|
| `get_doctype_list`, `get_doctype_doc` | Read lists and single records. |
| `create_doctype_doc`, `update_doctype_doc`, `delete_doctype_doc` | Write. |
| `get_doctype_meta` | Field definitions. |
| `get_report_data`, `get_dashboard_data` | Reports and the home dashboard. |

Each generic call is gated twice. The DocType must be in the allow-list `_SPA_DOCTYPES`, or the call fails with `DocType {0} is not exposed by the Sheria SPA`. Writes to DocTypes in `_SPA_READONLY_DOCTYPES` (Trust Account Ledger, Holiday List, Legal Opinion Version) fail with `DocType {0} is read-only via the Sheria SPA`. After that, Frappe's normal permission checks apply, so the SPA never grants more than the user has.

Module-specific calls go straight to the module, for example `sheria.contracts.api.submit_for_approval`, `record_approval_decision`, `get_contract_versions` and `get_contract_clauses`, and `sheria.ai.contract_reviewer.run_contract_review`.

## Add a DocType to the web app

1. Add it to `_SPA_DOCTYPES` in `sheria/api.py` (and to `_SPA_READONLY_DOCTYPES` if it must not be written).
2. Describe it in the module's file under `frontend/src/config/` with `genericConfig`: `routePrefix`, labels, `group`, `listFields`, `sections` with typed fields, and `statusField`. Set `noCreate: true` if its form needs tables the generic form cannot show.
3. Add the config to `DOCTYPES` in `frontend/src/config/doctypes.js` and put it in a `SIDEBAR_GROUPS` group.
4. `router.js` builds the list, new, detail and edit routes for every entry; nothing else is needed for the generic pages. For a bespoke page add a component under `src/pages` and register it as a dedicated route as Contract (`ContractDetail.vue`) and Conveyancing Request do.
5. Run `yarn build`.

The generic form edits scalar fields only. Child tables such as a contract's milestones, clauses and approvers, and a signature request's signers, are not editable there.

## Offline and updates

`vite-plugin-pwa` builds a service worker (`registerType: 'autoUpdate'`, with `skipWaiting`, `clientsClaim` and cleanup of old caches) that precaches the built files up to 8 MB per file. The registration script registers `/assets/sheria/frontend/sw.js` with scope `/assets/sheria/frontend/`. The manifest's `start_url` is `/sheria`.

## Related pages

- [Frontend access](../getting-started/frontend-access.md)
- [Hooks and configuration](hooks-and-configuration.md)
- [Architecture](architecture.md)
- [Android](android.md)
- [API reference](../administration/api-reference.md)
