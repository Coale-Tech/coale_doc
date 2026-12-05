---
title: Hooks and configuration
order: 20
---

`dairy_management/hooks.py` is small; it defines identity, naming series, the scheduler and the role fixture.

| Hook | Value |
|---|---|
| `app_name`, `app_title` | `dairy_management`, "Dairy Management" |
| `app_publisher`, `app_license` | CoaleTech, MIT |
| `required_apps` | `frappe`, `erpnext`, `hrms` |
| `app_home` | `/desk/dairy-management` |
| `add_to_apps_screen` | Entry "Dairy Management" with the logo `/assets/dairy_management/images/dairy-management-logo.svg`; `has_permission` is `dairy_management.utils.check_app_permission` |
| `naming_series` | `set_by_naming_series` and `default_naming_series` for Milk Collection, Milk Settlement, Milk Processing Record, Supplier Advance, Milk Lab Sample, Milk Payment Batch and Cooling Record (defaults in [Naming and statuses](../administration/naming-and-statuses.md)) |
| `scheduler_events` | `daily`: `dairy_management.tasks.check_permit_expiry`; `hourly`: `dairy_management.tasks.check_cooling_temperature` |
| `fixtures` | `Role` records for the eleven dairy roles (`fixtures/role.json`) |

## App permission check

`check_app_permission` decides whether the Apps screen shows the app: Administrator always, Website Users never, everyone else if they hold at least one of System Manager, Dairy System Manager, Dairy Operations Manager, Farm Supervisor, Milk Collection Clerk, Quality Lab User, Settlement Officer, Animal Health Officer, Herd Records Officer, Dairy Compliance Officer or Dairy Executive. The Processing Manager role is not in this list.

## Configuration surface

| Where | What it controls |
|---|---|
| [Dairy Settings](../getting-started/system-settings.md) | Default raw milk item and UOM, stock posting, withholding tax rate, temperature alert limits |
| [Milk Pricing Plan](../reference/milk-pricing-plan.md) | Price tiers and rejection rules per period |
| [Collection Center](../reference/collection-center.md) | Receiving warehouse |
| [Milk Supplier Profile](../reference/milk-supplier-profile.md) | Tax exemption, buyer-initiated invoicing, payment details |

## Client scripts

Each DocType has a form script next to its controller. The ones with behaviour you may rely on are the Milk Settlement script (the **Preview Collections** dialog, calling `dairy_management.api.get_milk_settlement_preview`) and the Milk Payment Batch script (the settlement link filter `docstatus = 1, status = Posted` and the **Populate from Settlement** button, calling the whitelisted `populate_from_settlement`).
