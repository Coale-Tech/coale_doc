---
title: POS Role Permission
order: 40
---

`POS Role Permission` is a Coale POS DocType with one record per Frappe role that controls what users in that role can do inside the **cashier UI**. It is a finer-grained layer on top of standard Frappe DocType permissions, which only cover server-side CRUD access.

![POS Role Permission list](../images/pos-role-permission-01-list.png)

![POS Role Permission form showing all permission groups](../images/pos-role-permission-02-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | No |
| Naming rule | By fieldname: `role` |
| Submittable | No |
| Track Changes | Yes |

## Fields

### Top-level

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Role | `role` | Link → Role | ✅ | — | The Frappe role this record applies to. Unique; one record per role. |
| Enabled | `enabled` | Check | — | 1 | When off, users in this role fall back to `_DEFAULT_PERMISSIONS` (minimal baseline) as if no record existed. |

### Sales Permissions section

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Can Process Payment | `can_process_payment` | Check | 1 | Allow completing a sale (submitting the invoice and recording payment). |
| Can Apply Discount | `can_apply_discount` | Check | 1 | Allow applying a cart-level percentage or fixed-amount discount. |
| Max Discount % | `max_discount_percent` | Float | 100 | Maximum discount this role may apply (0–100). The `validate()` method clamps it to this range. Visible only when `can_apply_discount` is on. |
| Can Edit Price | `can_edit_price` | Check | 0 | Allow inline price editing of individual cart items. |
| Can Create Order | `can_create_order` | Check | 1 | Allow saving a draft order before payment (Order Mode). |

### Return & Exchange Permissions section

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Can Process Return | `can_process_return` | Check | 0 | Allow processing refunds from the past orders panel. |
| Can Process Exchange | `can_process_exchange` | Check | 0 | Allow processing exchanges (return one item + purchase another in one flow). |
| Can Issue Store Credit | `can_issue_store_credit` | Check | 0 | Allow emitting store credit on a return. |
| Can Issue Refund | `can_issue_refund` | Check | 0 | Allow cash or card refunds on a return. |

### Session Permissions section

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Can Open Session | `can_open_session` | Check | 1 | Allow creating and submitting a POS Opening Entry. |
| Can Close Session | `can_close_session` | Check | 1 | Allow creating and submitting a POS Closing Entry. |
| Can View All Sessions | `can_view_all_sessions` | Check | 0 | Allow seeing sessions opened by other users. When off, only the current user's sessions are visible. |

### Access Permissions section

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Can View Past Orders | `can_view_past_orders` | Check | 1 | Allow opening the past orders panel. |
| Can View Reports | `can_view_reports` | Check | 0 | Allow accessing the reports tab in the sidebar. |
| Can Manage Customers | `can_manage_customers` | Check | 1 | Allow creating and editing customers from the POS. |
| Can Manage Inventory | `can_manage_inventory` | Check | 0 | Allow opening the stock entry screen (`/coale-pos/pos/stock`). |

### Gift Card & Store Credit Permissions section

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Can Manage Gift Cards | `can_manage_gift_cards` | Check | 0 | Allow issuing new gift cards and adjusting balances. |
| Can Manage Store Credit | `can_manage_store_credit` | Check | 0 | Allow viewing and adjusting customer store credit balances. |
| Can Redeem Gift Card | `can_redeem_gift_card` | Check | 1 | Allow using a gift card as a payment mode in the checkout dialog. |
| Can Redeem Store Credit | `can_redeem_store_credit` | Check | 1 | Allow using store credit as a payment mode. |
| Can Direct Checkout | `can_direct_checkout` | Check | 0 | Allow using the quick-checkout path that bypasses the cart (straight to payment). |
| Can Skip Secret Key on Checkout | `can_skip_secret_key_on_checkout` | Check | 0 | Allow skipping the PIN prompt when finalising an order — useful for cashiers completing orders already authorized by a sales person who entered their PIN. |

## Permissions (who can edit POS Role Permission records)

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | ✅ |
| POS Manager | ✅ | ✅ | ✅ | ✅ |

## Controller behaviour

`POSRolePermission.validate()` enforces that `max_discount_percent` is clamped to the range 0–100:

```python
if self.max_discount_percent < 0:
    self.max_discount_percent = 0
elif self.max_discount_percent > 100:
    self.max_discount_percent = 100
```

## How permissions are loaded at runtime

`coale_pos.api.permission.get_user_pos_permissions()` is a whitelisted endpoint called when the cashier UI starts. It:

1. Checks whether the user has an admin role (`System Manager` or `POS Manager`). If so, returns `_FULL_PERMISSIONS` without consulting any records.
2. Looks up all `POS Role Permission` records for roles held by the current user (via `frappe.get_roles()`).
3. Merges results with a logical OR (if any matching role grants a permission, the user has it).
4. Falls back to `_DEFAULT_PERMISSIONS` if no matching record exists.

The merged result is cached in the `pos.js` Pinia store for the duration of the browser session.

## Default permissions fallback

When no `POS Role Permission` record exists for a user's role:

```python
_DEFAULT_PERMISSIONS = {
    "can_process_payment": True,
    "can_apply_discount": False,
    "max_discount_percent": 0,
    "can_edit_price": False,
    "can_create_order": True,
    "can_process_return": False,
    "can_process_exchange": False,
    "can_issue_store_credit": False,
    "can_issue_refund": False,
    "can_open_session": True,
    "can_close_session": False,
    "can_view_all_sessions": False,
    "can_view_past_orders": True,
    "can_view_reports": False,
    "can_manage_customers": True,
    "can_manage_inventory": False,
    "can_manage_gift_cards": False,
    "can_manage_store_credit": False,
    "can_redeem_gift_card": True,
    "can_redeem_store_credit": True,
    "can_direct_checkout": False,
    "can_skip_secret_key_on_checkout": False,
}
```

## Related pages

- [Roles and permissions](../getting-started/roles-and-permissions.md)
- [Cashier authentication](../getting-started/cashier-authentication.md)
- [POS Secret Key](./pos-secret-key.md)
