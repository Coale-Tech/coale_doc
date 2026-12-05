---
title: Logs
order: 50
---

This page lists where Hoteli writes diagnostic information and the titles it uses, so you can search for them when something goes wrong.

## Where to look

| Place | What it holds | How to open it |
|---|---|---|
| **Error Log** | Tracebacks and messages written by `frappe.log_error` from Hoteli code and from Frappe itself. Every title in the table below comes from here. | Desk > Error Log, filter *Method* or search the title. |
| **Scheduled Job Log** | Start, success or failure of each scheduled job, see [Scheduled jobs](scheduled-jobs.md). | Desk > Scheduled Job Log. |
| **Notification Log** | Messages sent to users, for example housekeeping verification reminders and stay-extension notices. | The bell icon, or Desk > Notification Log. |
| **Version** | Change history of the DocTypes with *Track Changes* (Hotel Settings and others). | The *Timeline* at the bottom of a form. |
| Bench log files | `logs/web.log`, `logs/worker.log`, `logs/schedule.log` and the `frappe.log` file written by `frappe.logger()`. Hoteli writes informational lines (for example `Daily housekeeping tasks created: ...`) and errors that were handled. | On the server, in the bench `logs` folder. |

Some Error Log entries are informational. The stay extension job writes entries titled `auto_extend_checked_in_guests` that report progress (`Running auto-extension for reservations due on ...`); they do not mean that something failed.

## Error Log titles by area

A title with `{…}` in it contains a document name or other value that is filled in at run time.

### Additional charges

Module `hoteli.hoteli.api.additional_charges_api`.

| Error Log title | Written by |
|---|---|
| Error adding additional charges | `add_additional_charges` |
| Error creating additional charges invoice | `create_additional_charges_invoice` |
| Error fetching additional charges | `get_additional_charges` |
| Error fetching laundry items | `get_laundry_items` |
| Error fetching service items | `get_service_items` |
| Error removing additional charge | `remove_additional_charge` |

### Advance payments

Module `hoteli.hoteli.api.advance_payment_api`.

| Error Log title | Written by |
|---|---|
| Advance Payment API Error | `generate_advance_payment_receipt` |
| Advance Payment API Error | `get_advance_payment_summary` |
| Advance Payment API Error | `initiate_refund_approval` |
| Advance Payment API Error | `notify_managers_of_approval_request` |
| Advance Payment API Error | `print_advance_payment_receipt` |
| Advance Payment API Error | `process_advance_payment` |
| Duplicate Reconciliation | `reconcile_advance_payment` |
| M-Pesa Allocation Error | `process_advance_payment` |
| Multi-Invoice Advance Allocation Error | `allocate_advances_to_multiple_invoices` |
| Multi-Invoice Allocation Error | `allocate_advances_to_multiple_invoices` |
| allocate_advances_to_multiple_invoices | `allocate_advances_to_multiple_invoices` |

### Banquet halls

Module `hoteli.hoteli.api.banquet_hall_api`.

| Error Log title | Written by |
|---|---|
| Error creating banquet hall | `create_banquet_hall` |
| Error fetching banquet hall | `get_banquet_hall` |
| Error fetching banquet hall stats | `get_banquet_hall_stats` |
| Error fetching banquet halls | `get_banquet_hall_list` |
| Error fetching hall availability | `get_hall_availability_calendar` |
| Error toggling hall status | `toggle_hall_status` |
| Error updating banquet hall | `update_banquet_hall` |

### Chef dashboard, production and kitchen stock

Module `hoteli.hoteli.api.chef_api`.

| Error Log title | Written by |
|---|---|
| Error confirming attendance | `confirm_staff_attendance` |
| Error creating material request | `create_chef_material_request` |
| Error getting BOM items | `get_bom_items` |
| Error getting breakfast guests | `get_breakfast_guests_today` |
| Error getting chef dashboard stats | `get_chef_dashboard_stats` |
| Error getting chef settings | `get_chef_settings` |
| Error getting daily prep BOM items | `get_daily_prep_bom_items` |
| Error getting event production costs | `get_event_production_costs` |
| Error getting item stock qty | `get_item_stock_qty` |
| Error getting low stock items | `get_low_stock_items` |
| Error getting production history | `get_all_production_history` |
| Error getting raw materials | `get_raw_materials_with_valuation` |
| Error getting shift assignments | `get_kitchen_shift_assignments` |
| Error getting stock balances | `get_stock_balances` |
| Error getting upcoming events | `get_upcoming_events_for_meals` |
| Error getting warehouse items | `get_warehouse_items` |
| Error getting work orders by reference | `get_work_orders_by_reference` |
| Error in produce_and_complete_meals | `produce_and_complete_meals` |
| Error issuing stock items | `issue_stock_items` |
| Error saving chef settings | `save_chef_settings` |
| _create_work_order_with_production | `_create_work_order_with_production` |
| produce_and_complete_meals | `produce_and_complete_meals` |

