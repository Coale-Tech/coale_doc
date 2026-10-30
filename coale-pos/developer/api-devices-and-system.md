---
title: API — Devices & System
order: 55
---

IoT peripheral integration, application settings, and the approvals workflow. Source files: `settings.py`, `iot_devices.py`, `approvals.py`.

## settings.py

### `get_settings`
`coale_pos.api.settings.get_settings() → dict`

Returns the `Coale POS Settings` singleton. Fields are fetched via `frappe.get_single("Coale POS Settings")` and converted to a dict. Includes the boolean flags for all features (eTIMS integration, AI recommendations, etc.).

Permission: Authenticated.

### `update_settings`
`coale_pos.api.settings.update_settings()` — `methods=['POST']`

Updates `Coale POS Settings`. Reads JSON from the request body. Requires System Manager or POS Manager.

On success: invalidates the settings cache (`coale_pos.api.cache.invalidate_settings_cache`).  
Returns: `{"success": true, "message": "Settings updated successfully"}`.

### `get_site_info`
`coale_pos.api.settings.get_site_info() → dict`

Returns the Frappe site name and the port (for Socket.IO dev-bench connections). The site name is used as the Socket.IO namespace (`/{site_name}`). The frontend calls this on startup to configure its realtime connection.

---

## iot_devices.py

IoT Device management for barcode scanners, receipt printers, NFC readers, and cash drawers connected via IP.

### `get_devices`
`coale_pos.api.iot_devices.get_devices() → list`

Returns all `IoT Device` records. Each record includes: `name`, `device_type`, `device_name`, `ip_address`, `port`, `status`, `last_seen`.

Permission: Authenticated POS user.

### `regenerate_api_key`
`coale_pos.api.iot_devices.regenerate_api_key(device_name) → dict`

Generates a new API key for the IoT device. The device must use this key in the `X-API-Key` header on the `heartbeat` callback. Requires POS Manager.

Returns: `{"success": true, "api_key": "<new-key>"}`.

### `heartbeat`
`coale_pos.api.iot_devices.heartbeat(device_name, api_key, status_data)` — `allow_guest=True`

Called by IoT devices to report liveness. Updates `last_seen` on the `IoT Device` document and stores the `status_data` payload. `allow_guest=True` because the device does not hold a Frappe session; authentication is via the `api_key` parameter.

---

## approvals.py

The approvals workflow handles two types of requests that require a manager's authorisation before proceeding: **return approvals** and **discount approvals**.

### `get_pending_approvals`
`coale_pos.api.approvals.get_pending_approvals(approval_type, pos_profile, limit) → dict`

Returns all pending approvals. `approval_type`: `"return"`, `"discount"`, or `None` for all.

- **Return approvals:** draft Sales Invoices with `is_return = 1`.
- **Discount approvals:** draft Sales Invoices with a discount percentage exceeding the cashier's `max_discount_percent` capability.

Permission: Sales Invoice read.  
Returns: `{"returns": [...], "discounts": [...], "total_pending": int}`.

### `approve_request`
`coale_pos.api.approvals.approve_request(request_type, document_name, manager_notes) → dict`

Approves a return or discount request. Triggers the relevant workflow action (`Approve` or `Approve Discount`). Requires POS Manager.

### `reject_request`
`coale_pos.api.approvals.reject_request(request_type, document_name, rejection_reason) → dict`

Rejects a request and cancels or marks the draft invoice accordingly. Requires POS Manager.

### `check_requires_approval`
`coale_pos.api.approvals.check_requires_approval(action_type, params) → dict`

Pre-action check: given an action type (`return`, `discount`, `negative_stock`) and parameters (discount amount, qty, etc.), returns whether manager approval is required based on the current user's capabilities.

Returns: `{"requires_approval": bool, "reason": "..."}`.

### `get_approval_history`
`coale_pos.api.approvals.get_approval_history(document_name) → list`

Returns the approval history (approved/rejected events with timestamps and manager notes) for a specific invoice.

### `get_my_pending_approvals`
`coale_pos.api.approvals.get_my_pending_approvals() → dict`

Returns approval requests assigned to the current manager (or all requests if System Manager). Scoped to profiles the user manages.

### `get_approval_stats`
`coale_pos.api.approvals.get_approval_stats(pos_profile, from_date, to_date) → dict`

Returns approval statistics: count of approvals and rejections per type, average approval time, and top rejection reasons.

### `trigger_workflow_action`
`coale_pos.api.approvals.trigger_workflow_action(doctype, doc_name, action) → dict`

Triggers a Frappe workflow action (`Submit for Approval`, `Approve`, `Reject`, `Request Discount Approval`, `Approve Discount`, `Reject Discount`) on the given document. Used internally by `approve_request` and `reject_request`. Requires POS Manager or System Manager.
