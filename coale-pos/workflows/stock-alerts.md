---
title: Stock Alerts
order: 250
---

Stock alerts are notifications created when an IoT device (RFID reader, shelf sensor, weight sensor) detects a quantity discrepancy, or when stock falls below a threshold. Each alert is stored in the [Stock Alert](../reference/stock-alert.md) DocType and surfaces in the ERPNext Desk for manager review.

## How alerts are created

Alerts originate from two paths:

### Path 1 — IoT device stock update

An IoT device sends a heartbeat or stock-update payload to `coale_pos.api.iot_devices.heartbeat`. When the reported quantity differs from the bin quantity in ERPNext, the API creates a **Stock Variance** or **IoT Stock Update** alert.

> **Unverified:** The exact trigger that creates a `Stock Alert` from a device heartbeat is not implemented in `iot_devices.py` or `heartbeat.py` as of the current codebase. `heartbeat.py` only updates `last_seen` on the `IoT Device` record. Alert creation from IoT devices is documented in the DocType JSON but the triggering code was not found in the source.

### Path 2 — Low-stock threshold (scheduled job)

`tasks.py` runs scheduled jobs including a stock-check task that queries items whose warehouse stock falls below a configured threshold and creates **Low Stock** or **Out of Stock** alerts.

> **Unverified:** The specific task name and schedule for this check were not found in `tasks.py` in the current codebase. See [Scheduled Jobs](../administration/scheduled-jobs.md) for the confirmed task list.

## Alert types

The `alert_type` field on [Stock Alert](../reference/stock-alert.md) has four options:

| Alert Type | When it is raised |
|---|---|
| **IoT Stock Update** | An IoT device reported a stock count for an item. |
| **Stock Variance** | The IoT-reported count differs from the ERPNext bin quantity. |
| **Low Stock** | On-hand quantity fell below the configured minimum. |
| **Out of Stock** | On-hand quantity reached zero. |

## Alert lifecycle

### 1. Alert is created (Status: New)

A new alert appears in **Desk → Stock Alert** with status **New** for the item and warehouse involved. The `variance` field shows the difference between the device's reported quantity and the ERPNext system quantity.

![Stock Alert list](../images/stock-alerts-01-list.png)

### 2. Manager reviews (Status: Needs Review or Acknowledged)

A **POS Manager** or **System Manager** opens the alert and updates the status:

- **Needs Review** — flag for further investigation.
- **Acknowledged** — the discrepancy is noted; no stock adjustment needed.
- **Resolved** — a Stock Entry was made to correct the quantity; close the alert.

### 3. Create a corrective Stock Entry

If a physical count confirms the discrepancy, navigate to `/coale-pos/pos/stock` and create a Material Receipt or Material Transfer to correct the quantity (see [Stock Adjustments from the POS](./stock-from-the-pos.md)).

## Viewing alerts in the Desk

Navigate to **Desk → Stock Alert**. Filter by:

- **Status** — New, Needs Review, Acknowledged, Resolved.
- **Alert Type** — IoT Stock Update, Stock Variance, Low Stock, Out of Stock.
- **Item Code** — specific item.
- **Warehouse** — specific warehouse.

The list view shows Alert Type, Status, Item Code, and the auto-name (`SA-.YYYY.-.#####`).

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | — | — |
| POS Cashier | ✓ | — | — | — |

Cashiers can see alerts but cannot change their status or delete them.

## Reference

See [Stock Alert DocType reference](../reference/stock-alert.md) for the full field table and naming rule.
