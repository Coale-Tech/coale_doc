---
title: Architecture
order: 10
---

Petty Cash is a thin client over native accounting.

## Layout

```
petty_cash/
  api.py                         whitelisted methods for the page
  install.py                     sidebar link; after_install, after_migrate, before_uninstall
  item_picker.py                 search_items for Add Multiple Items
  patches/settings_to_float.py   Petty Cash Settings to Petty Cash Float
  fixtures/role.json             Petty Cash Custodian
  petty_cash/                    module: doctypes, page, report, print format, sidebar
  public/js/petty_cash/          page, tabs, dialogs, utils
  public/js/customer.js          View > Customer Statement button
  public/js/item_picker.bundle.js
```

## Design points

- **No second ledger.** `PettyCashFloat.get_current_balance` calls ERPNext `get_balance_on` on the float's account.
- **Server is the authority.** The dialogs validate for comfort, and `api.py` repeats every check (amount, balance, receipt, company and cost-centre scope).
- **User's own permissions.** Vouchers are inserted and submitted as the caller, never with `ignore_permissions`.
- **One data function for the statement.** `get_statement` feeds the report, the print format and, through `hooks.py` `jinja`, any template.
- **Hooks.** `doctype_js` for Customer, `app_include_css` and `app_include_js` for the item picker, `add_to_apps_screen` with `has_app_permission`, and the three install hooks.

## Tests

`tests/test_float_scope.py`, `test_install.py` and `test_item_picker.py`.
