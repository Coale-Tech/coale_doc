---
title: Custom fields
order: 40
---

# Custom fields

The app adds fields to standard ERPNext DocTypes from three sources. This page lists every field. When a field you need is missing on a site, use it to work out which source should have created it.

| Source | Location | When it is applied | Fields |
|---|---|---|---|
| Module customizations | `kenya_etims_compliance/kenya_etims_compliance/custom/*.json` (one file per DocType, key `custom_fields`) | On `bench migrate`, by Frappe's standard sync of `<module>/custom/` folders | 156 |
| Fixtures | `kenya_etims_compliance/fixtures/custom_field.json` (hook `fixtures`: Custom Field where `module = Kenya Etims Compliance`) | On `bench migrate` (fixture sync) | 19 |
| Code | `custom_methods/install_queue_fields.py`, function `install_queue_fields()` | `after_migrate` hook, via `create_custom_fields(..., update=True)` | 15 |

> **Note:** the package also has a `custom_fields/` folder (`purchase_invoice_etims_fields.json`, `supplier_etims_fields.json`). No hook or code loads it, so those files have no effect.

> **Known issue:** the fixture filter exports every Custom Field whose module is set to Kenya Etims Compliance, including fields that do not belong to eTIMS (for example Sales Invoice `workflow_state` and Item `reading_required`). Running `bench export-fixtures` on a site where other customizations carry this module puts them into the app.

## Module customizations by DocType

Columns: fieldname, label, type, options, the field it is inserted after, and whether it is read only. Long options are shortened.

### Account

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tax_code` | Tax Code | Data |  | `account_currency` | No |

### BOM

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_etims_item_code` | eTIMS Item Code | Data |  | `item` | No |
| `custom_updated_to_etims` | Updated to eTIMS | Check |  | `set_rate_of_sub_assembly_item_based_on_bom` | No |
| `custom_save_item_composistion_heading` | Save Item Composition | Heading |  | `project` | No |
| `custom_save_item_composition` | Save Item Composition | Button |  | `custom_save_item_composistion_heading` | No |

### BOM Item

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_etims_item_code` | eTIMS Item Code | Data |  | `item_code` | No |
| `custom_updated_in_etims` | Updated in eTIMS | Check |  | `custom_etims_item_code` | No |

### Customer

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_etims_customer_information` | eTIMS Customer Information | Tab Break |  | `customer_details` | No |
| `custom_customer_number` | Customer Number | Data |  | `tax_id` | No |
| `custom_customer_name` | Customer Name | Data |  | `custom_customer_number` | No |
| `custom_address` | Address | Data |  | `custom_customer_name` | No |
| `custom_contact` | Contact | Data |  | `custom_address` | No |
| `custom_email` | Email | Data |  | `custom_contact` | No |
| `custom_fax_number` | Fax Number | Data |  | `custom_email` | No |
| `custom_used_yn` | Used (Y/N) | Data |  | `custom_fax_number` | No |
| `custom_remark` | Remark | Small Text |  | `custom_column_break_ki6ps` | No |
| `custom_registration_name` | Registration Name | Data |  | `custom_registration_id` | No |
| `custom_modifier_name` | Modifier Name | Data |  | `custom_modifier_id` | No |
| `custom_column_break_ki6ps` |  | Column Break |  | `custom_used_yn` | No |
| `custom_is_registered` | Is Registered | Check |  | `custom_modifier_name` | No |
| `custom_register_customer` | Register Customer | Button |  | `custom_is_registered` | No |
| `custom_registration_id` | Registration ID | Link | User | `custom_remark` | No |
| `custom_modifier_id` | Modifier ID | Link | User | `custom_registration_name` | No |
| `custom_column_break_jshxe` |  | Column Break |  | `taxation_section` | No |