### Cleaning supplies

Module `hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies_api`.

| Error Log title | Written by |
|---|---|
| Cleaning Supplies Creation Error | `create_cleaning_supplies_request` |
| Cleaning Supplies Delete Error | `delete_cleaning_supplies_request` |
| Cleaning Supplies Status Update Error | `update_cleaning_supplies_status` |
| Cleaning Supplies Update Error | `update_cleaning_supplies_request` |
| Material Request Creation Error | `create_material_request_from_cleaning_supplies` |
| Stock Entry Issue Creation Error | `create_stock_entry_issue_from_cleaning_supplies` |
| Stock Entry Submit Error | `submit_stock_entry` |
| Stock Entry Transfer Creation Error | `create_stock_entry_transfer_from_cleaning_supplies` |
| Warehouse Balance Error | `get_warehouse_balance` |
| Workflow Status Error | `get_cleaning_supplies_workflow_status` |

### Daily Operations Report

Module `hoteli.hoteli.api.daily_report`.

| Error Log title | Written by |
|---|---|
| daily_report._collect_breakfast_data | `_collect_breakfast_data` |
| daily_report._collect_cash_collection_split | `_collect_cash_collection_split` |
| daily_report._collect_checkin_checkout_log | `_collect_checkin_checkout_log` |
| daily_report._collect_department_summary | `_collect_department_summary` |
| daily_report._collect_events_data | `_collect_events_data` |
| daily_report._collect_events_with_costs | `_collect_events_with_costs` |
| daily_report._collect_financial_data | `_collect_financial_data` |
| daily_report._collect_front_desk_shifts | `_collect_front_desk_shifts` |
| daily_report._collect_housekeeping_data | `_collect_housekeeping_data` |
| daily_report._collect_kitchen_summary | `_collect_kitchen_summary` |
| daily_report._collect_maintenance_data | `_collect_maintenance_data` |
| daily_report._collect_pos_sessions_data | `_collect_pos_sessions_data` |
| daily_report._collect_reservation_data | `_collect_reservation_data` |
| daily_report._collect_restaurant_data | `_collect_restaurant_data` |
| daily_report._collect_restaurant_shifts | `_collect_restaurant_shifts` |
| daily_report._collect_room_data | `_collect_room_data` |
| daily_report._collect_shift_notes | `_collect_shift_notes` |
| daily_report._collect_stock_summary | `_collect_stock_summary` |
| daily_report.generate_daily_report | `generate_daily_report` |

### Dashboard and navigation counts

Module `hoteli.hoteli.api.dashboard`.

| Error Log title | Written by |
|---|---|
| Error fetching front desk shift | `get_active_front_desk_shift` |
| Error fetching petty cash stats | `get_petty_cash_stats` |
| Error fetching recent activities | `get_recent_activities` |
| Error fetching recent reservations | `get_recent_reservations` |

### Employees

Module `hoteli.hoteli.api.employee_api`.

| Error Log title | Written by |
|---|---|
| Error creating employee | `create_employee` |
| get_employee | `get_employee` |
| update_employee | `update_employee` |

### Event Booking controller methods

Module `hoteli.hoteli.doctype.event_booking.event_booking`.

| Error Log title | Written by |
|---|---|
| Error creating commission supplier | `create_commission_supplier` |
| Failed to send cancellation email | `send_cancellation_email` |
| Failed to send confirmation email | `send_confirmation_email` |
| send_confirmation_email | `send_confirmation_email` |

### Event bookings

Module `hoteli.hoteli.api.event_booking_api`.

