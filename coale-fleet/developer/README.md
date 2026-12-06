---
title: Developer
order: 70
---

Architecture, hooks, the trip-to-accounting data flow, web application source and testing.

| Page | What it covers |
|---|---|
| [Architecture](architecture.md) | Coale Fleet is a standard Frappe app (`coale_fleet`) that extends ERPNext's Vehicle, Asset, Stock, Buying and Accounts modules and HRMS Employee. |
| [Hooks and Configuration](hooks-and-configuration.md) | Everything Coale Fleet registers with Frappe is declared in `coale_fleet/hooks.py`. |
| [Trip to Accounting Data Flow](trip-to-accounting.md) | This page traces how a trip and its fuel turn into ERPNext stock and general-ledger entries. |
| [Web Application Source](frontend.md) | The web application served at `/coale-fleet` is a Vue 3 single-page application in the app's `frontend/` folder. |
| [Extending](extending.md) | Supported ways to add to Coale Fleet from your own app without editing it. |
| [Testing](testing.md) | Tests live in `coale_fleet/tests/` and use Frappe's test case class. |
