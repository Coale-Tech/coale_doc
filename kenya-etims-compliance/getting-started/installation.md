---
title: Installation
order: 10
---

# Installation

How to install `kenya_etims_compliance` on a Frappe bench, what the install and migrate hooks do, and how to check the result.

## Prerequisites

| Requirement | Value | Source |
|---|---|---|
| Frappe / ERPNext | v15 or v16 (claimed) | App `README.md` badges. These docs were produced on v16 |
| Required apps | `frappe`, `erpnext` | `required_apps` in `hooks.py` |
| Python | `>=3.10` | `pyproject.toml` |
| Python packages | `segno~=1.6.1`, `stripe~=2.56.0` | `pyproject.toml` `dependencies`, installed by `bench get-app` / `pip` |

Install ERPNext on the site first.

## Install

The app's own `README.md` gives these commands:

```bash
bench get-app https://github.com/upandeltd/Etims.git
bench --site <site-name> install-app kenya_etims_compliance
bench --site <site-name> migrate
```

> **Unverified:** the `get-app` URL is copied from the app README. CoaleTech deployments may use a different fork or remote. Use the repository your team maintains.

## What runs during install and migrate

### `before_install` (`installation/etims_roles.before_install`)

1. `create_etims_roles()` creates the seven roles if they are missing: `eTIMS Administrator`, `eTIMS Manager`, `eTIMS Operator`, `eTIMS Auditor` (`desk_access` 0), `eTIMS Sales Clerk`, `eTIMS Purchase Clerk`, `eTIMS Store Keeper`.
2. `update_existing_doctype_permissions()` removes **delete** for Sales User, Purchase User and Stock User on seven eTIMS DocTypes.
3. `add_etims_role_permissions()` adds eTIMS role rows to ten DocTypes.

Steps 2 and 3 only change DocTypes that already exist. See [Roles and Permissions](roles-and-permissions.md#what-before_install-adds). If any step raises an error, installation stops.

### `after_install` (`installation/after_install.after_install`)

`create_etims_settings()` inserts the single `eTIMS Settings` record if it does not exist yet, then commits. Fields take the defaults from the DocType JSON. See [eTIMS Settings](etims-settings.md).

### `after_migrate` (runs on every `bench migrate`)

| Hook | What it does |
|---|---|
| `installation.after_install.setup_workspace_sidebar` | Runs only if the `Workspace Sidebar` DocType exists and Frappe is v16 or later. Deletes the module's existing Workspace Sidebar records, then re-imports `kenya_etims_compliance/workspace_sidebar/etims_compliance.json` |
| `installation.after_install.setup_desktop_icon` | If a `Desktop Icon` DocType exists, sets the label of this app's icons to `eTIMS` and the logo to `/assets/kenya_etims_compliance/images/etims-icon.jpg` |
| `custom_methods.install_queue_fields.install_queue_fields` | Creates custom fields with `create_custom_fields(..., update=True)`. On Sales Invoice, Purchase Invoice and Stock Entry: `custom_etims_queue_status` (Queued/Processing/Sent/Failed), `custom_etims_retry_count`, `custom_etims_last_error`, `custom_etims_queue_entry` (Link to eTIMS Invoice Queue). On Sales Invoice: `custom_receipt_copy_count`, `custom_receipt_label`. On TIS Device Initialization: `custom_last_z_report_date` |
| `setup_dashboard.execute` | Creates the Number Cards and Dashboard Charts that the eTIMS workspace uses |

### Fixtures and customisations

`fixtures` in `hooks.py`:

| DocType | Filter |
|---|---|
| Custom Field | `module = Kenya Etims Compliance` (19 records in `fixtures/custom_field.json`) |
| Workspace | `eTIMS Compliance` |
| Role | The seven eTIMS roles |
| eTIMS Credit Note Reason | `code != ""` |
| Workspace Sidebar | `module = Kenya Etims Compliance`, only added on Frappe v16 or later |

Most of the eTIMS fields on ERPNext DocTypes do **not** come from the fixture. They come from the module's customisation files in `kenya_etims_compliance/kenya_etims_compliance/custom/*.json`, which `bench migrate` applies. There is one file each for Account, BOM, BOM Item, Customer, Item, Item Barcode, Item Group, Item Tax Template, Item Tax Template Detail, Packed Item, Purchase Invoice, Purchase Invoice Item, Purchase Taxes and Charges, Purchase Taxes and Charges Template, Sales Invoice, Sales Invoice Item, Sales Taxes and Charges, Sales Taxes and Charges Template, Stock Entry, Stock Entry Detail, Supplier, User Permission and Warehouse. For example, `item.json` adds 45 custom fields to Item, and `sales_invoice.json` adds 32 to Sales Invoice. See [Custom Fields](../developer/custom-fields.md).

> **Note:** some records in the shipped customisation files belong to other apps or to site-specific work. Examples are `shopify_order_id` and `shopify_order_number` in `custom/sales_invoice.json`, and `workflow_state`, `lease_information`, `job_card` and `lease_item` in `fixtures/custom_field.json`. They are installed along with the eTIMS fields.

## Post-installation checks

1. **Roles:** the seven `eTIMS ...` roles exist in the Role list.
2. **eTIMS Settings:** `/app/etims-settings` opens and shows the defaults.
3. **Workspace:** the **eTIMS** tile on the apps screen opens `/app/etims-compliance`.
4. **Custom fields:** a Sales Invoice has the **eTIMS Information** section (`custom_etims_receipt_info`) and fields such as **Update Invoice In TIMS** (`custom_update_invoice_in_tims`), **Invoice Number** (`custom_invoice_number`) and **eTIMS Queue Status** (`custom_etims_queue_status`).
5. **Scheduler:** `bench --site <site-name> scheduler status` shows the scheduler enabled. The queue retry and the purchase pull depend on it (see [Scheduled Jobs](../administration/scheduled-jobs.md)).

If the workspace or fields are missing, run `bench --site <site-name> migrate` again.

## Uninstall

`hooks.py` defines no `before_uninstall` or `after_uninstall` hook (both are commented out).

```bash
bench --site <site-name> uninstall-app kenya_etims_compliance
```

> **Unverified:** what `uninstall-app` leaves behind (custom fields, roles, workspace). That depends on Frappe's standard uninstall, not on this app, and was not tested.

## Next step

Run the [Setup Wizard](setup-wizard.md).
