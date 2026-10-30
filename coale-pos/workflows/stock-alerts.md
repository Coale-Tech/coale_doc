---
title: Stock Alerts
order: 250
---

Stock alerts are notifications created when an IoT device (RFID reader, shelf sensor, weight sensor) detects a quantity discrepancy, or when stock falls below a threshold. Each alert is stored in the [Stock Alert](../reference/stock-alert.md) DocType and surfaces in the ERPNext Desk for manager review.

## How alerts are created

### Path 1 — IoT device stock update

An IoT device sends a heartbeat payload to `coale_pos.api.iot_devices.heartbeat`. The heartbeat endpoint currently updates `last_seen` on the `IoT Device` record only; it does not create a `Stock Alert`. IoT-sourced stock variance alerts (`IoT Stock Update`, `Stock Variance` types) are reserved for a future integration that compares the device's reported quantity against the ERPNext bin quantity and calls the same creation logic below.

### Path 2 — Low-stock threshold (scheduled job)

`coale_pos.tasks.check_low_stock_alerts` runs every hour (registered in `hooks.py` under `scheduler_events.hourly`). It queries `tabItem INNER JOIN tabBin` for items whose `actual_qty ≤ safety_stock` and `safety_stock > 0`, then for each item/warehouse pair:

1. Skips the pair if a `Stock Alert` with status **New**, **Needs Review**, or **Acknowledged** already exists (no duplicate).
2. Creates a new `Stock Alert` record with:
   - `alert_type`: `"Out of Stock"` when `actual_qty ≤ 0`, otherwise `"Low Stock"`.
   - `item_code`, `warehouse`, `system_qty` (actual), `reported_qty` (safety stock), `variance` (actual − safety), `timestamp`.
3. Also creates a `Notification Log` (Desk bell) for every user who has a `User Permission` for the warehouse.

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
