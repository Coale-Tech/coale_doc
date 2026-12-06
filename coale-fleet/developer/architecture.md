---
title: Architecture
order: 71
---

Coale Fleet is a standard Frappe app (`coale_fleet`) that extends ERPNext's Vehicle, Asset, Stock, Buying and Accounts modules and HRMS Employee. Server logic lives in DocType controllers and whitelisted API modules; the Desk handles forms and reports; a Vue 3 single-page application uses the same APIs.

## Layers

| Layer | Technology | Location |
|---|---|---|
| Data model | 93 DocTypes (JSON + Python controller + client script) | `coale_fleet/<module>/doctype/` |
| Business logic | Controllers, doc event handlers, whitelisted API modules | doctype folders, `events.py`, `*/api/`, `utils/` |
| Reports | 9 Script Reports, 9 number cards, 9 dashboard charts, 3 chart sources | `fleet_management/report`, `number_card`, `dashboard_chart`, `dashboard_chart_source` |
| Scheduling | Frappe scheduler events | `hooks.py`, `tasks.py` and API modules |
| Desk UI | Workspace, sidebar, Fleet Monitor page, doctype scripts | `fleet_management/workspace`, `workspace_sidebar`, `monitoring/page` |
| Web UI | Vue 3, Vue Router, Pinia, Tailwind CSS, frappe-ui | `frontend/` (source), `coale_fleet/public/frontend` (build) |
| Integration | Ruptela REST client with retry and back-off | `telematics/api/ruptela_api.py`, `telematics/utils/api_client.py` |

## Modules

| Module | DocTypes | Purpose |
|---|---|---|
| Fleet Management | 48 | Drivers, fuel, tyres, costs, alerts, incidents, mobile sync, audit |
| Route Management | 7 | Routes, trips and their child tables, expense types |
| Fleet Maintainance | 34 | Work orders, inspections, checklists, maintenance plans |
| Telematics | 4 | Fleet Settings, devices, events, track points |
| Monitoring | 0 | Fleet Monitor Desk page and monitoring API |
| Coale Fleet | 0 | App module that holds shared code (settings cache, audit, permission guard, lookups) |

The module name `Fleet Maintainance` is spelled as shipped; use it exactly in filters and `module` references.

## Folder map

```text
coale_fleet/
  hooks.py              doc events, scheduler, fixtures, route rules, API guard
  events.py             Vehicle / Asset / Asset Maintenance sync and fuel tank warehouse creation
  tasks.py              daily and weekly reminder jobs, alert checks
  api/                  permission guard, lookups, defaults
  utils/                fleet_config (cached settings), audit, security (login tracker)
  fleet_management/     DocTypes, reports, number cards, charts, api/ modules
  route_management/     Trip, Route and children
  fleet_maintainance/   Work orders, inspections, maintenance
  telematics/           Ruptela client, Telematics DocTypes, Fleet Settings
  monitoring/           Fleet Monitor page and API
  integrations/         document_alerts (document expiry alerts)
  fixtures/             custom fields, roles, starter data
  www/                  coale-fleet.py / .html (SPA host page)
  public/frontend/      compiled SPA
  tests/                backend unit tests
frontend/               SPA source (Vite)
```

## Request path

1. A browser or mobile client calls `/api/method/coale_fleet....` or a Frappe REST resource.
2. For method paths starting with `coale_fleet.`, the `before_request` hook `coale_fleet.api.permission.guard_api` rejects logged-in users with no fleet role (methods marked `allow_guest` stay open).
3. The method applies its own checks (`frappe.has_permission`, `frappe.only_for`).
4. DocType permissions and controllers run as normal Frappe code.

## Design rules visible in the code

- Fleet data attaches to ERPNext's own Vehicle and Employee instead of replacing them; custom fields carry the extra data (see [Custom Fields](../reference/custom-fields.md)).
- Money is posted by standard ERPNext documents (Stock Entry for internal fuel, Journal Entry for trip expenses) so that the general ledger and stock ledger stay authoritative; see [Trip to Accounting](trip-to-accounting.md).
- Settings are read through `utils/fleet_config.py`, which caches the Fleet Settings document for an hour and clears the cache when it is saved.
- Telematics data enters through a single client class with retry and back-off, driven by the settings in [Fleet Settings](../getting-started/fleet-settings.md).

## Related

- [Hooks and Configuration](hooks-and-configuration.md)
- [Extending](extending.md)
- [API Reference](../administration/api-reference.md)
