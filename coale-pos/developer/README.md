---
title: Developer Guide
order: 70
---

This section is for developers who need to understand, modify, integrate with, or extend Coale POS. It assumes familiarity with Frappe/ERPNext application development and Vue 3.

## Pages in this section

| Page | What it covers |
|---|---|
| [Architecture](architecture.md) | Module map, data flow diagram, boot flow from `/coale-pos` route to Vue app |
| [Hooks](hooks.md) | Every entry in `hooks.py`: doc_events, scheduler, fixtures, overrides, website routes, app include, Jinja methods |
| [Frontend](frontend.md) | Vue app structure — router, pages, components, stores, services; Vite build config; dev server |
| [Offline Architecture](offline-architecture.md) | Service worker, IndexedDB schema (Dexie.js), sync protocol, conflict rules |
| [API Reference](api-reference.md) | Index of all 189 whitelisted methods, grouped into five sub-pages |
| [Testing](testing.md) | Existing test files, how to run them, what they cover |
| [Extending](extending.md) | Extension points: custom fields panel, hooks you can override, adding a payment method, adding an offer type |

## Quick orientation

- **Backend:** Python (Frappe framework, v16). Entry points in `coale_pos/api/*.py`.
- **Frontend:** Vue 3 + Pinia + frappe-ui. Source in `frontend/src/`. Built with Vite.
- **Offline:** Dexie.js (IndexedDB wrapper) in the browser. Sync via `offline_sync.py`.
- **Android:** Kotlin/Compose, multi-module Gradle project in `android/`.
- **Tests:** `frappe.tests.utils.FrappeTestCase` in `coale_pos/api/test_*.py`.
