---
title: API — Session & Auth
order: 52
---

Session lifecycle, authentication, permissions, biometric login, PIN-based auth, and the activity log API. Source files: `session_management.py`, `auth.py`, `permission.py`, `biometric_auth.py`, `secret_key_auth_api.py`, `heartbeat.py`, `activity_log.py`.

## session_management.py

### `get_or_create_opening_entry`
`coale_pos.api.session_management.get_or_create_opening_entry(pos_profile: str) → dict`

Multi-user aware: checks for an active `POS Opening Entry` for the profile. If one exists and the current user can join it, returns it. If none exists, returns default values for opening a new session.

Permission: `require_pos_access(pos_profile)`.  
Returns: `{"success": true, "has_opening": bool, "opening_entry": {...}|null, "defaults": {...}|null}`.

---

### `initialize_pos_session`
`coale_pos.api.session_management.initialize_pos_session(pos_profile, company, payment_balances, opening_notes, cash_float, card_float, mpesa_float, other_float) → dict`

Creates a `POS Opening Entry` document. Validates for duplicate open sessions. Auto-populates payment methods from the POS Profile.

`payment_balances` is a JSON string: `{"Cash": 5000, "M-Pesa": 0}`. The legacy `cash_float`, `card_float`, etc. parameters are still accepted for backward compatibility.

Permission: `require_pos_access(pos_profile, capability="can_open_session")`.  
Returns: `{"success": true, "opening_entry": "<name>", "message": "..."}`.

---

### `get_current_session`
`coale_pos.api.session_management.get_current_session(pos_profile: str) → dict`

Returns the current user's active session for the profile, or `{"has_session": false}`.

---

### `validate_pos_session`
`coale_pos.api.session_management.validate_pos_session(session_name: str) → dict`

Checks that the session exists, is open, and belongs to the current user. Used as a heartbeat validation.

---

### `get_session_stats`
`coale_pos.api.session_management.get_session_stats(session_name: str) → dict`

Returns live session statistics: invoice count, total sales, per-payment-mode totals. Queries `tabSales Invoice` directly for real-time numbers.

---

### `get_closing_entry_data`
`coale_pos.api.session_management.get_closing_entry_data(opening_entry: str) → dict`

Assembles all the data needed to populate the closing form: expected totals from the system, opening amounts, and invoice list.

---

### `create_pos_closing_entry`
`coale_pos.api.session_management.create_pos_closing_entry(opening_entry, closing_amounts, closing_notes) → dict`

Creates and submits a `POS Closing Entry`. Validates for unsubmitted invoices first. Requires `can_close_session`.

---

### `check_existing_closing_entry`
`coale_pos.api.session_management.check_existing_closing_entry(opening_entry: str) → dict`

Returns whether a submitted closing entry already exists for the session.

---

### `get_variance_threshold`
`coale_pos.api.session_management.get_variance_threshold() → dict`

Returns the allowed cash variance amount from `Coale POS Settings`. Used by the closing dialog to warn or block on variance.

---

### `sync_opening_entry`
`coale_pos.api.session_management.sync_opening_entry(pos_profile, session_data) → dict`

Used by the offline sync flow to create a `POS Opening Entry` on the server from data collected while offline.

---

## auth.py

### `get_csrf_token`
`coale_pos.api.auth.get_csrf_token()` — `methods=["GET"]`

Returns the current CSRF token for the session. Used by the frontend on startup before making mutating API calls.

Permission: Authenticated session only (`allow_guest=False` implied).

---

## permission.py

### `has_app_permission`
`coale_pos.api.permission.has_app_permission() → bool`

Called by `add_to_apps_screen` to control visibility of the POS tile. Returns `True` if the user holds **POS Cashier**, **POS Sales Person**, or **POS Manager** role, or is listed in any POS Profile's **Applicable for Users** table.

---

### `get_user_pos_permissions`
`coale_pos.api.permission.get_user_pos_permissions(pos_profile: str) → dict`

Returns the full capability map for the current user and the given POS Profile. The map is computed from the `POS Role Permission` record that matches the user's highest-priority POS role.

Requires: System Manager or POS Manager.  
Returns: `{"can_apply_discount": bool, "max_discount_percent": float, "can_process_return": bool, ...}`.

---