| Error Log title | Written by |
|---|---|
| Error adding event items | `add_event_items` |
| Error approving commission | `approve_commission` |
| Error closing event | `close_event` |
| Error completing event day | `complete_event_day` |
| Error creating event day stock issue | `create_event_day_stock_issue` |
| Error creating event items material request | `create_event_items_material_request` |
| Error creating event stock issue | `create_event_stock_issue` |
| Error creating invoice | `create_event_invoice` |
| Error creating kitchen material request | `create_kitchen_material_request` |
| Error fetching bank accounts | `get_bank_accounts` |
| Error fetching commission details | `get_commission_details` |
| Error fetching payment modes | `get_payment_modes` |
| Error fetching suppliers | `get_suppliers_for_commission` |
| Error getting stock items | `get_stock_items_for_event` |
| Error updating commission | `update_commission` |
| Error updating event items | `update_event_items` |
| Event cost tracking error | `get_event_cost_tracking` |
| Failed to get pricing mode | `get_event_cost_tracking` |
| get_event_cost_tracking | `get_event_cost_tracking` |

### Front desk shifts

Module `hoteli.hoteli.api.front_desk_shift`.

| Error Log title | Written by |
|---|---|
| Error acknowledging note | `acknowledge_handover_note` |
| Error cleaning up orphaned preview drafts | `cleanup_orphaned_preview_drafts` |
| Error closing shift | `close_shift` |
| Error downloading shift report PDF | `download_shift_report_pdf` |
| Error generating active shift preview report | `get_active_shift_preview_report` |
| Error getting POS profiles | `get_pos_profiles` |
| Error getting active shift | `get_active_shift` |
| Error getting current shift details | `get_current_shift_details` |
| Error getting payment modes | `get_payment_modes` |
| Error getting pending handover notes | `get_pending_handover_notes` |
| Error getting previous shift handover data | `get_previous_shift_handover_data` |
| Error getting shift checkin/checkout list | `get_shift_checkin_checkout_list` |
| Error getting shift history | `get_shift_history` |
| Error getting shift payment mode summary | `get_shift_payment_mode_summary` |
| Error getting shift report | `get_shift_report` |
| Error getting shift summary | `get_shift_summary` |
| Error in batch advance payment details | `_batch_get_advance_payment_details` |
| Error in batch invoice payment details | `_batch_get_invoice_payment_details` |
| Error in batch resolve room numbers | `_batch_resolve_room_numbers` |
| Error in get_reservations_financials | `get_reservations_financials` |
| Error opening shift | `open_shift` |
| _get_advance_payment_details | `_get_advance_payment_details` |
| _get_invoice_payment_modes | `_get_invoice_payment_modes` |
| _get_reservation_invoice_payment_details | `_get_reservation_invoice_payment_details` |
| cleanup_orphaned_preview_drafts | `cleanup_orphaned_preview_drafts` |
| download_shift_report_pdf | `download_shift_report_pdf` |
| get_active_shift_preview_report | `get_active_shift_preview_report` |
| get_payment_modes | `get_payment_modes` |
| invalidate_shift_report_cache | `invalidate_shift_report_cache` |
| shift_report_financials | `_get_reservations_financials_map` |

### Guests

Module `hoteli.hoteli.api.guest_api`.

| Error Log title | Written by |
|---|---|
| Error creating guest | `create_guest` |
| Error fetching guests | `get_guest_list` |
| delete_guest | `delete_guest` |
| get_guest | `get_guest` |
| update_guest | `update_guest` |

### Hotel Reservation controller methods

Module `hoteli.hoteli.doctype.hotel_reservation.hotel_reservation`.

| Error Log title | Written by |
|---|---|
| Error updating guest info | `update_guest_info` |
| Hotel Reservation Rate Error | `_get_rate_from_rate_plan` |
| Hotel Reservation Rate Error | `_get_rate_from_room_type` |
| check_out | `check_out` |
| check_out_guest | `check_out_guest` |

### Hotel Settings controller methods

Module `hoteli.hoteli.doctype.hotel_settings.hotel_settings`.

| Error Log title | Written by |
|---|---|
| release_stuck_rooms | `release_stuck_rooms` |

### Housekeeping

Module `hoteli.hoteli.api.housekeeping_api`.

