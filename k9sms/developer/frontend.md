---
title: Frontend
order: 40
---

`apps/k9sms/frontend/` is a Vue 3 single-page app (Vite 4, Tailwind CSS, Pinia, vue-router 4, `frappe-ui` 0.1.261, socket.io client, a PWA plugin). It is served by Frappe at `/k9sms`.

## Serving

- `hooks.website_route_rules` maps `/k9sms/<path:app_path>` to the `k9sms` www page.
- `k9sms/www/k9sms.py` sets `context.no_cache = 1` and `context.boot_info`; `k9sms/www/k9sms.html` is the built `index.html` of the SPA (copied by the build).
- The router uses `createWebHistory('/k9sms')`; assets live under `/assets/k9sms/frontend/`.
- Access is restricted to users with a K9 role by `k9sms.utils.check_app_permission` (Website Users and Guests are rejected); the SPA shows `NotPermitted` / `InvalidPage` routes.

## Source layout

| Path | Contents |
|---|---|
| `src/main.js`, `src/router.js` | App bootstrap and routes. |
| `src/pages/Home.vue`, `Dashboard.vue` | Landing page and dashboard. |
| `src/pages/k9_health`, `k9_logistics`, `k9_management`, `k9_operations`, `k9_training` | One hub page per module (`K9HealthHub.vue`, ...) with tabs, list and detail pages and forms. |
| `src/components` | Charts, drawer, layout, link field, modals, timeline, new-profile wizard. |
| `src/stores/session.js` | Session store (logout/login, user). |
| `src/translation.js`, `src/socket.js` | Translation loader and realtime client. |

Routes include `/` (Home), `/dashboard`, the five hubs (`/health`, `/logistics`, `/management`, `/operations`, `/training`) and detail routes such as `/management/k9-profiles/:id`, `/management/breeds/:id`, `/management/handler-assignments/:id`, `/management/kennel-facilities/:id`, `/management/scent-types/:id`, `/health/medical-records/:id`, `/health/weight-logs/:id`, `/health/medical-leave/:id`, `/health/veterinary-providers/:id`, `/health/vaccine-types/:id`, `/logistics/diet-plans/:id`, `/logistics/feeding-logs/:id`, `/logistics/vehicles/:id`, `/operations/deployments/:id`, `/operations/incident-reports/:id`, `/training/training-programs/:id`, `/training/training-logs/:id`, `/training/certifications/:id`, `/training/specializations/:id`, `/training/program-templates/:id`.

## Data access

The SPA reads and writes through `frappe-ui` resources: `frappe.client.get_list`, `frappe.client.insert`, `frappe.client.delete`, `frappe.client.set_value`, and the `k9sms.api.*` endpoints (dashboard stats, workflow actions, template use). Permissions are enforced by Frappe on the server; the SPA does not add its own.

## Build and development

```
cd apps/k9sms/frontend
yarn install
yarn dev        # Vite dev server
yarn build      # vite build --base=/assets/k9sms/frontend/ && copy index.html to ../k9sms/www/k9sms.html
```

`yarn build` writes to `k9sms/public/frontend`, then `copy-html-entry` copies `index.html` to `www/k9sms.html`. After a build, run `bench build --app k9sms` or restart so that `/assets/k9sms` is published and clear the browser cache (a service worker is registered: `registerSW.js`, `sw.js`).

> **Unverified:** a frontend build was not run during documentation; the commands are those in `package.json`.

## Screenshots

See [Frontend access](../getting-started/frontend-access.md) for the SPA screens.

## Related pages

- [Frontend APIs](../administration/frontend-apis.md)
- [Developer index](./README.md)
