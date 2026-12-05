---
title: Chef Settings
order: 30
---

Chef Settings is a single record that tells the chef dashboard which warehouse holds kitchen stock, which warehouse supplies it, which department's staff appear on the kitchen duty roster, and when an item counts as low stock. Kitchen stock issues, material requests, stock balances and the low-stock figures on the dashboard all read it. The same values can be edited from the **Settings** tab of the chef dashboard at `/Hotel/chef`. See [Chef dashboard and production](../workflows/chef-dashboard-and-production.md) for how the dashboard uses them.

![Chef Settings form in Desk with kitchen and main store warehouses, batch size 50 and low stock threshold 10](../images/chef-settings-01-form.png)

The record is created automatically the first time a chef, cook or inventory user opens the chef dashboard: both warehouses are set to the company default warehouse, the batch size is 50, the low stock threshold is 10 and alerts are on. Change the warehouses before the first stock issue.

![Settings tab of the chef dashboard showing warehouse, department, batch size and low stock threshold fields](../images/chef-dashboard-and-production-05-settings.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Warehouse Configuration** *(section break)* | | | | |
| Kitchen Warehouse | `kitchen_warehouse` | Link | Yes | Primary warehouse for kitchen stock and production. Stock issues, low-stock counts and stock balances read this warehouse. Link to **Warehouse**. |
| Main Store Warehouse | `main_store_warehouse` | Link | No | Main store warehouse for restocking requests. Chef material requests transfer stock from this warehouse to the kitchen warehouse. Link to **Warehouse**. |
| Kitchen Department | `kitchen_department` | Link | No | Department for filtering kitchen staff shifts. When set, the **Staff Duty** tab lists only employees of this department. Link to **Department**. |
| Default Batch Size | `default_batch_size` | Int | Yes | Default batch size for Work Orders (for example 50 meals per batch). Default `50`. Shown on the **Settings** tab (1 to 1000). |
| **Low Stock Alerts** *(section break)* | | | | |
| Low Stock Threshold | `low_stock_threshold` | Int | No | Threshold quantity below which items are flagged as low stock. Default `10`. The **Settings** tab accepts 1 to 100. |
| Enable Low Stock Alerts | `enable_low_stock_alerts` | Check | No | Default `1`. Stored with the settings. The dashboard flags low stock from the threshold whether or not this box is ticked. |
| Alert Email Recipients | `alert_email_recipients` | Small Text | No | Comma-separated email addresses for low stock notifications. |

## Naming, structure and links

Module `hoteli`. Single DocType (one record, no list). Track changes is on (version history). Default sort `modified` DESC. Links to: **Department**, **Warehouse**.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Stock Manager | Yes | Yes | Yes |  | Yes | Yes | Yes |
| Stock User | Yes | Yes |  |  |  |  |  |

The dashboard's **Settings** tab calls the same record through the chef API. Reading it needs a kitchen role (Chef or Cook as set in [Restaurant Settings](restaurant-settings.md)) or an inventory or restaurant management role.

## Controller behaviour

`chef_settings.py` checks the record on save (`validate`):

- `Default Batch Size must be at least 1` when the batch size is below 1.
- `Low Stock Threshold cannot be negative` when the threshold is below 0.
- `Kitchen Warehouse and Main Store Warehouse should be different` when both are set and are the same warehouse.

The dashboard counts a stock item as low when its quantity in the kitchen warehouse is above 0 and below the threshold. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Chef dashboard and production](../workflows/chef-dashboard-and-production.md), [Production Log](production-log.md), [User Warehouse Assignment](user-warehouse-assignment.md).
- [Restaurant Settings](restaurant-settings.md), [Hotel Settings](hotel-settings.md).
