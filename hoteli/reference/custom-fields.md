---
title: Custom fields on standard DocTypes
order: 890
---

Hoteli extends ERPNext by adding custom fields, property setters and print formats to standard DocTypes. They are shipped as fixtures in `hoteli/fixtures/` (131 custom fields, 10 property setters, 3 print formats, 1 DocType and 1 Salary Component) and are loaded when the site is migrated; `bench export-fixtures` writes them back. Every custom field has the module `hoteli`. The fields starting with `custom_` below are written by Hoteli code (for example the restaurant order status on a Sales Invoice) and should not be removed or renamed.

Layout fields (Section Break, Column Break, Tab Break) are shown by their label. A field marked Hidden is used by the code and not shown on the form.

## Customer

13 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Restaurant Information** *(section break)* | `custom_restaurant_customer_section` | Section Break | After `customer_details`. |
| Preferred Table | `custom_restaurant_preferred_table` | Link | Link to **Restaurant Table**. After `custom_restaurant_customer_section`. |
| Dietary Preferences | `custom_restaurant_dietary_preferences` | Small Text | After `custom_restaurant_preferred_table`. |
| **Custom Restaurant Column Break 1** *(column break)* | `custom_restaurant_column_break_1` | Column Break | After `custom_restaurant_dietary_preferences`. |
| Total Visits | `custom_restaurant_total_visits` | Int | Default `0`. Read-only. After `custom_restaurant_column_break_1`. |
| Last Visit Date | `custom_restaurant_last_visit_date` | Date | Read-only. After `custom_restaurant_total_visits`. |
| Favorite Items | `custom_restaurant_favorite_items` | Text | After `custom_restaurant_last_visit_date`. |
| Loyalty Points | `custom_restaurant_loyalty_points` | Int | Default `0`. Read-only. After `custom_restaurant_favorite_items`. |
| Special Occasions | `custom_restaurant_special_occasions` | Text | After `custom_restaurant_loyalty_points`. |
| Customer Notes | `custom_restaurant_notes` | Text Editor | After `custom_restaurant_special_occasions`. |
| Guest Status | `custom_guest_status` | Data | After `custom_restaurant_customer_section`. |
| Room Number | `custom_room_number` | Data | After `custom_guest_status`. |
| Check-in Date | `custom_check_in_date` | Date | After `custom_room_number`. |

## Item

17 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Restaurant Item Details** *(section break)* | `custom_restaurant_item_section` | Section Break | After `description`. |
| Preparation Time (mins) | `custom_preparation_time` | Int | Shown when `eval:doc.custom_is_restaurant_item==1`. After `custom_kitchen_section`. |
| Is Beverage | `custom_is_beverage` | Check | Default `0`. Shown when `eval:doc.custom_is_restaurant_item==1`. After `custom_preparation_time`. |
| Spice Level | `custom_spice_level` | Select | Options: `Mild`, `Medium`, `Hot`, `Extra Hot`. Shown when `eval:doc.custom_is_restaurant_item==1`. After `custom_is_beverage`. |
| Allergens | `custom_allergens` | Small Text | Shown when `eval:doc.custom_is_restaurant_item==1`. After `custom_spice_level`. |
| Is Menu Item | `custom_restaurant_is_menu_item` | Check | Default `0`. After `custom_restaurant_item_section`. |
| Kitchen Category | `custom_restaurant_kitchen_category` | Select | Options: `Hot Kitchen`, `Cold Kitchen`, `Beverage`, `Dessert`, `Salad`, `Grill`. Shown when `eval:doc.custom_restaurant_is_menu_item==1`. After `custom_restaurant_is_menu_item`. |
| **Custom Restaurant Column Break 1** *(column break)* | `custom_restaurant_column_break_1` | Column Break | After `custom_restaurant_kitchen_category`. |
| Preparation Time (Minutes) | `custom_restaurant_preparation_time` | Int | Shown when `eval:doc.custom_restaurant_is_menu_item==1`. After `custom_restaurant_column_break_1`. |
| Is Beverage | `custom_restaurant_is_beverage` | Check | Default `0`. After `custom_restaurant_preparation_time`. |
| Requires Age Verification | `custom_restaurant_requires_age_verification` | Check | Default `0`. Shown when `eval:doc.custom_restaurant_is_beverage==1`. After `custom_restaurant_is_beverage`. |
| Is Restaurant Item | `custom_is_restaurant_item` | Check | Check if item is used in restaurant operations. Default `0`. After `custom_restaurant_item_section`. |
| Kitchen Section | `custom_kitchen_section` | Link | Kitchen section responsible for this item. Link to **Restaurant Kitchen Section**. Shown when `eval:doc.custom_is_restaurant_item==1`. After `custom_is_restaurant_item`. |
| Is Room Charge | `custom_is_room_charge` | Check | Mark as room charge item. Default `0`. After `custom_kitchen_section`. |
| Can Be Repacked | `can_be_repacked` | Check | After `custom_is_room_charge`. |
| Repacked From | `repacked_from` | Link | Link to **Item**. After `can_be_repacked`. |
| Repack Targets | `repack_targets` | Table | Define target items and yield ratios for this source item when repacking. Rows of **Item Repack Target**. Shown when `eval:doc.can_be_repacked`. After `repacked_from`. |

