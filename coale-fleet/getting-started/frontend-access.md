---
title: Frontend Access
order: 25
---

Coale Fleet can be used from two places: the Frappe Desk (forms, lists and reports) and the Vue 3 web application (SPA) served at `/coale-fleet`. Both use the same login, roles and data.

## Desk

| Entry point | How to open |
|---|---|
| Workspace | Apps screen, then **Coale Fleet**, or the **Fleet Management** workspace in the Desk sidebar. It holds shortcuts, number cards, charts and links to every DocType and report |
| Lists and forms | Awesome bar, for example `Trip List` or `Vehicle Cost Summary` |
| Reports | The report list on the workspace, or `Report` in the awesome bar. See [Reports](../reports/README.md) |
| Settings | `Fleet Settings` in the awesome bar; see [Fleet Settings](fleet-settings.md) |
| Fleet map | The Fleet Monitor page (`/desk/fleet-monitor`) shows live vehicle positions from the telematics data; it is available to System Manager and Fleet Manager. See [Live Tracking](../workflows/live-tracking.md) |

## SPA at /coale-fleet

1. Browse to `https://your-site.example/coale-fleet`.
2. Sign in with your normal site user; the SPA uses your Frappe session. Users without a fleet role are rejected by the API guard (`Not permitted`); see [Roles and Permissions](roles-and-permissions.md).
3. Use the navigation to move between pages. The SPA keeps its own route table under `/coale-fleet/...` (for example `fleet`, `trips/:id`, `fuel-management`, `maintenance`, `alerts`, `live-tracking`, `settings`), so a page can be bookmarked and reloaded.

The route `/coale-fleet/<path>` is mapped to the same page by `website_route_rules`, so deep links work after a browser refresh. The page is served uncached and receives a CSRF token on every load.

A page-by-page tour of the SPA is in [SPA Guide](../workflows/spa-guide.md). Mobile behaviour and the mobile login are described in [Mobile SPA](../workflows/mobile-spa.md).

## Apps screen

The app is registered on the Frappe Apps screen with the title **Coale Fleet** and the route `/coale-fleet`. It appears only for users with a fleet role (see `has_app_permission` in [Roles and Permissions](roles-and-permissions.md)).

## Rebuilding the SPA

The compiled SPA ships in `coale_fleet/public/frontend`. Developers who change the Vue source rebuild it with the commands in [Frontend](../developer/frontend.md).
