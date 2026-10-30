---
title: POS Auth Log
order: 60
---

`POS Auth Log` records every PIN authentication attempt made in the cashier UI. A new entry is created by `coale_pos.coale_pos.doctype.pos_auth_log.pos_auth_log.create_auth_log` regardless of whether the attempt succeeded or failed. Managers and System Managers can query these records to investigate suspicious activity, troubleshoot repeated failures, or audit who performed a sensitive operation.

![POS Auth Log list view](../images/pos-auth-log-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | No |
| Naming rule | Naming series `AUTH-LOG-.YYYY.-` |
| Submittable | No |
| Track Changes | Yes |
| Editable grid | Yes |

## Fields

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Series | `naming_series` | Select | ✅ | `AUTH-LOG-.YYYY.-` | Document name prefix. Names look like `AUTH-LOG-2026-00001`. |
| POS User Name | `pos_user_name` | Data | ✅ | — | The `POS Secret Key.pos_user_name` that was used (or attempted) in this authentication. |
| Action | `action` | Select | ✅ | — | The operation that required authentication. Options: `Order`, `Payment`, `Discount`, `Remove Discount`, `Void`, `Return`, `Return Mode`, `Close Session`, `Clear Cart`, `Exit Kiosk`, `Session`. |
| Success | `success` | Check | — | 0 | 1 if the PIN was correct and the action was authorised; 0 if it failed. |
| Timestamp | `timestamp` | Datetime | ✅ | — | Set by `before_insert` to `now_datetime()` if not already provided. |
| Order Reference | `order_reference` | Data | — | — | Name of the Sales Invoice or order being processed, if applicable. |
| IP Address | `ip_address` | Data | — | — | Captured from `frappe.local.request_ip` in `before_insert`. This uses the correct Frappe API that resolves `X-Forwarded-For` behind a proxy. |
| Session ID | `session_id` | Data | — | — | Frappe session SID, captured from `frappe.session.sid` in `before_insert`. |
| Failure Reason | `failure_reason` | Small Text | — | — | Human-readable reason for a failed attempt. Visible only when `success = 0`. |

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | — |
| POS Manager | ✅ | — | — | — |
| POS Cashier | — | — | — | — |

POS Cashiers cannot read audit logs directly. Logs are created with `ignore_permissions=True` by the backend, not by cashier user input.

## Controller behaviour

`POSAuthLog.before_insert()` runs before every insert:

1. Sets `timestamp` to `now_datetime()` if not provided.
2. Captures `ip_address` from `frappe.local.request_ip` (correct; the earlier broken version used the non-existent `frappe.utils.get_request_ip()`, causing every HTTP-triggered log attempt to silently fail — see the comment in `pos_auth_log.py`).
3. Captures `session_id` from `frappe.session.sid`.

`create_auth_log()` (module-level function) wraps all inserts in a try/except so that logging failures never interrupt the main transaction.

## Query API

Two whitelisted methods are available to managers for monitoring dashboards:

```python
# Get recent attempts (last N hours, optional filters)
@frappe.whitelist()
def get_recent_auth_attempts(hours=24, pos_user_name=None, action=None):
    frappe.only_for(["System Manager", "POS Manager"])
    ...  # returns up to 100 records

# Count failed attempts for a specific user in the last N minutes
@frappe.whitelist()
def get_failed_attempts_count(pos_user_name, minutes=30):
    frappe.only_for(["System Manager", "POS Manager"])
    ...
```

Both require System Manager or POS Manager role.

> **Known issue (fixed):** `before_insert` previously called `frappe.utils.get_request_ip()`, which does not exist. Every attempt to create a log entry triggered an `AttributeError` in the `except` block of `create_auth_log`, swallowing the error silently. Scripts and bench console calls were unaffected (no HTTP request object). The fix uses `frappe.local.request_ip`, which is set by `HTTPRequest.set_request_ip()` and resolves `X-Forwarded-For` correctly.

## Common queries

**All failed attempts in the last hour:**

```
Desk → POS Auth Log → filter: success = 0, timestamp > [1 hour ago]
```

**Audit trail for a specific order:**

```
Desk → POS Auth Log → filter: order_reference = [invoice name]
```

**Activity for a specific cashier PIN:**

```
Desk → POS Auth Log → filter: pos_user_name = [name]
```

## Related pages

- [POS Secret Key](./pos-secret-key.md)
- [Cashier authentication](../getting-started/cashier-authentication.md)
