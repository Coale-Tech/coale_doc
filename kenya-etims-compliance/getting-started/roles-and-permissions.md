---
title: Roles and Permissions
order: 40
---

# Roles and Permissions

Access in this app is controlled at three levels:

1. **Standard Frappe DocType permissions.** These are the `permissions` rows in each DocType JSON. They control who can open, create and delete records.
2. **eTIMS roles.** These are seven custom roles shipped as fixtures and created by `installation/etims_roles.py`.
3. **Runtime checks** in `utils/permissions.py`. These guard a small number of KRA sync actions.

This page describes what each level enforces **in the current code**, including settings that exist but have no effect.

## The seven eTIMS roles

The roles are created by `create_etims_roles()` (the `before_install` hook) and also exported as `Role` fixtures. Descriptions are from the code.

| Role | Desk access | Description (from code) |
|---|---|---|
| `eTIMS Administrator` | Yes | Full access to all eTIMS functions and settings management |
| `eTIMS Manager` | Yes | Branch-level oversight with full operations access per branch |
| `eTIMS Operator` | Yes | Day-to-day eTIMS operations - create transactions, view data, no delete |
| `eTIMS Auditor` | **No** (`desk_access: 0`) | Read-only access for audit and review purposes |
| `eTIMS Sales Clerk` | Yes | Sales Invoice sync and item search operations |
| `eTIMS Purchase Clerk` | Yes | Purchase Invoice sync and item search operations |
| `eTIMS Store Keeper` | Yes | Stock Entry and Stock Release Number management |

> **Note:** `eTIMS Auditor` has `desk_access = 0`. A user who has only this role cannot use Desk, and so cannot open the read-only records it is granted below. Give auditors a Desk role as well.

## Level 1: DocType permissions (what users can open)

These rows come from the DocType JSON files in the app, which `bench migrate` syncs. In the table, r = read, w = write, c = create, d = delete, e = export, R = report.

| DocType | Roles with access |
|---|---|
| eTIMS Settings | System Manager rwcd, eTIMS Administrator rwcd, eTIMS Auditor r |
| TIS Device Initialization | System Manager rwcd, eTIMS Administrator rwcdeR, eTIMS Manager rwceR, eTIMS Auditor reR, Sales User / Purchase User / Stock User rwceR |
| Tax Branch Office | System Manager rwcdeR, eTIMS Administrator rwcdeR, eTIMS Manager rwcdeR, Sales User rwceR, eTIMS Auditor reR |
| TIS Communication Key | System Manager rwcdeR, eTIMS Administrator rwcdeR, Sales User rwceR, eTIMS Auditor reR |
| eTIMS Sales Receipt | System Manager rwcdeR, eTIMS Administrator rwcdeR, eTIMS Manager rwcdeR, Sales User rwceR, eTIMS Sales Clerk rwceR, eTIMS Auditor reR |
| eTIMS Invoice Queue | System Manager rwcdeR, eTIMS Administrator rwceR, eTIMS Auditor reR |
| eTIMS Stock Release Number | System Manager rwcdeR, eTIMS Administrator rwcdeR, eTIMS Manager rwcdeR, eTIMS Store Keeper rwceR, Sales/Purchase/Stock User rwceR, eTIMS Auditor reR |
| eTIMS Purchase Invoice | System Manager rwcdeR, Sales User rwcdeR, eTIMS Manager rweR, eTIMS Purchase Clerk reR, eTIMS Auditor reR |
| eTIMS Notice | System Manager rwcdeR, Sales User rwcdeR, eTIMS Administrator rwcdeR, eTIMS Manager rwcdeR, eTIMS Auditor reR |
| Error Logging | System Manager rwcdeR, eTIMS Administrator rwcdeR, eTIMS Manager rwceR, Sales User reR, eTIMS Auditor reR |
| eTIMS Code Information, eTIMS Branch Information, eTIMS Item/Stock/Purchase/Import Item Information | System Manager rwcd, Sales User rwcd |
| eTIMS Branch User, eTIMS Code Classification, eTIMS Item Classification, eTIMS Country, eTIMS Packing Unit, eTIMS Quantity Unit, eTIMS Insurance | System Manager rwcdeR, Sales User rwcdeR |

The full row for each DocType is on its [reference page](../reference/README.md).

### Roles with no DocType rows

- **`eTIMS Operator`** has no permission row on any app DocType. An Operator can only open eTIMS screens through another role, for example `Sales User`.
- **`eTIMS Sales Clerk`** has rows only on **eTIMS Sales Receipt**.
- **`eTIMS Purchase Clerk`** has rows only on **eTIMS Purchase Invoice** (read only).

### What `before_install` adds

`before_install()` runs three steps in order:

1. `create_etims_roles()` creates the seven roles.
2. `update_existing_doctype_permissions()` removes **delete** for Sales User, Purchase User and Stock User on seven DocTypes: eTIMS Stock Release Number, eTIMS Sales Receipt, TIS Device Initialization, Tax Branch Office, TIS Communication Key, eTIMS Code Information and eTIMS Settings.
3. `add_etims_role_permissions()` appends eTIMS role rows to ten DocTypes, but only where the role has no row yet. For example, it adds Operator and all three clerk roles to **eTIMS Code Information**.

Steps 2 and 3 skip any DocType that does not exist yet (`if not frappe.db.exists("DocType", ...)`).