## Material Request

3 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Kitchen Reference | `custom_kitchen_reference` | Data | Reference identifier for tracking material requests (e.g., EVENT-xxx, DAILY-PREP-xxx). Read-only. After `reason`. |
| Reference Doctype | `custom_reference_doctype` | Link | Link to **DocType**. Read-only. After `schedule_date`. |
| Reference Name | `custom_reference_name` | Dynamic Link | Read-only. After `custom_reference_doctype`. |

## POS Closing Entry

17 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Handover Notes | `custom_handover_notes` | Text | Notes for the next shift or important information about this session. After `remarks`. |
| Cash Variance Notes | `custom_cash_variance_notes` | Small Text | Notes for the next shift or important information about this session. After `custom_handover_notes`. |
| Physical Cash Total | `custom_physical_cash_total` | Currency | Notes for the next shift or important information about this session. After `custom_cash_variance_notes`. |
| Expected Cash Amount | `custom_expected_cash_amount` | Currency | Notes for the next shift or important information about this session. After `custom_physical_cash_total`. |
| Total Cash Variance | `custom_total_cash_variance` | Currency | Notes for the next shift or important information about this session. After `custom_expected_cash_amount`. |
| Shift Supervisor | `custom_shift_supervisor` | Link | Supervisor who approved this closing entry (required for large variances). Link to **User**. After `custom_handover_notes`. |
| Restaurant Section | `custom_restaurant_section` | Data | Restaurant section for this POS session. Fetched from `pos_profile.custom_default_restaurant_section`. Read-only. After `custom_shift_supervisor`. |
| Sales Invoices | `custom_sales_invoices` | Table | Sales invoices processed during this POS session. Rows of **POS Closing Sales Invoice**. After `payment_reconciliation`. |
| Total Expected Payments | `custom_total_expected_payments` | Currency | Total expected payments from all payment methods. Read-only. After `payment_reconciliation`. |
| Total Closing Payments | `custom_total_closing_payments` | Currency | Total closing payments from all payment methods. Read-only. After `custom_total_expected_payments`. |
| Total Difference | `custom_total_difference` | Currency | Total difference between expected and closing payments. Read-only. After `custom_total_closing_payments`. |
| Is Preview Draft | `custom_is_preview_draft` | Check | Marks drafts created for shift preview reports. Default `0`. Hidden. After `custom_front_desk_shift`. |
| Payment Entries | `custom_payment_entries` | Table | Payment entries made during the POS session. Rows of **POS Closing Payment Entry**. After `payment_reconciliation`. |
| Device ID | `custom_device_id` | Data | After `custom_restaurant_section`. |
| Opening Time | `custom_opening_time` | Datetime | After `custom_device_id`. |
| Closing Time | `custom_closing_time` | Datetime | After `custom_opening_time`. |
| Session Duration | `custom_session_duration` | Data | Read-only. After `custom_closing_time`. |

## POS Opening Entry

3 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Restaurant Section | `custom_restaurant_section` | Data | Restaurant section for this POS session. Fetched from `pos_profile.custom_default_restaurant_section`. Read-only. After `balance_details`. |
| Shift Supervisor | `custom_shift_supervisor` | Link | Supervisor who approved this opening entry. Link to **User**. After `custom_restaurant_section`. |
| Total Opening Amount | `custom_total_opening_amount` | Currency | Total opening amount across all payment methods. Default `0`. Read-only. After `custom_shift_supervisor`. |

