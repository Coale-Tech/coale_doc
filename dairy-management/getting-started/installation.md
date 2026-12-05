---
title: Installation
order: 10
---

Dairy Management is a standard Frappe app (version 0.0.1, MIT licence, publisher CoaleTech) built for Frappe and ERPNext version 16.

## Prerequisites

- A bench with Frappe, ERPNext and HRMS installed on the target site. `hooks.py` declares `required_apps = ["frappe", "erpnext", "hrms"]`, so the install stops if one is missing.
- A company with a chart of accounts and a stock-enabled warehouse tree. Milk collections post Stock Entries to the warehouse you assign to each [Collection Center](../reference/collection-center.md).

## Install

From the bench directory:

```bash
bench get-app dairy_management <repository-url>
bench --site <your-site> install-app dairy_management
bench --site <your-site> migrate
```

Installing imports the fixtures from `fixtures/role.json`: the eleven roles listed in [Roles and permissions](roles-and-permissions.md). Assign them to users from **User > Roles**.

## What the app creates

| Item | Detail |
|---|---|
| Modules | Dairy Management, Dairy Operations, Herd Management, Collection and Quality, Settlements and Compliance, Processing and Stock |
| Roles | Eleven roles from the fixture |
| Naming series | Defaults for Milk Collection, Milk Settlement, Milk Processing Record, Supplier Advance, Milk Lab Sample, Milk Payment Batch and Cooling Record (see [Naming and statuses](../administration/naming-and-statuses.md)) |
| Scheduled jobs | One daily and one hourly job (see [Scheduled jobs](../administration/scheduled-jobs.md)) |
| Apps screen entry | "Dairy Management" with the app logo, shown to users who pass the app's permission check |

The scheduler must be enabled on the site for the daily and hourly jobs to run (`bench --site <your-site> enable-scheduler`).

## After installing

Open [Dairy Settings](system-settings.md) and set the company, the default raw milk item and the withholding tax rate, then follow the [First-run checklist](first-run-checklist.md).
