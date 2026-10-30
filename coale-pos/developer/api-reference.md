---
title: API Reference
order: 50
---

Coale POS exposes **189 whitelisted methods** across 31 Python modules under `coale_pos/api/`. All methods are callable via Frappe's standard RPC mechanism:

```
POST /api/method/<dotted.path>
Content-Type: application/json
X-Frappe-CSRF-Token: <token>

{ "param1": "value1", ... }
```

The CSRF token for a logged-in session is returned by `coale_pos.api.auth.get_csrf_token`.

## Inventory script

The count of 189 was produced by the following AST script (run against `coale_pos/api/*.py`, excluding `test_*.py` and `__init__.py`):

```python
import ast, os

API_DIR = "coale_pos/api"
count = 0
for fname in sorted(os.listdir(API_DIR)):
    if not fname.endswith(".py") or fname.startswith("test_") or fname == "__init__.py":
        continue
    with open(os.path.join(API_DIR, fname)) as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef):
            continue
        for deco in node.decorator_list:
            is_wl = (isinstance(deco, ast.Call) and
                     isinstance(deco.func, ast.Attribute) and
                     deco.func.attr == "whitelist") or \
                    (isinstance(deco, ast.Attribute) and deco.attr == "whitelist")
            if is_wl:
                count += 1
print(count)  # → 189
```

## Sub-pages

The 189 methods are grouped into five pages by functional area:

| Page | Modules | Method count |
|---|---|---|
| [api-sales.md](api-sales.md) | `pos`, `order_api`, `past_orders`, `exchange`, `checkout`, `print`, `serial_batch`, `bundles` | ~67 |
| [api-session-and-auth.md](api-session-and-auth.md) | `session_management`, `auth`, `permission`, `biometric_auth`, `secret_key_auth_api`, `heartbeat`, `activity_log` | ~30 |
| [api-pricing-and-offers.md](api-pricing-and-offers.md) | `pricing`, `pricing_rules`, `offers`, `coupon`, `loyalty`, `gift_card`, `store_credit`, `customer_credit`, `contactless_payment`, `ai_recommendations` | ~52 |
| [api-inventory.md](api-inventory.md) | `stock_entry`, `offline_sync`, `cache`, `purchase_pricing`, `store_management` | ~30 |
| [api-devices-and-system.md](api-devices-and-system.md) | `settings`, `iot_devices`, `approvals` | ~10 |

## Common response shape

All methods follow a consistent envelope:

```json
{
  "success": true,
  "<data-key>": ...,
  "message": "Optional human-readable status"
}
```

On failure:

```json
{
  "success": false,
  "message": "Error description"
}
```

Some methods (primarily those that raise `frappe.PermissionError` or `frappe.ValidationError`) return a standard Frappe error response with HTTP 403 or 417 rather than a `success: false` envelope.

## Permission model

Most methods gate access through one or more of these mechanisms (applied at the start of the function body):

| Guard | What it does |
|---|---|
| `frappe.has_permission(doctype, perm, throw=True)` | Frappe standard document permission check |
| `require_pos_access(pos_profile, capability)` | Checks POS Profile assignment and optionally the capability field from POS Role Permission |
| `frappe.only_for(["System Manager", "POS Manager"])` | Restricts to specific roles; throws 403 otherwise |
| `check_permission(capability)` | Returns `{allowed, message}` from POS Role Permission; caller decides whether to throw |

Methods decorated with `@frappe.whitelist(allow_guest=True)` are callable without a session cookie; these are limited to IoT device callbacks and QR payment webhooks.

## Authentication

All standard methods require a valid Frappe session cookie. Obtain it by:

```bash
curl -X POST http://<site>/api/method/login \
  -H "Content-Type: application/json" \
  -d '{"usr": "cashier@example.com", "pwd": "password"}'
# Response sets the 'sid' cookie
```

Then include the `sid` cookie and the `X-Frappe-CSRF-Token` header (fetched from `coale_pos.api.auth.get_csrf_token`) on all subsequent calls.
