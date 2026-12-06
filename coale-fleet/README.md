---
title: Coale Fleet
order: 10
---

Coale Fleet is a fleet management application for ERPNext. It keeps vehicles, trailers, drivers, routes and trips in one system with your stock, purchasing and accounts: fuel is issued from tank warehouses, trip costs post to the general ledger, tyres and maintenance carry their own cost histories, and Ruptela GPS devices feed positions, fuel levels and driving events. A Vue 3 web application at `/coale-fleet` and a mobile API give drivers and dispatchers the same data away from the Desk.

Version documented: `coale_fleet` 1.0.0 on Frappe and ERPNext 16.

## What it covers

| Area | What you get | Start with |
|---|---|---|
| Vehicles and assets | Vehicle types, trailers, tyre configurations, fuel tank warehouse per vehicle, documents and expiry reminders | [Workflows](workflows/README.md) |
| Routes and trips | Route master, trip planning, start and completion, expenses, trailer pairing, automatic Journal Entry | [Trip Lifecycle](workflows/trip-lifecycle.md) |
| Fuel | Fuel pumps, tank calibration charts, issues, refills, transfers, daily reconciliation, variance alerts | [Daily Fuel Reconciliation](workflows/daily-fuel-reconciliation.md) |
| Tyres | Inventory, fitting positions, movements, retreads, inspections, cost per kilometre | [Workflows](workflows/README.md) |
| Maintenance | Work orders, inspections with checklists, maintenance plans, breakdowns | [Workflows](workflows/README.md) |
| Drivers | Licences, certifications, behaviour logs, performance reviews, badges, coaching | [Workflows](workflows/README.md) |
| Alerts and compliance | Fleet alerts, document expiry, accidents, damage assessments, insurance and claims | [Workflows](workflows/README.md) |
| Telematics | Ruptela devices, events, track points, live tracking | [Ruptela Telematics](workflows/ruptela-telematics.md) |
| Analytics | Vehicle Cost Summary, cost per kilometre, dashboards, 9 Script Reports | [Reports](reports/README.md) |
| Web and mobile | Vue 3 web application and mobile login, sessions and offline sync queue | [Web Application Guide](workflows/spa-guide.md) |

## Structure of this documentation

| Section | Content |
|---|---|
| [Getting Started](getting-started/README.md) | Installation, Fleet Settings, roles, first-run checklist |
| [Workflows](workflows/README.md) | Step-by-step procedures with screenshots |
| [Reference](reference/README.md) | Every DocType: naming, fields, permissions |
| [Reports](reports/README.md) | Filters, columns and calculations |
| [Administration](administration/README.md) | Scheduled jobs, API, logs, errors, troubleshooting |
| [Developer](developer/README.md) | Architecture, hooks, accounting data flow, web application source, testing |

## Roles

| Role | Typical user | Access |
|---|---|---|
| Fleet Manager | Fleet or operations manager | Full access to fleet DocTypes, settings and reports |
| Fleet User | Dispatcher, storekeeper, workshop clerk | Create and edit operational records |
| HR Manager, HR User | HR | Driver records |
| System Manager | Administrator | Everything |

Details are in [Roles and Permissions](getting-started/roles-and-permissions.md).

## Requirements

Frappe and ERPNext 16.5.1 or later (below 17) and Python 3.14 or later. HRMS is optional. See [Installation](getting-started/installation.md).

## Support

Write to `docs@coale.tech` with the page title, what you expected and what you saw.
