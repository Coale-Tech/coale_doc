---
title: Dairy Settings
order: 10
---

The single settings record for the Dairy Management app: the default raw milk item and unit, whether collections post stock, the withholding tax rate used by settlements, and the temperature alert threshold. See [Dairy Settings](../getting-started/system-settings.md) for how to fill it in.

**Module:** Dairy Operations. **Kind:** single.

![Dairy Settings form](../images/system-settings-01-form.png)

## Naming

Single DocType: one record per site, no naming.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Company** | `company` | Link | v |  | -> Company |  |
| **Default Raw Milk Item** | `default_raw_milk_item` | Link | v |  | -> Item |  |
| **Default UOM** | `default_uom` | Link |  | Litre | -> UOM |  |
| **Auto Create Stock Entry on Collection Submit** | `auto_create_stock_entry` | Check |  | 1 |  |  |
| **KDB Registration No** | `kdb_registration_no` | Data |  |  |  |  |
| **KDB Licence Expiry** | `kdb_licence_expiry` | Date |  |  |  |  |

### Withholding Tax

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Withholding Tax Rate (%)** | `withholding_tax_rate` | Percent |  | 2 |  |  |
| **Withholding Tax Account** | `withholding_tax_account` | Link |  |  | -> Account |  |
| **Tax Withholding Category** | `withholding_tax_category` | Link |  |  | -> Tax Withholding Category |  |

### Mobile Money & Payments

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Mobile Money Provider** | `mobile_money_provider` | Select |  |  | M-Pesa, Airtel Money, T-Kash |  |
| **Mobile Money Payment Account** | `mobile_money_payment_account` | Link |  |  | -> Account |  |
| **Default Supplier Payment Account** | `default_supplier_payment_account` | Link |  |  | -> Account |  |

### Notifications

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable SMS Notifications** | `sms_notification_enabled` | Check |  | 0 |  |  |
| **Collection SMS Template** | `collection_sms_template` | Small Text |  | Dear {supplier_name}, {qty}L collected on {date} ({shift}). Grade: {grade}. Rate: KES {rate}/L. Amount: KES {amount} |  |  |
| **Settlement SMS Template** | `settlement_sms_template` | Small Text |  |  |  |  |
| **Payment SMS Template** | `payment_sms_template` | Small Text |  |  |  |  |

### eTIMS / KRA

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable eTIMS Integration** | `etims_enabled` | Check |  | 0 |  |  |
| **eTIMS Branch ID** | `etims_branch_id` | Data |  |  |  | Shown when `doc.etims_enabled`. |
| **eTIMS API URL** | `etims_api_url` | Data |  |  |  | Shown when `doc.etims_enabled`. |
| **eTIMS API Key** | `etims_api_key` | Password |  |  |  | Shown when `doc.etims_enabled`. |
| **eTIMS Device Serial** | `etims_device_serial` | Data |  |  |  | Shown when `doc.etims_enabled`. |

### Temperature Alerts

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Temperature Alert Threshold (°C)** | `temperature_alert_threshold` | Float |  | 8 |  |  |
| **Alert After Minutes Above Threshold** | `temperature_alert_minutes` | Int |  | 30 |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  |  |  | v |
| Dairy System Manager | v | v | v | v |  |  |  |  |  | v |
| Dairy Operations Manager | v | v |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  |  |  |  |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- `Item` (stock Frappe/ERPNext DocType): via `default_raw_milk_item`
- `UOM` (stock Frappe/ERPNext DocType): via `default_uom`
- `Account` (stock Frappe/ERPNext DocType): via `withholding_tax_account`
- `Tax Withholding Category` (stock Frappe/ERPNext DocType): via `withholding_tax_category`
- `Account` (stock Frappe/ERPNext DocType): via `mobile_money_payment_account`
- `Account` (stock Frappe/ERPNext DocType): via `default_supplier_payment_account`

## Behaviour

- `Default Raw Milk Item`, `Default UOM` and `Auto Create Stock Entry on Collection Submit` are read when a [Milk Collection](milk-collection.md) is submitted. With the checkbox on and a positive accepted quantity, a Material Receipt Stock Entry is created.
- `Withholding Tax Rate (%)` is read by every [Milk Settlement](milk-settlement.md) and applied to each supplier line, except lines for suppliers marked Withholding Tax Exempt on the [Milk Supplier Profile](milk-supplier-profile.md). A rate of 0 applies no tax.
- `Default Raw Milk Item` is also the item on the buyer-initiated Purchase Invoice created when a settlement is submitted for a supplier that requires one.
- `Temperature Alert Threshold (C)` (default 8) and `Alert After Minutes Above Threshold` (default 30) are read by the hourly cooling check described in [Scheduled jobs](../administration/scheduled-jobs.md).
- The Tax Withholding Category, Withholding Tax Account, Mobile Money Provider, Mobile Money Payment Account, Default Supplier Payment Account, KDB registration and licence fields, the three SMS template fields, Enable SMS Notifications and the eTIMS fields are stored with the settings for reference and for your own print formats and scripts. No built-in process reads them.

## Related pages

- [Dairy Settings](../getting-started/system-settings.md)
- [Settlement engine](../workflows/settlement-engine.md)
