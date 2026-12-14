---
title: Requirements and installation
order: 10
---

Petty Cash installs like any Frappe app. It needs ERPNext, and the repository supports Frappe and ERPNext v16 only.

## Requirements

| Requirement | Detail |
|---|---|
| Frappe and ERPNext | `>=16.0.0,<17.0.0` (`[tool.bench.frappe-dependencies]` in `pyproject.toml`) |
| Python | `>=3.14` (`requires-python`) |
| Required app | `frappe/erpnext` (`required_apps` in `hooks.py`) |
| Site state | No existing `Petty Cash Float` or `Petty Cash Expense Template` DocType, `petty-cash` page, or `Customer Statement` report or print format. See [Troubleshooting](../administration/troubleshooting.md) |

## Frappe Cloud

Add **Petty Cash** from the Marketplace to your bench group and install it on the site. ERPNext is installed as a dependency.

## Self-hosted

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/Coale-Tech/petty_cash --branch main
bench --site <site> install-app petty_cash
bench build --app petty_cash
```

## What installation does

1. Creates the **Petty Cash Custodian** role from `fixtures/role.json`.
2. Adds the **Petty Cash** tile to the apps screen. The tile is shown to a user only when `petty_cash.api.has_app_permission` is true, which means the user holds System Manager, Accounts Manager or Petty Cash Custodian.
3. Adds a **Customer Statement** link to the Selling sidebar, in the site layer (a Custom Sidebar), so `bench migrate` does not remove it. The link is re-added after every migrate if missing.

## Verify

Log in as a System Manager and open `/desk/petty-cash`. With no float defined you see a welcome card that walks you to the next page, [Set up a float](set-up-a-float.md).
