---
title: Stock Entry custom fields
order: 420
---

# Stock Entry custom fields

The app adds eTIMS flags, branch fields and tax totals to **Stock Entry** and **Stock Entry Detail**, and the **Tax Branch Office** link to **Warehouse** that the branch fields fetch from. These fields are not fixtures. They ship as `custom/*.json` files (`sync_on_migrate: 1`), so `bench migrate` creates or updates them. The tables below are generated from those files, in `idx` order.

![Submitted Stock Entry showing Is Import Stock, Update Both Branches, Is Return, Send Stock Info to eTIMS, Updated in eTIMS and the eTIMS totals](../images/stock-movements-02-stock-entry-form.png)

![Default Warehouse section with Source and Target Tax Branch Office](../images/stock-movements-03b-target-branch.png)

## How the fields are used

- **Send Stock Info to eTIMS** (`custom_send_stock_info_to_etims`) gates all KRA calls on submit (`stock.update_stock_to_etims` and `bin_stock_entry.on_submit`).
- **Source/Target Tax Branch Office** fetch `custom_tax_branch_office` from **Default Source/Target Warehouse**. They choose the branch whose SAR sequence and stock master are updated.
- **Is Import Stock** selects SAR type `01` instead of `06` for a Material Receipt. **Update Both Branches** must be ticked for an inter-branch Material Transfer to be reported at all.
- **Is Return** is not read by any stock code `[INFERENCE: not referenced in stock.py or bin_stock_entry.py]`.
- `custom_tax_code` on each row fetches the item's `custom_taxation_type_code`. `insert_tax_rate_and_amount` looks up the **Account** with `account_type = Tax` and the same `custom_tax_code`, and fills `custom_rate`, `custom_tax_amount` and the header totals.
- Queue status fields (`custom_etims_queue_status` and so on) are added at install by `install_queue_fields.py`, not by these JSON files. See [Invoice Queue and Retry](../workflows/invoice-queue-and-retry.md).

## Stock Entry

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/stock_entry.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Is Import Stock | `custom_is_import_stock` | Check | No | Placed after `purpose` |
| Task Code | `custom_task_code` | Data | No | Placed after `custom_is_import_stock` |
| Update Both Branches | `custom_update_both_branches` | Check | No | Placed after `posting_time` |
| Is Return | `custom_is_return` | Check | No | Placed after `custom_update_both_branches` |
| Send Stock Info to eTIMS | `custom_send_stock_info_to_etims` | Check | No | Placed after `apply_putaway_rule` |
| Updated in eTIMS | `custom_updated_in_etims` | Check | No | Placed after `custom_send_stock_info_to_etims` |
| Source Tax Branch Office | `custom_source_tax_branch_office` | Link | No | → Tax Branch Office; Fetched from `from_warehouse.custom_tax_branch_office` if empty; Placed after `from_warehouse` |
| Target Tax Branch Office | `custom_target_tax_branch_office` | Link | No | → Tax Branch Office; Fetched from `to_warehouse.custom_tax_branch_office` if empty; Placed after `to_warehouse` |
| Total Taxable Amount | `custom_total_taxable_amount` | Float | No | Placed after `total_outgoing_value` |
| Total Tax Amount | `custom_total_tax_amount` | Float | No | Placed after `custom_total_taxable_amount` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |
| `scan_barcode` | `hidden` | `0` |

## Stock Entry Detail

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/stock_entry_detail.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Tax Code | `custom_tax_code` | Data | No | Fetched from `item_code.custom_taxation_type_code` if empty; Placed after `item_name` |
| Rate | `custom_rate` | Percent | No | Placed after `custom_tax_code` |
| Stock Master Updated | `custom_stock_master_updated` | Check | No | Placed after `custom_rate` |
| Tax Amount | `custom_tax_amount` | Float | No | Placed after `amount` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |
| `barcode` | `hidden` | `0` |

## Warehouse

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/warehouse.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Tax Branch Office | `custom_tax_branch_office` | Link | No | → Tax Branch Office; Placed after `parent_warehouse` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |

## Related pages

- [Stock Movements](../workflows/stock-movements.md)
- [Stock Release Numbers](../workflows/stock-release-numbers.md)
- [Import Items](../workflows/import-items.md)