> **Unverified:** on a fresh install, `before_install` runs before the app's own DocTypes are created. Steps 2 and 3 would then find none of these DocTypes and change nothing, so only the JSON rows in the table above would apply. Inspect **Role Permissions Manager** on your site to confirm.

## Level 2 and 3: runtime checks in `utils/permissions.py`

The module defines many helpers. Only these are called from app code:

| Helper | Rule | Called from |
|---|---|---|
| `can_sync_to_etims(doctype)` | `True` only for `eTIMS Administrator`, `eTIMS Manager` or `eTIMS Operator`. `System Manager` alone is **not** enough | Item registration and import update (`custom_methods/item.py`), stock release sync (`custom_methods/stock_release.py`), every search button on [eTIMS Code Information](../reference/etims-code-information.md), eTIMS Item Information, eTIMS Stock Information, and `eTIMS Stock Release Number.on_submit` |
| `can_modify_doctype(doctype, perm_type)` | Admin: always yes. Auditor: read only. Delete on a critical DocType: Manager only. Operator: read/write/create on eTIMS Code Information, eTIMS Notice and eTIMS Customer. Clerks and Store Keeper: non-delete on their own DocTypes. Manager: yes. Everyone else: `frappe.has_permission` | `custom_methods/payment_entry.py`, `purchase_invoice.py`, `purchase_order.py`, `etims_purchase_order_tracking/api.py` |
| `can_delete_doctype(doctype)` | `can_modify_doctype(doctype, "delete")` | `eTIMS Stock Release Number.on_trash` |
| `validate_branch_access(doc)` | See [Branch isolation](#branch-isolation) | `eTIMS Stock Release Number.validate`, only when **Enable RBAC** is on |
| `log_permission_check(...)` | Inserts an `Error Logging` record | `eTIMS Stock Release Number.on_submit`, only when **Enable RBAC** is on |

When `can_sync_to_etims` fails in the code-information, item and stock-information controllers, the user sees `Permission Denied: you do not have permission to sync to eTIMS.` In the stock release paths the message is `Permission Denied: You do not have permission to sync to eTIMS. This action requires eTIMS Administrator, Manager, or Operator role.`

**Consequence:** a user who has only `System Manager`, or only a clerk or Store Keeper role, cannot register Items with KRA or run code searches. Give that user `eTIMS Operator` or higher.

Critical DocTypes, for the purposes of `can_modify_doctype`: eTIMS Stock Release Number, eTIMS Sales Receipt, TIS Device Initialization, Tax Branch Office, TIS Communication Key, eTIMS Settings.

> **Known issue:** when **Enable RBAC** is on, `eTIMS Stock Release Number.on_submit` calls `require_sync_permission(lambda: None)()`. `require_sync_permission` takes no arguments, so this line raises a `TypeError`, and submitting a Stock Release Number fails while RBAC is enabled. See [Stock Release Numbers](../workflows/stock-release-numbers.md).

## Branch isolation

`validate_branch_access(doc)` works as follows:

1. Returns immediately (no check) for the `Administrator` user, and for anyone with `System Manager`, `eTIMS Administrator` or `eTIMS Manager`.
2. Finds the user's branch from their default `User Permission` on `Tax Branch Office`. If there is none and exactly one active `TIS Device Initialization` exists, it uses that device's branch.
3. If there is still no branch, it throws `Permission Denied: You must be assigned to a Tax Branch Office. Please contact your administrator.`
4. If the document has a `tax_branch_office` value that differs from the user's branch, it throws `Permission Denied: You do not have access to branch <doc_branch>. Your assigned branch is <user_branch>.`

How to assign a branch is described in [Branches](branches.md).

### Settings that have no effect

[eTIMS Settings](etims-settings.md) has a **Role-Based Access Control** section. In the current code:

| Setting | Read by | Effect |
|---|---|---|
| `enable_rbac` | `is_rbac_enabled()` | Turns on the branch check and permission logging on eTIMS Stock Release Number only |
| `enforce_branch_isolation` | `is_branch_isolation_enforced()`, which is never called | None |
| `allow_cross_branch_operations` | `is_cross_branch_allowed()`, which is never called | None. Managers are always exempt from the branch check |
| `enable_permission_logging` | `is_permission_logging_enabled()`, which is never called | None. `log_permission_check` is controlled by `enable_error_logging` instead |

## Permission audit records

`log_permission_check(doctype, action, result)` returns without doing anything if `enable_error_logging` is off. Otherwise it inserts an [Error Logging](../reference/error-logging.md) record:

- **Title:** `Permission Check: <action> on <doctype>`
- **Description:** lines for `User`, `Doctype`, `Action`, `Result` (`Granted`/`Denied`) and `Branch`

The only caller passes `result=True` **before** the permission check runs, so every record says `Granted`.

## Assigning roles

1. Open the **User** record.
2. In the user's **Roles** section, tick the eTIMS roles.
3. Save.

The eTIMS roles do not replace ERPNext roles. To create and submit a Sales Invoice, Purchase Invoice or Stock Entry, a user still needs the usual ERPNext roles for that document.

## Wizard and settings access

- The [Setup Wizard](setup-wizard.md) methods accept only `System Manager` or `eTIMS Administrator`.
- `can_manage_settings()` (eTIMS Administrator only) is defined but not called. Access to eTIMS Settings comes from its DocType rows: System Manager and eTIMS Administrator can write, eTIMS Auditor can read.
- The app tile shown on `/apps` (`add_to_apps_screen`, `has_permission: check_app_permission`) is hidden from Website Users and shown to every Desk user.
