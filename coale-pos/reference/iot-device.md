---
title: IoT Device
order: 90
---

The **IoT Device** DocType registers a physical device (RFID reader, shelf sensor, weight sensor, camera, or other) that reports stock data to Coale POS via a heartbeat HTTP endpoint. Each device authenticates with an encrypted API key stored in Frappe's `__Auth` table.

See [Hardware and IoT Devices](../workflows/hardware-and-iot-devices.md) for the configuration walkthrough.

## Naming

Named by the `device_id` field (naming rule: `By fieldname`). The `device_id` is unique — you cannot register two devices with the same identifier.

## Fields

| Label | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Device ID** | `device_id` | Data | ✓ | — | Unique identifier for this device. Used as the document name and in the heartbeat call. Example: `RFID-SHELF-A1`. |
| **Device Type** | `device_type` | Select | ✓ | — | One of: `RFID Reader`, `Shelf Sensor`, `Weight Sensor`, `Camera`, `Other`. Controls how the system interprets incoming data. |
| **Status** | `status` | Select | — | `Active` | `Active`, `Inactive`, or `Maintenance`. Only `Active` devices can send heartbeats; the API rejects heartbeats for non-Active devices. |
| **Warehouse** | `warehouse` | Link → Warehouse | ✓ | — | The warehouse this device monitors. Stock alerts created from this device are linked to this warehouse. |
| **API Key** | `api_key` | Password | ✓ | — | Shared secret the device sends on every heartbeat. Stored encrypted in Frappe's `__Auth` table; the plaintext cannot be read after saving. |
| **Last Seen** | `last_seen` | Datetime | read-only | — | Updated automatically when the heartbeat endpoint successfully validates the device. |

## Linked DocTypes

- **Warehouse** via `warehouse`.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | ✓ | — |

Only System Managers can delete devices. POS Managers can create, edit, and view them.

## Controller behaviour

No custom Python controller (`coale_pos.coale_pos.doctype.iot_device.iot_device.py` is empty). All logic is in `coale_pos.api.iot_devices`:

### `heartbeat(device_id, api_key)`

`allow_guest=True` — the endpoint is publicly accessible without a session cookie. However, `frappe.has_permission("IoT Device", "write", throw=True)` is called before the write. This gate currently prevents unauthenticated devices from updating `last_seen` (see the known issue below).

The heartbeat flow:

1. Query `IoT Device` for `device_id` where `status = "Active"`.
2. Call `get_decrypted_password("IoT Device", device, fieldname="api_key")` to retrieve the plaintext key.
3. Compare with `hmac.compare_digest(stored_key.encode(), api_key.encode())` — constant-time to prevent timing attacks.
4. If valid: `frappe.db.set_value("IoT Device", device, "last_seen", now_datetime())`.
5. Return `{"success": true, "message": "OK"}`.

> **Known issue:** The `allow_guest=True` + write-permission check combination means device heartbeats only succeed when the device authenticates as a Frappe user (API key/secret pair, not just the `api_key` field on the record). Unauthenticated HTTP POSTs will fail the permission gate. A fix requires either removing `frappe.has_permission` (acceptable given the HMAC check) or using `allow_guest=False` with Frappe API token authentication.

### `regenerate_api_key(device_id)`

Requires `write` permission on IoT Device. Generates a 32-character random hash, saves it as the new `api_key`, and returns it in the response. The response is the only time the plaintext key is visible — copy it immediately.

### `get_devices(warehouse, device_type, status)`

Requires `read` permission. Returns a list of device records filtered by the provided parameters.

## Related pages

- [Hardware and IoT Devices](../workflows/hardware-and-iot-devices.md)
- [Stock Alert](./stock-alert.md)
