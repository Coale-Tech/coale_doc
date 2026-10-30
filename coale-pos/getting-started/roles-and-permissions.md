---
title: Roles and permissions
order: 60
---

Coale POS uses three application-specific Frappe roles, a granular per-role permission document (`POS Role Permission`), and a custom app-level gate (`has_app_permission`) that decides whether a user sees the **Coale POS** icon on the Desk app launcher.

## Frappe roles created by the app

The roles are bundled as fixtures in `coale_pos/fixtures/role.json` and loaded during `bench migrate`.

| Role | Purpose |
|---|---|
| **POS Cashier** | Front-of-house cashier: ring sales, accept payments, print receipts. |
| **POS Sales Person** | Creates orders before payment (used in Order Mode); typically a floor staff member. |
| **POS Manager** | Opens/closes sessions, approves discounts and returns, views all sessions and reports. Also used as the back-office configurator role (can write Coale POS Settings). |

**System Manager** is treated as equivalent to POS Manager across all permission checks; it always has full access.

## DocType-level permissions granted at install

`coale_pos.setup.install.ensure_pos_core_permissions()` runs on `after_migrate` and idempotently grants the three POS roles read, write, create, and submit permissions on the ERPNext DocTypes that the cashier UI needs. Without these grants, cashiers would receive 403 errors on almost every API call.

Key grants:

| DocType(s) | Permissions granted to POS roles |
|---|---|
| Item, Item Group, Brand, Item Price, Price List, Bin, Batch, Serial No, Loyalty Program, Pricing Rule, … (26 DocTypes) | read |
| Customer, Address, Contact | read, write, create |
| Sales Invoice, POS Invoice | read, write, create, submit |
| POS Opening Entry, POS Closing Entry | read, write, create, submit |
| Payment Entry | read, write, create, submit |
| Coale POS Settings | read (write restricted to POS Manager + System Manager) |

POS Manager additionally gets cancel and delete on Sales Invoice, Payment Entry, Price List, Item Price, POS Closing Entry and POS Opening Entry.

## App-level gate: `has_app_permission`

`coale_pos.api.permission.has_app_permission` is registered in `hooks.py` under `add_to_apps_screen`. Frappe calls it to decide whether to show the Coale POS tile in the app launcher. A user passes if **any** of the following is true:

1. They are listed under **Applicable For Users** on any POS Profile (`POS Profile User` record exists for them).
2. They hold the **System Manager** role.
3. They hold **POS Cashier**, **POS Sales Person**, or **POS Manager**.
4. They hold **Sales User**.

## POS Role Permission

`POS Role Permission` is a Coale POS DocType (one record per Frappe role) that controls what that role can do inside the **cashier UI**. It is separate from Frappe DocType permissions; it governs UI-level actions.

See [POS Role Permission reference](../reference/pos-role-permission.md) for all fields. The table below summarises the defaults shipped in each logical group:

### Sales permissions

| Permission | Default | Notes |
|---|---|---|
| Can Process Payment | ✅ | Completing a sale |
| Can Apply Discount | ✅ | Cart-level percentage or amount discount |
| Max Discount % | 100 | Upper bound; enforced client-side and server-side |
| Can Edit Price | ❌ | Inline price editing in cart |
| Can Create Order | ✅ | Order Mode only |

### Return & exchange permissions

| Permission | Default | Notes |
|---|---|---|
| Can Process Return | ❌ | Return from past orders |
| Can Process Exchange | ❌ | Return + new purchase in one flow |
| Can Issue Store Credit | ❌ | Emit store credit on a return |
| Can Issue Refund | ❌ | Cash/card refund on return |

### Session permissions

| Permission | Default | Notes |
|---|---|---|
| Can Open Session | ✅ | Start a POS Opening Entry |
| Can Close Session | ✅ | Submit a POS Closing Entry |
| Can View All Sessions | ❌ | See other users' sessions; managers only |

### Access permissions

| Permission | Default | Notes |
|---|---|---|
| Can View Past Orders | ✅ | Past orders panel |
| Can View Reports | ❌ | Reports sidebar item |
| Can Manage Customers | ✅ | Create and edit customers from POS |
| Can Manage Inventory | ❌ | Stock entry from POS |

### Gift card & store credit permissions

| Permission | Default | Notes |
|---|---|---|
| Can Manage Gift Cards | ❌ | Issue new gift cards |
| Can Manage Store Credit | ❌ | Adjust store credit balances |
| Can Redeem Gift Card | ✅ | Use gift card as payment |
| Can Redeem Store Credit | ✅ | Use store credit as payment |
| Can Direct Checkout | ❌ | Skip cart and go straight to payment |
| Can Skip Secret Key on Checkout | ❌ | Skip PIN prompt when finalising orders (cashier role completing sales-person orders) |

> **Default fallback:** If no `POS Role Permission` record exists for a user's role, `coale_pos.api.permission._DEFAULT_PERMISSIONS` applies. Admin roles (`System Manager`, `POS Manager`) always receive full permissions regardless of whether a record exists.

## How permissions are enforced

**Client-side:** `get_user_pos_permissions()` is called at startup and cached in the `pos.js` Pinia store. The cashier UI hides or disables controls based on the returned permission flags.

**Server-side:** `coale_pos.api.permission.require_pos_access()` and `check_permission()` are called on sensitive API endpoints (discount, return, void, etc.) and throw `frappe.PermissionError` if the user's role does not have the required flag.

The secret key (`POS Secret Key`) is an additional **attribution** layer — it identifies which staff member on a shared terminal performed an action — but it does not replace role-based permission checks. See [Cashier authentication](./cashier-authentication.md) for details.

## Role-to-action mapping summary

| Action | POS Cashier | POS Sales Person | POS Manager |
|---|---|---|---|
| Open/close session | ✅ (configurable) | ✅ (configurable) | ✅ |
| Ring sale | ✅ | ✅ | ✅ |
| Apply discount | Configurable | Configurable | ✅ |
| Process return | Configurable | Configurable | ✅ |
| View all sessions | ❌ | ❌ | ✅ |
| View reports | ❌ | ❌ | ✅ |
| Manage inventory | ❌ | ❌ | ✅ |
| Configure Coale POS Settings | ❌ | ❌ | ✅ |
| Cancel invoices | ❌ | ❌ | ✅ |