### Item

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_item_code` | Item Code | Data |  | `custom_etims_information` | No |
| `custom_item_type_code` | Item Type Code | Data |  | `custom_item_classification_name` | No |
| `custom_item_name` | Item Name | Data |  | `custom_item_type_code` | No |
| `custom_item_standard_name` | Item Standard Name | Data |  | `custom_item_name` | No |
| `custom_origin_place_code_nation` | Origin Place Code (Nation) | Data |  | `custom_column_break_fblk2` | No |
| `custom_packaging_unit_code` | Packaging Unit Code | Data |  | `custom_origin_place_code_nation` | No |
| `custom_quantity_unit_code` | Quantity Unit Code | Data |  | `custom_packaging_unit_code` | No |
| `custom_taxation_type_code` | Taxation Type Code | Data |  | `custom_quantity_unit_code` | No |
| `custom_batch_number` | Batch Number | Data |  | `custom_taxation_type_code` | No |
| `custom_barcode` | Barcode | Data |  | `custom_batch_number` | No |
| `custom_default_unit_price` | Default Unit Price | Data |  | `custom_barcode` | No |
| `custom_group1_unit_price` | Group1 Unit Price | Data |  | `custom_default_unit_price` | No |
| `custom_column_break_yboga` |  | Column Break |  | `custom_group1_unit_price` | No |
| `custom_group2_unit_price` | Group2 Unit Price | Data |  | `custom_column_break_yboga` | No |
| `custom_group3_unit_price` | Group3 Unit Price | Data |  | `custom_group2_unit_price` | No |
| `custom_group4_unit_price` | Group4 Unit Price | Data |  | `custom_group3_unit_price` | No |
| `custom_group5_unit_price` | Group5 Unit Price | Data |  | `custom_group4_unit_price` | No |
| `custom_additional_information` | Additional Information | Data |  | `custom_group5_unit_price` | No |
| `custom_safety_quantity` | Safety Quantity | Data |  | `custom_additional_information` | No |
| `custom_insurance_appicableyn` | Insurance Appicable(Y/N) | Data |  | `custom_safety_quantity` | No |
| `custom_used__unused` | Used / UnUsed | Data |  | `custom_column_break_8ehuj` | No |
| `custom_registration_name` | Registration Name | Data |  | `custom_registration_id` | No |
| `custom_modifier_name` | Modifier Name | Data |  | `custom_modifier_id` | No |
| `custom_registered_in_tims` | Registered In eTIMS | Check |  | `custom_modifier_name` | No |
| `custom_update_item_to_tims` | Update Item To TIMS | Check |  | `custom_country_of_origin` | No |
| `custom_default_packing_unit` | Default Packing Unit | Link | eTIMS Packing Unit | `custom_default_quantity_unit` | No |
| `custom_country_of_origin` | Country Of Origin | Link | eTIMS Country | `custom_default_packing_unit` | No |
| `custom_column_break_fblk2` |  | Column Break |  | `custom_item_standard_name` | No |
| `custom_column_break_8ehuj` |  | Column Break |  | `custom_insurance_appicableyn` | No |
| `custom_register_item` | Register Item | Button |  | `custom_registered_in_tims` | No |
| `custom_is_import_item` | Is Import Item | Check |  | `stock_uom` | No |
| `custom_update_item` | Update Item | Button |  | `custom_remark` | No |
| `custom_task_code` | Task Code | Data |  | `custom_update_import_item` | No |
| `custom_hs_code` | HS Code | Data |  | `custom_declaration_date` | No |
| `custom_import_item_status_code` | Import Item Status Code | Select | Unsent / Waiting / Approved / Cancelled | `custom_hs_code` | No |
| `custom_remark` | Remark | Small Text |  | `custom_column_break_gxzlb` | No |
| `custom_update_import_item` | Import Item Information | Tab Break |  | `custom_register_item` | No |
| `custom_declaration_date` | Declaration Date | Date |  | `custom_task_code` | No |
| `custom_column_break_gxzlb` |  | Column Break |  | `custom_import_item_status_code` | No |
| `custom_etims_information` | eTIMS Information | Tab Break |  | `brand` | No |
| `custom_default_quantity_unit` | Default Quantity Unit | Link | eTIMS Quantity Unit | `custom_is_import_item` | No |
| `custom_registration_id` | Registration ID | Link | User | `custom_used__unused` | No |
| `custom_modifier_id` | Modifier ID | Link | User | `custom_registration_name` | No |
| `custom_item_classification_name` | Item Classification Name | Small Text |  | `custom_item_classification_code` | No |
| `custom_item_classification_code` | Item Classification Code | Link | eTIMS Item Classification | `custom_item_code` | No |

### Item Group

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_etims_item_type_code` | eTIMS Item Type Code | Int |  | `item_group_name` | No |