### `check_permission`
`coale_pos.api.permission.check_permission(capability: str) → dict`

Returns `{"allowed": bool, "message": "..."}` for a single capability. Used inline by API methods to gate actions.

---

### `get_all_role_permissions`
`coale_pos.api.permission.get_all_role_permissions() → dict`

Returns all `POS Role Permission` records. Requires System Manager or POS Manager.

---

## biometric_auth.py

WebAuthn-based biometric login. The flow is: `get_registration_options` → browser calls `navigator.credentials.create()` → `complete_registration`. Then: `get_authentication_options` → browser calls `navigator.credentials.get()` → `verify_authentication`.

### `get_registration_options`
`coale_pos.api.biometric_auth.get_registration_options(pos_user_name: str) → dict`

Generates a WebAuthn PublicKeyCredentialCreationOptions challenge. Challenge is stored in Redis for 300 s. Returns the challenge options to pass to `navigator.credentials.create()`.

### `complete_registration`
`coale_pos.api.biometric_auth.complete_registration(pos_user_name, credential_data) → dict`

Verifies and stores the new credential in `POS Secret Key.custom_biometric_credentials` (JSON array). Existing credentials for the same `pos_user_name` are preserved (a user may enroll multiple devices).

### `get_authentication_options`
`coale_pos.api.biometric_auth.get_authentication_options(pos_user_name: str) → dict`

Generates a WebAuthn assertion challenge. Returns the challenge to pass to `navigator.credentials.get()`.

### `verify_authentication`
`coale_pos.api.biometric_auth.verify_authentication(pos_user_name, assertion_data) → dict`

Verifies the assertion against the stored credential. On success returns `{"success": true, "user": "..."}` indicating the POS user is authenticated.

### `get_biometric_status`
`coale_pos.api.biometric_auth.get_biometric_status(pos_user_name) → dict`

Returns whether the user has enrolled credentials and the count of enrolled authenticators.

### `remove_biometric_credential`
`coale_pos.api.biometric_auth.remove_biometric_credential(pos_user_name, credential_id) → dict`

Removes a single credential by `credential_id` from the stored JSON array.

### `check_webauthn_support`
`coale_pos.api.biometric_auth.check_webauthn_support() → dict`

Server-side check (always returns `{"supported": true}` because WebAuthn support is a browser capability check; the actual check is done client-side via `window.PublicKeyCredential`).

---

## secret_key_auth_api.py

PIN-based authentication: cashier taps a tile, types their PIN, and is authenticated without entering a full Frappe password. PINs are stored as bcrypt hashes in the `POS Secret Key` DocType.

### `verify_pos_secret_key`
`coale_pos.api.secret_key_auth_api.verify_pos_secret_key(user_name, secret_key) → dict`

Verifies the entered PIN against the stored bcrypt hash. Returns `{"success": true, "user": "..."}` on match. Rate-limited to prevent brute force.

### `get_all_pos_users`
`coale_pos.api.secret_key_auth_api.get_all_pos_users() → dict`

Returns all `POS Secret Key` records (user display names and avatars) for the cashier selection grid. Requires POS Manager.

---

## heartbeat.py

### `ping`
`coale_pos.api.heartbeat.ping() → dict`

Returns `{"status": "ok", "timestamp": "..."}`. Called periodically by the frontend to detect connectivity loss and trigger the offline mode switch.

Permission: `allow_guest=False` (logged-in only).

---

## activity_log.py

See [Activity Log](../administration/activity-log.md) for the full description. Summary of whitelisted methods:

| Method | Line | Permission | Description |
|---|---|---|---|
| `log_pos_activity(action, reference_doctype, reference_name, details, pos_profile, session_id, offline_id)` | 46 | Reads reference doc | Write one audit entry |
| `get_pos_activity_log(filters, limit, offset, order_by)` | 169 | POS Manager / Sys Mgr | Fetch log with filters |
| `get_user_activity_summary(user, from_date, to_date)` | 283 | POS Manager / Sys Mgr | Per-cashier summary |
| `log_session_activity(session_name, action, details)` | 445 | Authenticated | Log a session event |
| `get_action_types()` | 499 | Authenticated | Return ACTION_TYPES dict |
| `sync_offline_activity_logs(logs)` | 517 | Authenticated | Flush offline log queue |