| Error Log title | Written by |
|---|---|
| Complete Task Error | `complete_task` |
| Error creating housekeeping stock issue | `create_housekeeping_stock_issue` |
| Error creating housekeeping transfer request | `create_housekeeping_transfer_request` |
| Error fetching housekeeping items | `get_housekeeping_items` |
| Error fetching item stock qty | `get_item_stock_qty` |
| Error fetching warehouse items | `get_warehouse_items` |
| Error getting housekeeping stock summary | `get_housekeeping_stock_summary` |
| Housekeeping: supplies history not recorded | `_append_task_supply_history` |
| Housekeeping: {…} left as draft | `_submit_or_keep_draft` |
| Update Room Housekeeping Status Error | `update_room_housekeeping_status` |

### Housekeeping Task controller methods

Module `hoteli.hoteli.doctype.housekeeping_task.housekeeping_task`.

| Error Log title | Written by |
|---|---|
| Housekeeping: failed to create Maintenance Task | `maybe_create_maintenance_task` |

### Inventory, stock take and requisitions

Module `hoteli.hoteli.api.inventory_api`.

| Error Log title | Written by |
|---|---|
| Consumables MR left as draft | `create_consumables_material_request` |
| Error approving purchase return | `approve_purchase_return` |
| Error creating debit note | `create_debit_note` |
| Error creating debit note for PR return | `create_debit_note_for_pr_return` |
| Error creating material request | `create_material_request` |
| Error creating purchase receipt return | `create_purchase_receipt_return` |
| Error creating stock reconciliation | `create_stock_reconciliation` |
| Error fetching MR stats | `get_material_request_stats` |
| Error fetching PO stats | `get_purchase_order_stats` |
| Error fetching Purchase Invoice stats | `get_purchase_invoice_stats` |
| Error fetching Purchase Receipt stats | `get_purchase_receipt_stats` |
| Error fetching material requests | `get_material_requests` |
| Error fetching purchase invoices | `get_purchase_invoices` |
| Error fetching purchase orders | `get_purchase_orders` |
| Error fetching purchase receipts | `get_purchase_receipts` |
| Error fetching reconciliation stats | `get_stock_reconciliation_stats` |
| Error fetching stock issue stats | `get_stock_issue_stats` |
| Error fetching stock issues | `get_stock_issues` |
| Error fetching stock reconciliations | `get_stock_reconciliations` |
| Error fetching stock transfer stats | `get_stock_transfer_stats` |
| Error fetching stock transfers | `get_stock_transfers` |
| Error getting all warehouse stock balances | `get_all_warehouse_stock_balances` |
| Error getting purchase invoice for return | `get_purchase_invoice_for_return` |
| Error getting purchase receipt for return | `get_purchase_receipt_for_return` |
| Error getting returns | `get_returns_against` |
| Error getting warehouse stock snapshot | `get_warehouse_stock_snapshot` |
| Error in scheduled stock take | `run_scheduled_stock_take` |
| Error rejecting purchase return | `reject_purchase_return` |
| Error submitting return | `submit_purchase_return` |
| Error updating MR workflow status | `update_material_request_workflow_status` |
| Error updating Stock Entry workflow status | `update_stock_entry_workflow_status` |
| Failed to get Material Request detail | `get_material_request_detail` |
| Item Warehouse Balances | `get_item_warehouse_balances` |
| Purchase Invoice Auto-Create | `auto_create_purchase_invoice_from_receipt` |
| create_consumables_material_request failed | `create_consumables_material_request` |
| create_debit_note_for_pr_return | `create_debit_note_for_pr_return` |

### Key cards

Module `hoteli.hoteli.api.key_card_api`.

| Error Log title | Written by |
|---|---|
| Key Card API | `extend_card` |
| Key Card API | `extend_reservation_cards` |
| Key Card API | `handle_room_change` |
| Key Card API | `invalidate_reservation_cards` |
| Key Card API | `invalidate_room_cards` |
| Key Card API | `issue_guest_card` |

### Kitchen and bar display, restaurant invoices

Module `hoteli.hoteli.api.restaurant_kitchen_api`.