### Item Tax Template

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_code` | Code | Data |  | `column_break_3` | No |
| `custom_code_name` | Code Name | Data |  | `custom_code` | No |

### Purchase Invoice

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tims` | eTIMS Information | Section Break |  | `amended_from` | No |
| `custom_invoice_number` | Invoice Number | Int |  | `custom_tims` | No |
| `custom_original_invoice_number` | Original Invoice Number | Int |  | `custom_invoice_number` | No |
| `custom_column_break_pph4s` |  | Column Break |  | `custom_purchase_type_code` | No |
| `custom_update_purchase_in_tims` | Update Purchase In eTIMS | Check |  | `company` | No |
| `custom_item_updated_in_tims` | Purchase Updated In eTIMS | Check |  | `custom_update_purchase_in_tims` | No |
| `custom_receipt_type_code` | Receipt Type Code | Select | P / R | `custom_column_break_pph4s` | No |
| `custom_payment_type_code` | Payment Type Code | Select | 01 / 02 / 03 / 04 / 05 / 06 / 07 | `custom_receipt_type_code` | No |
| `custom_purchase_status_code` | Purchase Status Code | Select | 01 / 02 / 03 / 04 / 05 / 06 | `custom_payment_type_code` | No |
| `custom_registration_type_code` | Registration Type Code | Select | A / M | `custom_original_invoice_number` | No |
| `custom_purchase_type_code` | Purchase Type Code | Select | C / N / P / T | `custom_registration_type_code` | No |
| `custom_branch_id` | Branch ID | Link | Tax Branch Office | `supplier_name` | No |
| `custom_purchase_is_from_etims` | Purchase Is From eTIMS | Check |  | `custom_tax_branch_office` | No |
| `custom_etims_purchase_invoice` | eTIMS Purchase Invoice | Link | eTIMS Purchase Invoice | `custom_purchase_is_from_etims` | No |
| `custom_total_taxable_amount` | Total Taxable Amount | Currency |  | `section_break_49` | No |
| `custom_total_nontaxable_amount` | Total Non-Taxable Amount | Currency |  | `custom_total_taxable_amount` | No |
| `custom_tax_branch_office` | Tax Branch Office | Link | Tax Branch Office | `due_date` | No |

### Purchase Invoice Item

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tax_code` | Tax Code | Data |  | `item_tax_template` | No |
| `custom_stock_master_updated` | Stock Master Updated | Check |  | `custom_maintain_stock` | No |
| `custom_maintain_stock` | Maintain Stock | Check |  | `custom_tax_code` | No |

### Purchase Taxes and Charges

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_code` | Code | Data |  | `col_break1` | No |
| `custom_total_taxable_amount` | Total Taxable Amount | Currency |  | `item_wise_tax_detail` | No |