## POS Profile

18 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Allow Table Merge/Split | `custom_allow_table_merge_split` | Check | Shown when `restaurant_mode`. After `kds_enabled`. |
| Auto Print KOT | `custom_auto_print_kot` | Check | Shown when `restaurant_mode`. After `default_order_type`. |
| Default Order Type | `custom_default_order_type` | Select | Options: `Dine In\nTakeaway\nDelivery`. Shown when `restaurant_mode`. After `require_table_for_dine_in`. |
| Kitchen Display System Enabled | `custom_kds_enabled` | Check | Shown when `restaurant_mode`. After `restaurant_mode`. |
| Require Table for Dine In | `custom_require_table_for_dine_in` | Check | Shown when `restaurant_mode`. After `allow_table_merge_split`. |
| Table Layout | `custom_restaurant_table_layout` | Select | Options: `Grid`, `List`, `Floor Plan`. Default `Grid`. After `company`. |
| Restaurant Mode | `custom_restaurant_mode` | Check | After `update_stock`. |
| **Restaurant Configuration** *(section break)* | `custom_restaurant_section` | Section Break | After `update_stock`. |
| Enable Restaurant Mode | `custom_is_restaurant_pos` | Check | Default `0`. After `custom_restaurant_section`. |
| Enable Kitchen Display | `custom_enable_kitchen_display` | Check | Default `1`. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_is_restaurant_pos`. |
| Auto Create KOT | `custom_auto_create_kot` | Check | Default `1`. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_enable_kitchen_display`. |
| Default Kitchen Section | `custom_default_kitchen_section` | Link | Link to **Restaurant Kitchen Section**. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_enable_kitchen_display`. |
| Default Restaurant Section | `custom_default_restaurant_section` | Data | Default restaurant section for this POS profile. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_default_order_type`. |
| **Kitchen Sections** *(section break)* | `custom_restaurant_sections_tab` | Section Break | Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_default_restaurant_section`. |
| Kitchen Sections | `custom_kitchen_sections` | Table | Rows of **POS Profile Kitchen Section**. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_restaurant_sections_tab`. |
| **Table Layout** *(section break)* | `custom_table_layout_tab` | Section Break | Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_kitchen_sections`. |
| Table Layout (JSON) | `custom_table_layout` | Code | JSON configuration for restaurant table layout. Shown when `eval:doc.custom_is_restaurant_pos==1`. After `custom_table_layout_tab`. |
| Allow Table Management | `custom_allow_table_management` | Check | Default `1`. After `custom_enable_kitchen_display`. |

## Payment Entry

8 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Table | `custom_restaurant_table` | Link | Link to **Restaurant Table**. After `custom_restaurant_order`. |
| **Restaurant Payment Details** *(section break)* | `custom_restaurant_payment_section` | Section Break | After `party`. |
| Get Outstanding Transactions | `get_outstanding_transactions` | Button | Shown when `eval:doc.docstatus==0 && doc.party_type === 'Employee' && doc.party && doc.payment_type === 'Receive' && doc.paid_amount`. After `get_outstanding_orders`. |
| Tip Amount | `custom_restaurant_tip_amount` | Currency | After `custom_restaurant_column_break_1`. |
| Payment Method Details | `custom_restaurant_payment_method_details` | Text | After `custom_restaurant_tip_amount`. |
| **Custom Restaurant Column Break 1** *(column break)* | `custom_restaurant_column_break_1` | Column Break | After `custom_restaurant_table`. |
| Front Desk Shift | `custom_front_desk_shift` | Link | Link to **POS Opening Entry**. Read-only. After `mode_of_payment`. |
| POS Opening Entry | `custom_pos_opening_entry` | Link | Link to **POS Opening Entry**. After `custom_front_desk_shift`. |

## Purchase Order

1 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Approval Remarks | `custom_approval_remarks` | Small Text | Read-only. After `status`. |

## Sales Invoice

38 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Customer Tax ID | `custom_customer_tax_id` | Data | After `customer`. |
| Table | `custom_restaurant_table` | Link | Link to **Restaurant Table**. Required when `eval:doc.custom_is_restaurant_order && doc.custom_order_type=="Dine-in"`. After `custom_restaurant_order_section`. |
| **Custom Restaurant Column Break 1** *(column break)* | `custom_restaurant_column_break_1` | Column Break | After `custom_waiter`. |
| **Service Charges** *(section break)* | `custom_restaurant_service_section` | Section Break | Shown when `eval:doc.custom_is_restaurant_order`. After `custom_kitchen_notes`. |
| **Restaurant Order** *(section break)* | `custom_restaurant_order_section` | Section Break | Shown when `eval:doc.custom_is_restaurant_order`. After `amended_from`. |
| Service Charge Rate (%) | `custom_restaurant_service_charge_rate` | Float | After `custom_restaurant_service_section`. |
| Service Charge Amount | `custom_restaurant_service_charge_amount` | Currency | Read-only. After `custom_restaurant_service_charge_rate`. |
| **Custom Restaurant Column Break 2** *(column break)* | `custom_restaurant_column_break_2` | Column Break | After `custom_restaurant_service_charge_amount`. |
| Is Merged | `custom_is_merged` | Check | Indicates if this invoice has been merged into another invoice. Default `0`. Read-only. Hidden. After `custom_restaurant_column_break_2`. |
| Is Restaurant Order | `custom_is_restaurant_order` | Check | Default `0`. After `is_pos`. |
| Table Number | `custom_table_number` | Data | Fetched from `custom_restaurant_table.table_number`. Read-only. After `custom_restaurant_table`. |
| Waiter | `custom_waiter` | Link | Link to **Waiter Secret Key**. After `custom_table_number`. |
| Order Type | `custom_order_type` | Select | Options: `Dine-in`, `Takeaway`, `Delivery`. After `custom_number_of_guests`. |
| Number of Guests | `custom_number_of_guests` | Int | After `custom_restaurant_column_break_1`. |
| Special Instructions | `custom_special_instructions` | Text | After `custom_order_type`. |
| Kitchen Notes | `custom_kitchen_notes` | Small Text | After `custom_special_instructions`. |
| Cancellation Reason | `custom_cancellation_reason` | Small Text | Reason provided when cancelling the order. After `status`. |
| Cancelled Time | `custom_cancelled_time` | Datetime | Timestamp when order was cancelled. Read-only. After `custom_cancellation_reason`. |
| POS Opening Entry | `custom_pos_opening_entry` | Link | Link to **POS Opening Entry**. After `custom_is_restaurant_order`. |
| **KRA / eTIMS** *(tab break)* | `custom__tims_tab` | Tab Break | After `remarks`. |
| CU Serial Number | `custom_cu_serial_number` | Data | Read-only. After `custom__tims_tab`. |
| CU Invoice Number | `custom_cu_invoice_number` | Data | Read-only. After `custom_cu_serial_number`. |
| Original CU Invoice Number | `custom_original_cu_invoice_number` | Data | Read-only. After `custom_cu_invoice_number`. |
| **custom_column_break_odyed** *(column break)* | `custom_column_break_odyed` | Column Break | After `custom_original_cu_invoice_number`. |
| Verify URL | `custom_verify_url` | Data | Read-only. After `custom_column_break_odyed`. |
| QR Code | `custom_qr_code` | Data | Read-only. After `custom_verify_url`. |
| Sales Invoice Signed | `custom_sales_invoice_signed` | Check | Read-only. After `custom_qr_code`. |
| Credit Note Issued | `custom_credit_note_issued` | Check | Read-only. After `custom_sales_invoice_signed`. |
| **KRA Device Logs** *(section break)* | `custom_section_break_prv5c` | Section Break | After `custom_credit_note_issued`. |
| KRA Device Logs Table | `custom_kra_device_logs_table` | Table | Rows of **KRA Device Logs**. Read-only. After `custom_section_break_prv5c`. |
| Logs | `custom_logs` | Small Text | Read-only. After `custom_kra_device_logs_table`. |
| Sign Invoice | `custom_sign_invoice` | Check | After `is_return`. |
| Merged to Reservation | `custom_merged_to_reservation` | Data | Reference to the Hotel Reservation this invoice was merged into. Read-only. Hidden. After `custom_is_merged`. |
| Merged Amount | `custom_merged_amount` | Currency | Amount that was merged to the reservation invoice. Read-only. Hidden. After `custom_merged_to_reservation`. |
| Merged At | `custom_merged_at` | Datetime | Timestamp when the invoice was merged to the reservation. Read-only. Hidden. After `custom_merged_amount`. |
| Reservation Guest | `custom_reservation_guest` | Data | After `custom_merged_at`. |
| Reservation Room | `custom_reservation_room` | Text | After `custom_reservation_guest`. |
| Restaurant Bill Links | `custom_restaurant_bill_links` | Table | Restaurant invoices charged to this room invoice. Rows of **Restaurant Bill Link**. After `custom_reservation_room`. |

## Sales Invoice Item

6 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Preparation Status | `custom_restaurant_preparation_status` | Select | Options: `Pending`, `Preparing`, `Ready`, `Served`. Default `Pending`. After `custom_item_status`. |
| Kitchen Section | `custom_kitchen_section` | Link | Link to **Restaurant Kitchen Section**. Read-only. Hidden. After `item_code`. |
| Special Instructions | `custom_special_instructions` | Text | After `custom_kitchen_section`. |
| Kitchen Notes | `custom_kitchen_notes` | Small Text | After `custom_special_instructions`. |
| Item Status | `custom_item_status` | Select | Options: `Pending`, `Preparing`, `Ready`, `Served`. Default `Pending`. After `custom_kitchen_notes`. |
| HS Code | `custom_hscode` | Data | Custom HS Code for item. After `item_code`. |

## Stock Entry

3 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Kitchen Reference | `custom_kitchen_reference` | Data | Kitchen reference for production cost tracking (e.g., EVENT-xxx, DAILY-PREP-xxx, BREAKFAST-xxx). After `work_order`. |
| Reference Doctype | `custom_reference_doctype` | Link | Link to **DocType**. Read-only. After `remarks`. |
| Reference Name | `custom_reference_name` | Dynamic Link | Read-only. After `custom_reference_doctype`. |

## Stock Reconciliation

1 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Auto Generated | `custom_auto_generated` | Check | Default `0`. Read-only. After `purpose`. |

## Warehouse

1 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Network Printer | `custom_network_printer` | Link | Network printer settings for this warehouse. Link to **Network Printer Settings**. After `warehouse_name`. |

## Work Order

2 custom fields.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Source Invoice | `custom_source_invoice` | Link | Sales Invoice that triggered this work order for restaurant production. Link to **Sales Invoice**. Read-only. After `production_item`. |
| Kitchen Reference | `custom_kitchen_reference` | Data | Reference identifier for tracking production (e.g., Sales Invoice, DAILY-PREP-xxx, BREAKFAST-xxx, EVENT-xxx). Read-only. After `production_item`. |

## Property setters

| DocType | Field | Property | Value |
|---|---|---|---|
| Stock Entry | purpose | in_list_view | 0 |
| Stock Entry | is_return | in_list_view | 0 |
| Stock Entry Detail | actual_qty | in_list_view | 1 |
| Purchase Invoice | bill_no | mandatory_depends_on | eval:!doc.is_return && !doc.is_internal_supplier |
| Purchase Invoice | bill_date | mandatory_depends_on | eval:!doc.is_return && !doc.is_internal_supplier && doc.bill_no |
| Purchase Invoice | bill_no | in_standard_filter | 1 |
| Purchase Invoice | posting_date | in_standard_filter | 1 |
| Purchase Invoice | due_date | in_standard_filter | 1 |
| Purchase Invoice | bill_no | in_list_view | 1 |
| Purchase Invoice | outstanding_amount | in_list_view | 1 |

## Print formats

| Name | DocType | Standard | Disabled | Custom format |
|---|---|---|---|---|
| Sales Invoice - KOT Format | Sales Invoice | No | 0 | 0 |
| Kitchen Order Ticket | Kitchen Order Ticket | Yes | 0 | 0 |
| Front Desk Shift Report | POS Closing Entry | No | 0 | 0 |

## DocType and Salary Component fixtures

- DocType fixture: **POS Profile Kitchen Section** (child table used by POS Profile).
- Salary Component fixture: **Staff Account Deduction** (type Deduction; referenced by the staff account API).
 