| Error Log title | Written by |
|---|---|
| Error updating kitchen order status | `update_kitchen_order_status` |
| Failed to create kitchen bar orders | `create_kitchen_bar_orders` |
| Failed to create restaurant invoice | `create_restaurant_invoice` |
| Failed to get kitchen display orders | `get_bar_display_orders` |
| Failed to get kitchen display orders | `get_kitchen_display_orders` |
| Failed to get order details | `get_order_details` |
| Failed to get served orders for finalization | `get_served_orders_for_finalization` |
| Failed to split invoice | `split_restaurant_invoice` |
| Kitchen Production Error | `complete_production_workflow` |
| Kitchen Production Stock Error | `create_work_order_with_stock_entries` |
| Production Workflow Error | `start_production_workflow` |
| Sales Invoice Items query failed | `get_bar_display_orders` |
| Sales Invoice Items query failed | `get_kitchen_display_orders` |
| create_work_order_with_stock_entries | `create_work_order_with_stock_entries` |
| finalize_draft_invoice | `finalize_draft_invoice` |
| print_kitchen_bar_order | `print_kitchen_bar_order` |

### M-Pesa integration

Module `hoteli.hoteli.api.mpsa_integration`.

| Error Log title | Written by |
|---|---|
| Error fetching M-Pesa payments | `get_unallocated_mpesa_payments` |

### POS closing

Module `hoteli.hoteli.api.pos_closing_api`.

| Error Log title | Written by |
|---|---|
| Error checking existing closing entry | `check_existing_closing_entry` |
| Error getting session pending orders | `get_session_pending_orders` |
| Error submitting closing entry | `submit_existing_closing_entry` |
| Failed to generate POS session report | `get_pos_session_report` |
| Failed to get closing entry data | `get_closing_entry_data` |
| POS Closing Entry Created | `create_pos_closing_entry` |
| POS Closing Entry Creation Failed | `create_pos_closing_entry` |

### POS integration

Module `hoteli.hoteli.api.pos_integration_api`.

| Error Log title | Written by |
|---|---|
| Failed to clear table status | `clear_table_status` |
| Failed to complete table orders | `complete_table_orders` |
| Failed to finalize table order | `finalize_table_order` |
| Failed to get finalization summary | `get_finalization_summary` |
| Failed to get order payment status | `get_order_payment_status` |
| Failed to get table orders | `get_table_orders` |
| Failed to process invoice payment | `process_invoice_payment` |
| Failed to update customer loyalty | `finalize_table_order` |
| Failed to update customer loyalty | `update_customer_loyalty_for_table` |

### POS opening

Module `hoteli.hoteli.api.pos_opening_api`.

| Error Log title | Written by |
|---|---|
| Error validating user POS profile access | `validate_user_pos_profile_access` |
| Failed to get POS opening defaults | `get_pos_opening_defaults` |
| Failed to get current POS opening | `get_current_pos_opening` |

### Payment processing

Module `hoteli.hoteli.api.payment_processing_api`.

| Error Log title | Written by |
|---|---|
| Failed to process refund | `process_refund` |

### Petty cash

Module `hoteli.hoteli.api.petty_cash_api`.

| Error Log title | Written by |
|---|---|
| Error creating expense | `create_expense` |
| Error creating journal entry | `create_journal_entry` |
| Error creating replenishment request | `create_replenishment_request` |
| Error creating supplier payment | `pay_supplier_with_references` |
| Error getting invoice details | `get_purchase_invoice_details` |
| Error getting petty cash dashboard | `get_petty_cash_dashboard` |
| Error getting petty cash settings | `get_petty_cash_settings` |
| Error getting petty cash transactions | `get_petty_cash_transactions` |
| Error getting recent journal entries | `get_recent_journal_entries` |
| Error getting recent payment entries | `get_recent_payment_entries` |
| Error getting replenishment requests | `get_replenishment_requests` |
| Error getting supplier details | `get_supplier_details` |
| Error replenishing petty cash | `replenish_petty_cash` |
| Error saving petty cash settings | `save_petty_cash_settings` |
| Petty Cash API | `create_default_settings` |
| Petty Cash API | `create_expense` |
| Petty Cash API | `get_petty_cash_dashboard` |
| get_supplier_details | `get_supplier_details` |

### Reservations

Module `hoteli.hoteli.api.reservation_api`.