### Purchase Taxes and Charges Template

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_code` | Code | Data |  | `title` | No |
| `custom_code_name` | Code Name | Data |  | `custom_code` | No |

### Sales Invoice

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `shopify_order_id` | Shopify Order Id | Data |  | `title` | Yes |
| `shopify_order_number` | Shopify Order Number | Data |  | `shopify_order_id` | Yes |
| `custom_update_sales_to_etims` | Registered In TIMs | Check |  | `custom_update_invoice_in_tims` | No |
| `custom_invoice_number` | Invoice Number | Int |  | `company_tax_id` | No |
| `custom_original_invoice_number` | Original Invoice Number | Int |  | `custom_invoice_number` | No |
| `custom_update_invoice_in_tims` | Update Invoice In TIMS | Check |  | `custom_original_invoice_number` | No |
| `custom_current_receipt_number` | Current Receipt Number | Data |  | `custom_etims_receipt_details` | Yes |
| `custom_total_receipt_number` | Total Receipt Number | Data |  | `custom_current_receipt_number` | Yes |
| `custom_internal_data` | Internal Data | Data |  | `custom_total_receipt_number` | Yes |
| `custom_receipt_signature` | Receipt Signature | Data |  | `custom_internal_data` | Yes |
| `custom_etims_receipt_info` | eTIMS Information | Section Break |  | `amended_from` | No |
| `custom_column_break_fwkca` |  | Column Break |  | `custom_receipt_signature` | No |
| `custom_control_unit_date_time` | Control Unit Date Time | Datetime |  | `custom_column_break_fwkca` | Yes |
| `custom_receipt_type_code` | Receipt Type Code | Select | S / R | `custom_sales_type_code` | No |
| `custom_payment_type_code` | Payment Type Code | Select | 01 / 02 / 03 / 04 / 05 / 06 / 07 | `custom_column_break_zeuod` | No |
| `custom_invoice_status_code` | Invoice Status Code | Select | 01 / 02 / 03 / 04 / 05 / 06 | `custom_payment_type_code` | No |
| `custom_sales_type_code` | Sales Type Code | Select | C / N / P / T | `custom_etims_receipt_info` | No |
| `custom_credit_note_reason_code` | Credit Note Reason Code | Select | 01 / 02 / 03 / 04 / 04 / 06 | `custom_invoice_status_code` | No |
| `custom_control_unit_date` | Control Unit Date | Date |  | `custom_control_unit_date_time` | Yes |
| `custom_control_unit_time` | Control Unit Time | Time |  | `custom_control_unit_date` | Yes |
| `custom_sales_control_unit` | Sales Control Unit | Data |  | `custom_tax_branch_office` | No |
| `custom_receipt_qr_code` | Receipt QR Code | Data |  | `custom_control_unit_time` | Yes |
| `custom_receipt_qr_url` | Receipt QR URL | Small Text |  | `custom_receipt_qr_code` | Yes |
| `custom_item_count` | Item Count | Int |  | `total_qty` | No |
| `custom_total_discount_amount` | Total Discount Amount | Currency |  | `custom_total_before_discount` | No |
| `custom_total_before_discount` | Total Before Discount | Currency |  | `base_net_total` | No |
| `custom_total_taxable_amount` | Total Taxable Amount | Currency |  | `base_grand_total` | No |
| `custom_total_nontaxable_amount` | Total Non-Taxable Amount | Currency |  | `custom_total_taxable_amount` | No |
| `custom_tax_branch_office` | Tax Branch Office | Link | Tax Branch Office | `due_date` | No |
| `custom_sr_number` | SR Number | Int |  | `custom_sales_control_unit` | No |
| `custom_column_break_zeuod` |  | Column Break |  | `custom_receipt_type_code` | No |
| `custom_etims_receipt_details` | eTIMS Receipt Details | Section Break |  | `custom_credit_note_reason_code` | No |

### Sales Invoice Item

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tax_code` | Tax Code | Data |  | `item_tax_template` | No |
| `custom_tax_code_name` | Tax Code Name | Data |  | `custom_tax_code` | No |
| `custom_discount_name` | Discount Name | Data |  | `discount_amount` | No |
| `custom_stock_master_updated` | Stock Master Updated | Check |  | `custom_maintain_stock` | No |
| `custom_maintain_stock` | Maintain Stock | Check |  | `custom_tax_code_name` | No |
| `custom_discount_amount_kes` | Discount Amount KES | Currency | Company:company:default_currency | `custom_discount_name` | No |

### Sales Taxes and Charges

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_code` | Code | Data |  | `account_head` | No |
| `custom_total_taxable_amount` | Total Taxable Amount | Currency |  | `dont_recompute_tax` | No |
| `custom_code_name` | Code Name | Data |  | `custom_code` | No |

### Sales Taxes and Charges Template

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_code` | Code | Data |  | `title` | No |
| `custom_code_name` | Code Name | Data |  | `custom_code` | No |

