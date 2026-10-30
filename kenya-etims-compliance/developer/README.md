---
title: Developer
order: 70
---

# Developer

Reference material for engineers extending or maintaining the `kenya_etims_compliance` app.

| Page | Description |
|---|---|
| [Architecture](architecture.md) | Module map and data flow from document event to KRA call to stored result |
| [Hooks](hooks.md) | Every `doc_events`, override, scheduler, fixtures, and boot/jinja entry in `hooks.py` |
| [KRA Client](kra-client.md) | `utils/kra_client.py`: endpoints, request signing/headers, timeouts, retries, error mapping |
| [Custom Fields](custom-fields.md) | Index of all custom fields the app adds to stock ERPNext DocTypes |
| [Extending](extending.md) | How to extend the app safely using real extension points |
| [Testing](testing.md) | How to run the test suite and what it covers |

## App identity

| Property | Value |
|---|---|
| App name | `kenya_etims_compliance` |
| Python package | `kenya_etims_compliance` |
| Module | `Kenya Etims Compliance` |
| Publisher | Upande Ltd |
| Required apps | `frappe`, `erpnext` |
| License | MIT |
| Entry point | `hooks.py` |
