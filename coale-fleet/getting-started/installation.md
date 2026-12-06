---
title: Installation
order: 21
---

Coale Fleet is a Frappe app. It installs on a Frappe/ERPNext bench the same way as any other app and adds five modules, one Desk workspace and a Vue 3 web application served at `/coale-fleet`.

## Requirements

| Item | Requirement |
|---|---|
| Frappe | 16.5.1 or later, below 17 |
| ERPNext | 16.5.1 or later, below 17 |
| Python | 3.14 or later |
| HRMS | Optional. Needed only for salary-based maintenance labour costing (it uses Salary Slip and Employee CTC) and for the driver and employee screens that HRMS provides |
| Company | At least one ERPNext Company with a chart of accounts, a default cash account (or a payable account on each trip) and cost centers |
| Ruptela | Optional. A Ruptela fleet-management account and API key if you want GPS telematics (see [Ruptela Telematics](../workflows/ruptela-telematics.md)) |

The compatible Frappe and ERPNext window is declared in the app's `pyproject.toml` (`[tool.bench.frappe-dependencies]`).

## Install on a bench

```bash
cd ~/frappe-bench
bench get-app https://github.com/Coale-Tech/coale_fleet.git
bench --site your-site.example install-app coale_fleet
bench --site your-site.example migrate
bench build --app coale_fleet
bench restart
```

`install-app` runs the standard Frappe install and then imports the app fixtures. `migrate` synchronises the DocTypes, reports, workspace, number cards, dashboard charts and fixtures, and runs the app patches (`hide_fleet_management_workspace`, `rename_sync_queue_doctype_field`). `bench build --app coale_fleet` publishes the web assets, including the compiled SPA in `public/frontend`.

> **Unverified:** the commands above are the standard bench sequence. They were not run against a brand-new site while writing this guide; the guide was written against a site that already had the app installed.

## What the install creates

| Created | Detail |
|---|---|
| Modules | Fleet Management, Route Management, Fleet Maintainance, Telematics and Monitoring (plus the app module Coale Fleet) |
| DocTypes | 93, listed in the [Reference](../reference/README.md) section |
| Roles | Fleet Manager, Fleet User (see [Roles and Permissions](roles-and-permissions.md)) |
| Custom fields | On Vehicle, Asset, Asset Maintenance, Asset Maintenance Log, Vehicle Log, Employee, Warehouse, Stock Entry, Purchase Order and Purchase Invoice (see [Custom Fields](../reference/custom-fields.md)) |
| Starter data | 7 Trip Expense Types, 8 Fleet Document Types, 29 Tyre Positions, 7 Vehicle Tyre Configurations, 2 Truck Inspection Templates and the Item Group `Fuel` |
| Workspace | Fleet Management |
| Web route | `/coale-fleet` (the SPA), mapped by `website_route_rules` in `hooks.py` |
| Scheduled jobs | The jobs in [Scheduled Jobs](../administration/scheduled-jobs.md) become active when the site scheduler is enabled |

## Starter data

| Fixture | Records |
|---|---|
| Trip Expense Type | Fuel, Toll, Parking, Food & Meals, Repairs, Accommodation, Other |
| Fleet Document Type | Driver's License, PSV License, Medical Certificate, Vehicle Insurance, Road License, Vehicle Inspection, Defensive Driving Certificate, First Aid Certificate |
| Tyre Position | 29 positions: FL, FR, D1L, D1R, D1LO, D1LI, D1RO, D1RI, D2L, D2R, D2LO, D2LI, D2RO, D2RI, T1L, T1R, T1LO, T1LI, T1RO, T1RI, T2LO, T2LI, T2RO, T2RI, T3LO, T3LI, T3RO, T3RI, SP |
| Vehicle Tyre Configuration | 4x2 Single Rear, 4x2 Dual Rear, 6x2 Tag Axle, 6x4 Tandem Drive, 6x4 Prime Mover, 2-Axle Semi-Trailer, 3-Axle Semi-Trailer |
| Truck Inspections Template | Truck, Trailer |

Trip Expense Types are created without an expense account. Set one on each type you use before completing trips (see [First-Run Checklist](first-run-checklist.md)).

## Uninstall

Removing the app runs `before_uninstall`, which deletes every Custom Field belonging to the Fleet Management, Fleet Maintainance, Route Management, Telematics and Coale Fleet modules. Fleet documents are removed together with their DocTypes.

## Next step

Continue with the [First-Run Checklist](first-run-checklist.md).