### Stock Entry

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_total_tax_amount` | Total Tax Amount | Float |  | `custom_total_taxable_amount` | No |
| `custom_send_stock_info_to_etims` | Send Stock Info to eTIMS | Check |  | `apply_putaway_rule` | No |
| `custom_updated_in_etims` | Updated in eTIMS | Check |  | `custom_send_stock_info_to_etims` | No |
| `custom_total_taxable_amount` | Total Taxable Amount | Float |  | `total_outgoing_value` | No |
| `custom_update_both_branches` | Update Both Branches | Check |  | `posting_time` | No |
| `custom_task_code` | Task Code | Data |  | `custom_is_import_stock` | No |
| `custom_is_import_stock` | Is Import Stock | Check |  | `purpose` | No |
| `custom_source_tax_branch_office` | Source Tax Branch Office | Link | Tax Branch Office | `from_warehouse` | No |
| `custom_target_tax_branch_office` | Target Tax Branch Office | Link | Tax Branch Office | `to_warehouse` | No |
| `custom_is_return` | Is Return | Check |  | `custom_update_both_branches` | No |

### Stock Entry Detail

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tax_amount` | Tax Amount | Float |  | `amount` | No |
| `custom_tax_code` | Tax Code | Data |  | `item_name` | No |
| `custom_rate` | Rate | Percent |  | `custom_tax_code` | No |
| `custom_stock_master_updated` | Stock Master Updated | Check |  | `custom_rate` | No |

