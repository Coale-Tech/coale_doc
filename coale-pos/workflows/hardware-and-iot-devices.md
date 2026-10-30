---
title: Hardware and IoT Devices
order: 280
---

Coale POS integrates with physical hardware at the till and in the warehouse. This page covers the supported device types, how to configure them, and how the heartbeat mechanism keeps their status current. For the full field reference see [IoT Device](../reference/iot-device.md).

## Supported hardware categories

### Receipt printers

Two print methods are supported, selected via **Default Print Method** in [Coale POS Settings](../reference/coale-pos-settings.md):

| Method | How it works | Configuration |
|---|---|---|
| **Browser** | Opens the browser's print dialog (or a print preview) — works without any extra software. | No extra setup. |
| **Thermal** | Sends ESC/POS commands to an HTTP print server running locally on the device (e.g. `escpos-server`). | Set **Thermal Printer URL** to the print server's URL, e.g. `http://localhost:8080/print`. |

The `printService.js` (`frontend/src/services/printService.js`) reads the setting and dispatches to the appropriate backend. The Desk-side print format is `Coale POS Receipt` (`print_format/coale_pos_receipt/`).

### Barcode scanners

Two modes are supported:

- **Scan gun / USB HID scanner**: connects as a keyboard. Enable **Enable Barcode Input Field** in Coale POS Settings to show a text input the scanner types into.
- **Camera scanner**: enable **Enable Camera Scanner** in Coale POS Settings. The `BarcodeScanner` component (`frontend/src/components/pos/BarcodeScanner.vue`) opens the device camera and decodes barcodes using the BarcodeDetector API or a JS library. A permission prompt appears on first use.

### Cash drawers

Cash drawers are triggered by a printer port command (DK kick). Coale POS does not currently include a dedicated cash-drawer API. If your thermal printer's ESC/POS server supports the drawer-kick command, it fires automatically when a receipt is printed via the Thermal path.

> **Unverified:** No dedicated cash-drawer API or setting was found in the source code. The drawer kick, if supported, depends entirely on the ESC/POS server implementation.

### IoT inventory devices

The **IoT Device** DocType (`coale_pos/coale_pos/doctype/iot_device/`) models RFID readers, shelf sensors, weight sensors, cameras, and other networked devices that report stock counts.

## IoT Device configuration

![IoT Device list](../images/hardware-and-iot-devices-01-device-list.png)

### 1. Create an IoT Device record

Go to **Desk → IoT Device → New** (or open the list from the POS Dashboard sidebar).

| Field | Type | Required | Description |
|---|---|---|---|
| **Device ID** | Data (unique) | ✓ | Unique identifier for the device (e.g. `RFID-SHELF-001`). The document is named by this field. |
| **Device Type** | Select | ✓ | One of: RFID Reader, Shelf Sensor, Weight Sensor, Camera, Other. |
| **Status** | Select | — | Active (default), Inactive, or Maintenance. |
| **Warehouse** | Link → Warehouse | ✓ | The warehouse this device monitors. |
| **API Key** | Password | ✓ | A shared secret the device sends on every heartbeat. Stored encrypted in `__Auth`. |
| **Last Seen** | Datetime | read-only | Updated automatically each time a valid heartbeat arrives. |

### 2. Generate an API key

Either enter a key manually or use the **Regenerate API Key** button (calls `coale_pos.api.iot_devices.regenerate_api_key`). The new key is shown once in the response — copy it to the device firmware now; it cannot be read back after saving.

> **Security note:** `api_key` is a Password fieldtype, so the raw value is stored in the encrypted `__Auth` table. The heartbeat endpoint authenticates with HMAC comparison via `hmac.compare_digest` to prevent timing attacks.

### 3. Configure the device

Programme the device with:

- The Frappe site URL: `http://<your-host>/api/method/coale_pos.api.iot_devices.heartbeat`
- `device_id`: the Device ID you chose in step 1.
- `api_key`: the key from step 2.
- Heartbeat interval: typically 30–60 seconds.

## Heartbeat mechanism

Every heartbeat call (`iot_devices.py`, `heartbeat(device_id, api_key)`):

1. Queries the `IoT Device` table for `device_id` where `status = "Active"`.
2. Decrypts the stored key using `get_decrypted_password`.
3. Uses `hmac.compare_digest(stored_key, submitted_key)` to compare — constant-time to resist timing attacks.
4. If the key matches: sets `last_seen = now_datetime()` via `frappe.db.set_value`.
5. Returns `{"success": true, "message": "OK"}`.

> **Known issue:** The heartbeat endpoint is declared `allow_guest=True` (no login cookie required from the network), but includes `frappe.has_permission("IoT Device", "write", throw=True)` before writing. When the calling device is unauthenticated (Guest user), this permission check throws and the heartbeat is rejected. Devices must authenticate with a Frappe API token pair or the `allow_guest` gate must be revised. This is a known limitation of the current implementation.

## Listing devices

`get_devices(warehouse, device_type, status)` returns filtered device records. Requires **read** permission on IoT Device (POS Manager and System Manager have it; POS Cashiers do not).

## Device permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | ✓ | — |

## POS-side connectivity health check

The `heartbeat.py` module provides a separate, lightweight endpoint:

```python
@frappe.whitelist(allow_guest=False)
def ping():
    return {"success": True, "server_time": now_datetime().isoformat()}
```

This is called by the POS frontend's connectivity detection. It requires a valid session (not `allow_guest`) and returns immediately with no database access.

## Reference

- [IoT Device DocType reference](../reference/iot-device.md)
- [Stock Alerts](./stock-alerts.md)
- [Coale POS Settings — General Settings section](../reference/coale-pos-settings.md)
