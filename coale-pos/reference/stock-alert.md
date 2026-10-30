---
title: Stock Alert
order: 110
---

The **Stock Alert** DocType records a notification that an item's stock quantity is out of expected range, as detected by an IoT device count, a scheduled check, or a manual raise. It is the audit trail for stock discrepancies at POS-connected warehouses.

See [Stock Alerts workflow](../workflows/stock-alerts.md) for the end-to-end process.

## Naming

Auto-named with the pattern `SA-.YYYY.-.#####` (e.g. `SA-2026-00001`). The naming rule is `Expression (old style)`.

## Fields

| Label | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Alert Type** | `alert_type` | Select | ✓ | — | One of: `IoT Stock Update`, `Stock Variance`, `Low Stock`, `Out of Stock`. Identifies what triggered the alert. |
| **Status** | `status` | Select | — | `New` | Workflow status: `New`, `Needs Review`, `Acknowledged`, `Resolved`. Set by the manager. |
| **Item Code** | `item_code` | Link → Item | ✓ | — | The item whose stock count triggered the alert. |
| **Warehouse** | `warehouse` | Link → Warehouse | — | — | The warehouse where the discrepancy was detected. |
| **Reported Quantity** | `reported_qty` | Float | — | — | Quantity reported by the IoT device or the count that triggered the alert. |
| **System Quantity** | `system_qty` | Float | — | — | ERPNext's `actual_qty` in the bin at the time the alert was created. |
| **Variance** | `variance` | Float | — | — | `reported_qty − system_qty`. Positive means the device reported more than ERPNext knows about; negative means a shortage. |
| **Device ID** | `device_id` | Data | — | — | Identifier of the IoT device that reported the count (matches the `device_id` field on [IoT Device](./iot-device.md)). |
| **Location** | `location` | Data | — | — | Free-text location description (e.g. "Aisle 3, Shelf B"). |
| **Timestamp** | `timestamp` | Datetime | — | — | When the IoT device made the observation, as reported by the device. Not necessarily the same as the Frappe document creation time. |

## Linked DocTypes

- **Item** via `item_code`.
- **Warehouse** via `warehouse`.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | — | — |
| POS Cashier | ✓ | — | — | — |

POS Managers can acknowledge and resolve alerts; only System Managers can create or delete them via the Desk. Alert creation in normal operation is programmatic (from the IoT device integration or scheduled job).

## Controller behaviour

No custom Python controller is present in the current codebase — the DocType relies on Frappe's default behaviour. `track_changes = 1` ensures every status change is recorded in the document's Version history.

## Status lifecycle

```
New → Needs Review → Acknowledged → Resolved
          ↑                            ↓
      (reopen)                 (create Stock Entry)
```

A manager moves the status forward by editing and saving the record. The `Resolved` state conventionally indicates that a corrective [Stock Entry](../workflows/stock-from-the-pos.md) was made (or the discrepancy was accepted).

## Related pages

- [Stock Alerts workflow](../workflows/stock-alerts.md)
- [IoT Device](./iot-device.md)
- [Stock Adjustments from the POS](../workflows/stock-from-the-pos.md)