| Error Log title | Written by |
|---|---|
| Customer creation error | `create_customer` |
| Error adding guest during stay | `add_guest_during_stay` |
| Error checking in guest | `check_in_guest` |
| Error creating additional guest invoice | `_create_additional_guest_invoice` |
| Error creating deposit invoice | `create_deposit_invoice` |
| Error getting checked-in rooms for charging | `get_checked_in_rooms_for_charging` |
| Error getting invoice status | `get_invoice_status` |
| Error getting room guest info | `get_room_guest_info` |
| Error merging restaurant order to room | `merge_restaurant_order_to_room` |
| Error unmerging restaurant order | `unmerge_restaurant_order` |
| Error updating guest type | `update_guest_type` |
| Failed to create stock entry for room charge (invoice | `_create_stock_entry_for_room_charge` |
| Failed to log room change to shift | `_log_room_change_to_shift` |
| Get Reservation Details Error | `get_reservation_details` |
| Guest Checkout Error | `check_out_guest` |
| KRA signing at checkout | `_kra_sign_checkout_invoice` |
| Reservation creation error | `create_reservation` |
| bulk_cancel_reservations | `bulk_cancel_reservations` |
| sign_invoice_with_kra | `sign_invoice_with_kra` |
| unmerge_restaurant_order | `unmerge_restaurant_order` |

### Reservations, billing, reports and dashboards (public_api)

Module `hoteli.hoteli.api.public_api`.

| Error Log title | Written by |
|---|---|
| Error fetching accounts | `get_accounts` |
| Error fetching available rooms | `get_available_rooms` |
| Error fetching cleaning supplies settings | `get_cleaning_supplies_settings` |
| Error fetching cost centers | `get_cost_centers` |
| Error fetching customers | `get_customer_list` |
| Error fetching guests | `get_guest_list` |
| Error fetching occupancy report data | `get_occupancy_report_data` |
| Error fetching room types | `get_room_type_list` |
| Error fetching warehouses | `get_warehouses` |
| Error getting KPI data | `get_kpi_data` |
| Error getting booking patterns | `get_booking_patterns_by_day` |
| Error getting check-in/check-out analytics | `get_checkin_checkout_analytics` |
| Error getting cost analytics | `get_cost_analytics` |
| Error getting event analytics data | `get_event_analytics_data` |
| Error getting guest analytics data | `get_guest_analytics_data` |
| Error getting guest demographics | `get_occupancy_guest_demographics` |
| Error getting housekeeping impact | `get_housekeeping_impact_on_occupancy` |
| Error getting kitchen analytics data | `get_kitchen_analytics_data` |
| Error getting occupancy analytics | `get_occupancy_analytics` |
| Error getting operational metrics | `get_occupancy_operational_metrics` |
| Error getting restaurant analytics data | `get_restaurant_analytics_data` |
| Error getting revenue analytics | `get_revenue_analytics` |
| Error getting revenue report data | `get_revenue_report_data` |
| Error getting room type availability | `get_all_room_types_availability` |
| Error getting room utilization analytics | `get_room_utilization_analytics` |
| Error saving cleaning supplies settings | `save_cleaning_supplies_settings` |
| Stock Entry Creation Error | `create_stock_entry` |
| get_all_room_types_availability | `get_all_room_types_availability` |
| get_guest_details | `get_guest_details` |
| get_rate_plans_for_room_type | `get_rate_plans_for_room_type` |
| get_room_type_details | `get_room_type_details` |
| get_stock_entries_by_purpose | `get_stock_entries_by_purpose` |

### Restaurant POS

Module `hoteli.hoteli.api.restaurant_pos_api`.

| Error Log title | Written by |
|---|---|
| Failed to create restaurant invoice | `create_restaurant_invoice` |
| Failed to create restaurant order | `create_restaurant_order` |
| Failed to get restaurant POS data | `get_restaurant_pos_data` |
| Failed to get restaurant orders | `get_restaurant_orders` |
| Restaurant Menu Items Error | `get_restaurant_menu_items` |
| Restaurant POS | `get_kitchen_sections_for_profile` |
| Restaurant POS Config Error | `get_restaurant_pos_config` |

### Restaurant Settings controller methods

Module `hoteli.hoteli.doctype.restaurant_settings.restaurant_settings`.

| Error Log title | Written by |
|---|---|
| BOM Cost Update Error | `update_bom_costs` |
| Failed to save restaurant settings | `save_restaurant_settings` |

### Restaurant tables and waiters

Module `hoteli.hoteli.api.restaurant_core_api`.

| Error Log title | Written by |
|---|---|
| Error getting customer invoices | `get_customer_invoices` |
| Error getting customer list | `get_customer_list` |
| Error getting customer payments | `get_customer_payments` |
| Error getting merged orders | `get_merged_orders` |
| Error merging customer invoices | `merge_customer_invoices` |
| Failed to create Restaurant Table DocType | `create_restaurant_table_doctype` |
| Failed to get restaurant tables | `get_restaurant_tables` |
| Failed to merge orders | `merge_orders` |
| Failed to update table status | `update_table_status` |
| close_table | `close_table` |
| open_table | `open_table` |

### Room types

Module `hoteli.hoteli.api.room_type_api`.

| Error Log title | Written by |
|---|---|
| Error checking room availability | `check_room_availability` |
| Error creating room type | `create_room_type` |
| Error fetching room types | `get_room_type_list` |
| delete_room_type | `delete_room_type` |
| get_room_type | `get_room_type` |
| get_room_type_stats | `get_room_type_stats` |
| update_room_type | `update_room_type` |

### Rooms

Module `hoteli.hoteli.api.room_api`.

| Error Log title | Written by |
|---|---|
| Error creating room | `create_room` |
| Error fetching room stats | `get_room_stats` |
| Error fetching rooms | `get_room_list` |
| complete_maintenance | `complete_maintenance` |
| delete_room | `delete_room` |
| get_room | `get_room` |
| schedule_maintenance | `schedule_maintenance` |
| update_room | `update_room` |
| update_room_checkout | `update_room_checkout` |
| update_room_status | `update_room_status` |

### Waiter PIN authentication

Module `hoteli.hoteli.api.waiter_auth_api`.

| Error Log title | Written by |
|---|---|
| Waiter Auth Error | `verify_waiter_secret_key` |

### hoteli.hoteli.api.api_utils

Module `hoteli.hoteli.api.api_utils`.

| Error Log title | Written by |
|---|---|
| __exit__ | `__exit__` |
| wrapper | `wrapper` |

### hoteli.hoteli.api.pos.operations

Module `hoteli.hoteli.api.pos.operations`.

| Error Log title | Written by |
|---|---|
| Error in allocate_multiple_mpesa_c2b_payments | `allocate_multiple_mpesa_c2b_payments` |
| Error in get_all_mpesa_payments | `get_all_mpesa_payments` |
| Error in get_mpesa_c2b_payments | `get_mpesa_c2b_payments` |
| Error in pull_all_mpesa_transactions | `pull_all_mpesa_transactions` |
| Failed to get payment methods for profile | `get_payment_methods_for_profile` |
| Failed to import pull_transactions | `pull_all_mpesa_transactions` |
| allocate_mpesa_c2b_payment | `allocate_mpesa_c2b_payment` |

### hoteli.hoteli.api.simplified_menu_api

Module `hoteli.hoteli.api.simplified_menu_api`.

| Error Log title | Written by |
|---|---|
| Failed to get all sales items | `get_all_sales_items` |
| Failed to get items by group | `get_items_by_group` |
| Restaurant filtering failed | `get_simplified_restaurant_menu` |
| Simplified menu loading failed | `get_simplified_restaurant_menu` |

### hoteli.hoteli.doc_events.material_request

Module `hoteli.hoteli.doc_events.material_request`.

| Error Log title | Written by |
|---|---|
| Material Request Print Error | `on_material_request_submit` |

### hoteli.hoteli.doc_events.stock_entry

Module `hoteli.hoteli.doc_events.stock_entry`.

| Error Log title | Written by |
|---|---|
| Stock Entry Print Error | `on_stock_entry_submit` |

### hoteli.hoteli.doctype.advance_refund_approval.advance_refund_approval

Module `hoteli.hoteli.doctype.advance_refund_approval.advance_refund_approval`.

| Error Log title | Written by |
|---|---|
| Refund Execution Error | `execute_refund` |

### hoteli.hoteli.doctype.banquet_hall.banquet_hall

Module `hoteli.hoteli.doctype.banquet_hall.banquet_hall`.

| Error Log title | Written by |
|---|---|
| Failed to parse time | `parse_time` |
| Failed to parse time using get_time | `parse_time` |

### hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies

Module `hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies`.

| Error Log title | Written by |
|---|---|
| Cleaning Supplies - Material Request Creation Error | `create_material_request` |
| Cleaning Supplies - Stock Entry Issue Creation Error | `create_stock_entry_issue` |
| Cleaning Supplies - Stock Entry Transfer Creation Error | `create_stock_entry_transfer` |

### hoteli.hoteli.events.sales_invoice

Module `hoteli.hoteli.events.sales_invoice`.

| Error Log title | Written by |
|---|---|
| Kitchen Order Auto-Complete | `create_kitchen_order_status` |
| Kitchen Order Status Cancellation | `cancel_kitchen_order_status` |
| Kitchen Order Status Creation | `create_kitchen_order_status` |
| Kitchen Order Status Production Integration | `handle_kitchen_order_status_update` |
| Kitchen Order Status Update | `update_kitchen_order_status_on_submit` |
| Payment Reference Cleanup | `_cleanup_payment_references` |
| Production Workflow Error | `create_kitchen_order_status` |
| Sales Invoice Advance Payment Cleanup | `handle_advance_payment_cleanup` |

### hoteli.hoteli.overrides.sales_invoice

Module `hoteli.hoteli.overrides.sales_invoice`.

| Error Log title | Written by |
|---|---|
| Restaurant Order | `free_table_if_last_order` |
| Restaurant Order | `notify_kitchen` |
| Restaurant Order | `update_table_status` |
| Restaurant Sales Invoice | `set_kitchen_sections` |
| Restaurant Sales Invoice | `validate` |

### hoteli.hoteli.setup.install

Module `hoteli.hoteli.setup.install`.

| Error Log title | Written by |
|---|---|
| Could not create is_housekeeping_item field | `setup_housekeeping_item_flag` |
| Hoteli installation failed | `after_install` |

### hoteli.hoteli.tasks.daily_report

Module `hoteli.hoteli.tasks.daily_report`.

| Error Log title | Written by |
|---|---|
| Daily Report Duplicate | `generate_nightly_report` |
| Daily Report Email Failed | `send_daily_report_email` |
| Daily Report Generation Failed | `generate_nightly_report` |

### hoteli.hoteli.tasks.daily_stay_extension

Module `hoteli.hoteli.tasks.daily_stay_extension`.

| Error Log title | Written by |
|---|---|
| Auto Extension Check Failed | `check_and_run_auto_extension` |
| Auto Extension Failed | `auto_extend_checked_in_guests` |
| Auto Extension Failed - {…} | `auto_extend_checked_in_guests` |
| Day Check-In Conversion | `convert_expired_day_checkins` |
| Day Check-In Conversion Failed | `convert_expired_day_checkins` |
| Error updating room checkout dates | `update_room_checkout_dates` |
| Key Card Extension | `extend_single_reservation` |
| _create_day_checkin_adjustment_invoice | `_create_day_checkin_adjustment_invoice` |
| _update_invoice_for_normal_rate | `_update_invoice_for_normal_rate` |
| auto_extend_checked_in_guests | `auto_extend_checked_in_guests` |
| create_supplementary_invoice | `create_supplementary_invoice` |
| extend_single_reservation | `extend_single_reservation` |
| handle_invoice_update | `handle_invoice_update` |
| send_extension_notifications | `send_extension_notifications` |
| update_draft_invoice | `update_draft_invoice` |
| update_room_checkout_dates | `update_room_checkout_dates` |

### hoteli.hoteli.utils.jinja_methods

Module `hoteli.hoteli.utils.jinja_methods`.

| Error Log title | Written by |
|---|---|
| get_restaurant_session_detail({…}) | `get_restaurant_session_detail` |
| get_shift_detail({…}) | `get_shift_detail` |

### hoteli.hoteli.utils.reservation_billing

Module `hoteli.hoteli.utils.reservation_billing`.

| Error Log title | Written by |
|---|---|
| Error creating sales invoice | `create_sales_invoice` |
| Multi-Invoice Advance Allocation Error | `validate_invoices_for_checkout` |

### hoteli.hoteli.utils.update_bom_costs

Module `hoteli.hoteli.utils.update_bom_costs`.

| Error Log title | Written by |
|---|---|
| BOM Cost Update - Successful Run | `update_all_bom_costs` |
| BOM Cost Update Errors | `update_all_bom_costs` |

## Related pages

- [Troubleshooting](troubleshooting.md)
- [Error messages](error-messages.md)
- [Scheduled jobs](scheduled-jobs.md)