### Supplier

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_supplier_pin` | Supplier Pin | Data |  | `supplier_name` | No |
| `custom_branch_id` | Branch ID | Data |  | `custom_supplier_pin` | No |

### Warehouse

| Fieldname | Label | Type | Options | Insert after | Read only |
|---|---|---|---|---|---|
| `custom_tax_branch_office` | Tax Branch Office | Link | Tax Branch Office | `parent_warehouse` | No |

## Fixture fields

| DocType | Fieldname | Label | Type | Options |
|---|---|---|---|---|
| Sales Invoice | `workflow_state` | Workflow State | Link | Workflow State |
| Supplier | `custom_etims_compliance_status` | eTIMS Compliance Status | Select | Unknown / Compliant / At Risk / Non-Compliant |
| POS Profile | `custom_enable_etims_signing` | Enable eTIMS Signing | Check |  |
| Supplier | `custom_kra_pin_verified` | KRA PIN Verified | Check |  |
| Supplier | `custom_kra_pin_verified_date` | PIN Verified Date | Datetime |  |
| Purchase Invoice | `custom_kra_match_status` | KRA Match Status | Select | Pending / Matched / Mismatched / Not in KRA |
| Purchase Invoice | `custom_etims_idempotency_key` | eTIMS Idempotency Key | Data |  |
| Purchase Invoice | `custom_kra_variance_amount` | KRA Variance Amount | Currency |  |
| Sales Invoice | `custom_etims_idempotency_key` | eTIMS Idempotency Key | Data |  |
| Sales Invoice | `custom_invoice_number_previous` | Invoice Number Previous | Data |  |
| Sales Invoice | `custom_old_system_invoice_number` | Old System Invoice Number | Data |  |
| Supplier | `custom_etims_transmission_rate` | Transmission Rate | Percent |  |
| Supplier | `custom_etims_compliance_score` | Compliance Score | Int |  |
| Sales Invoice | `custom_original_currency_amount` | Original Currency Amount | Currency |  |
| Sales Invoice | `custom_etims_exchange_rate` | eTIMS Exchange Rate | Float |  |
| Item | `reading_required` | Reading required | Check |  |
| Sales Invoice | `lease_information` | Lease Information | Section Break |  |
| Sales Invoice | `job_card` | Job Card | Link | Issue |
| Sales Invoice | `lease_item` | Lease Item | Read Only |  |

Several fixture fields (Supplier `custom_etims_compliance_score`, `custom_etims_compliance_status`, `custom_kra_pin_verified`, Purchase Invoice `custom_kra_match_status`, and others) are the ones the scoring, PIN verification and reconciliation code writes to.

## Fields created by `install_queue_fields()`

| Group | DocType | Fieldname | Label | Type | Options | Insert after | Flags |
|---|---|---|---|---|---|---|---|
| `QUEUE_STATUS_FIELDS` | Sales Invoice | `custom_etims_queue_status` | eTIMS Queue Status | Select | Queued / Processing / Sent / Failed | `custom_update_sales_to_etims` | read_only, no_copy, print_hide |
| `QUEUE_STATUS_FIELDS` | Sales Invoice | `custom_etims_retry_count` | eTIMS Retry Count | Int |  | `custom_etims_queue_status` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Sales Invoice | `custom_etims_last_error` | eTIMS Last Error | Small Text |  | `custom_etims_retry_count` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Sales Invoice | `custom_etims_queue_entry` | eTIMS Queue Entry | Link | eTIMS Invoice Queue | `custom_etims_last_error` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Purchase Invoice | `custom_etims_queue_status` | eTIMS Queue Status | Select | Queued / Processing / Sent / Failed | `custom_item_updated_in_tims` | read_only, no_copy, print_hide |
| `QUEUE_STATUS_FIELDS` | Purchase Invoice | `custom_etims_retry_count` | eTIMS Retry Count | Int |  | `custom_etims_queue_status` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Purchase Invoice | `custom_etims_last_error` | eTIMS Last Error | Small Text |  | `custom_etims_retry_count` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Purchase Invoice | `custom_etims_queue_entry` | eTIMS Queue Entry | Link | eTIMS Invoice Queue | `custom_etims_last_error` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Stock Entry | `custom_etims_queue_status` | eTIMS Queue Status | Select | Queued / Processing / Sent / Failed | `custom_updated_in_etims` | read_only, no_copy, print_hide |
| `QUEUE_STATUS_FIELDS` | Stock Entry | `custom_etims_retry_count` | eTIMS Retry Count | Int |  | `custom_etims_queue_status` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Stock Entry | `custom_etims_last_error` | eTIMS Last Error | Small Text |  | `custom_etims_retry_count` | read_only, hidden, no_copy |
| `QUEUE_STATUS_FIELDS` | Stock Entry | `custom_etims_queue_entry` | eTIMS Queue Entry | Link | eTIMS Invoice Queue | `custom_etims_last_error` | read_only, hidden, no_copy |
| `TIS_DEVICE_FIELDS` | TIS Device Initialization | `custom_last_z_report_date` | Last Z Report Date | Date |  | `column_break_fwpl` | read_only |
| `RECEIPT_TYPE_FIELDS` | Sales Invoice | `custom_receipt_copy_count` | Receipt Copy Count | Int |  | `custom_etims_queue_entry` | read_only, no_copy |
| `RECEIPT_TYPE_FIELDS` | Sales Invoice | `custom_receipt_label` | Receipt Label | Data |  | `custom_receipt_copy_count` | read_only, no_copy |

Notes:

- The queue fields (`custom_etims_queue_status`, `custom_etims_retry_count`, `custom_etims_last_error`, `custom_etims_queue_entry`) are written by `custom_methods/queue_processor.py`. See [Invoice queue and retry](../workflows/invoice-queue-and-retry.md).
- `custom_receipt_label` is set from `receipt_labels.get_receipt_label` when the sales payload is built, and the X and Z reports read it.
- `custom_last_z_report_date` on TIS Device Initialization is read by the [X daily report](../reports/etims-x-daily-report.md) when a branch is selected. No code writes it, so it stays empty.

## Checking a field on a site

```bash
bench --site <site> execute frappe.db.has_column --args "['Sales Invoice', 'custom_etims_queue_status']"
```

This prints `True` when the column exists. If it does not, run `bench --site <site> migrate`, which applies all three sources.

## Related pages

- [Hooks](hooks.md)
- [Architecture](architecture.md)
- [Extending](extending.md)
