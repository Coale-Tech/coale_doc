---
title: Developer Guide
order: 70
---

This section is for developers who need to understand, debug or extend the Journey Management app (`journey_management`, shown on the Frappe apps screen as **JourneyGuard**). Everything here was read from the app source and checked against a running sandbox site on Frappe 16.26.3. Where the code and the user interface disagree, the page says so plainly.

## Pages

| Page | What it covers |
|---|---|
| [Architecture and data flow](./architecture.md) | Package layout, the layers of the app, a diagram of how a journey moves through the system |
| [Hooks reference](./hooks.md) | Every entry in `hooks.py`, plus what is deliberately not hooked |
| [Risk scoring algorithm](./risk-scoring.md) | The exact formulas, thresholds and a worked example computed from sandbox records |
| [Status field model](./status-fields.md) | The three independent status fields on Journey Plan and which code reads which |
| [Check-ins and geofence tracking](./check-ins-and-geofences.md) | Haversine geometry, breach rules, the `checkin` API, the overdue job |
| [Traveller portal](./portal.md) | The Vue 3 progressive web app, its routes, pages, API calls and the `www` entry point |
| [API reference](./api-reference.md) | Every whitelisted endpoint: signature, permissions, return shape, errors |
| [Extending the app](./extending.md) | Adding a risk provider, an alert type, a report, a portal page, a DocType |
| [Testing](./testing.md) | The test files that ship with the app and how to run them |

## Source map

All paths are relative to `apps/journey_management/`.

| Path | Contents |
|---|---|
| `journey_management/hooks.py` | App metadata, fixtures, doc events, scheduler, website route rule |
| `journey_management/install.py` | `after_install`: default Travel Policy, Push Notification Settings, Number Cards, Dashboard Charts |
| `journey_management/tasks.py` | Daily jobs `sync_risk_intelligence` and `check_expiring_journeys` |
| `journey_management/api/` | Whitelisted endpoints and doc-event handlers (`tracking`, `dashboard`, `push`, `risk_intelligence`, `webhook`, `notifications`, `post_journey`) |
| `journey_management/utils/` | Pure helpers: `risk_scoring`, `geo_utils`, `sms_utils`, `push_utils`, `setup` |
| `journey_management/journey_management/doctype/` | The 28 DocTypes (JSON plus controller) |
| `journey_management/journey_management/report/` | 7 script reports |
| `journey_management/journey_management/page/` | Desk pages `trm-command-center` and `compliance-dashboard` |
| `journey_management/www/` | `journeyguard.py` and `journeyguard.html`, the entry point of the traveller portal |
| `journey_management/fixtures/` | Workflow JSON files (see [Hooks reference](./hooks.md#fixtures)) |
| `journey_management/demo/setup_demo_data.py` | Demo data generator (not hooked; run manually) |
| `frontend/` | Vue 3 + Vite source of the traveller portal; builds into `journey_management/public/frontend/` |

## Conventions used in these pages

- Field and method names are exactly as in the source.
- "Known issue" blocks describe behaviour that is wrong in the code as shipped and was reproduced on the sandbox. They are collected in [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox).
- DocTypes are linked to their [reference pages](../reference/README.md); roles are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).
