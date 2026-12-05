---
title: Error messages
order: 20
---

Every validation message that Hoteli raises with `frappe.throw` (367 call sites in 59 modules), grouped by the module that raises it. Text in `{…}` is filled in at run time (a document name, a number, a room number). The messages appear in the red dialog in Desk, in the Hotel web app as an error toast or inline message, and in the `exc`/`_server_messages` of API responses (HTTP 417). Use the **Raised by** column to find the function; the [troubleshooting](troubleshooting.md) page explains the most common ones in more detail.

Messages produced by ERPNext, HRMS or Frappe themselves (for example stock shortage or mandatory-field errors) are not listed here. Messages that are built from variables only, or passed through from an exception text, are not listed either.

## Additional charges

Module `hoteli.hoteli.api.additional_charges_api`.

| Message | Raised by |
|---|---|
| No customer found. Please create a customer first. | `get_or_create_walk_in_customer` |

## Banquet halls

Module `hoteli.hoteli.api.banquet_hall_api`.

| Message | Raised by |
|---|---|
| Failed to create banquet hall: {0} | `create_banquet_hall` |
| Invalid value for {…}. Please enter a valid number. | `create_banquet_hall` |
| Banquet Hall not found | `get_banquet_hall` |
| Failed to fetch banquet hall details | `get_banquet_hall` |
| Failed to fetch banquet halls | `get_banquet_hall_list` |
| Failed to fetch availability calendar | `get_hall_availability_calendar` |
| Banquet Hall not found | `toggle_hall_status` |
| Failed to toggle hall status | `toggle_hall_status` |
| Banquet Hall not found | `update_banquet_hall` |
| Failed to update banquet hall: {0} | `update_banquet_hall` |
| Invalid value for {…}. Please enter a valid number. | `update_banquet_hall` |

## Cleaning supplies

Module `hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies_api`.

| Message | Raised by |
|---|---|
| Material Request already exists for this cleaning supplies request | `create_material_request_from_cleaning_supplies` |
| Stock Entry Issue already exists for this cleaning supplies request | `create_stock_entry_issue_from_cleaning_supplies` |
| Stock Entry Transfer already exists for this cleaning supplies request | `create_stock_entry_transfer_from_cleaning_supplies` |
| Not permitted to delete this document | `delete_cleaning_supplies_request` |
| Only draft requests can be deleted | `delete_cleaning_supplies_request` |

## Customer Statement Report

Module `hoteli.hoteli.report.customer_statement_report.customer_statement_report`.

| Message | Raised by |
|---|---|
| Please set filter: {0} | `execute` |
| Receivable account not found for company {0} | `execute` |
| Receivable account not found for company {0} | `get_all_customers_aging_summary` |

## Daily Operations Report

Module `hoteli.hoteli.api.daily_report`.

| Message | Raised by |
|---|---|
| No Daily Operations Report found for {…}. Generate the report first. | `_send_report_email` |
| No recipients configured. Add emails in Hotel Settings &gt; Daily Report Recipients. | `send_report_email` |

## Event Booking controller methods

Module `hoteli.hoteli.doctype.event_booking.event_booking`.

| Message | Raised by |
|---|---|
| Day {0}: Selected hall {1} is not available - {2} | `check_halls_availability` |
| Commission payment already created | `create_commission_payment` |
| No commission agent found for this booking | `create_commission_payment` |
| Payment amount must be between 0 and the commission amount | `create_commission_payment` |
| Invoice {0} is already fully paid or has no outstanding amount | `create_invoice_payment` |
| M-Pesa allocation failed: {0} | `create_invoice_payment` |
| No cash/bank account found for company {0}. Please set up Chart of Accounts properly. | `create_invoice_payment` |
| No sales invoice found for this booking | `create_invoice_payment` |
| No Income Account found for company {0}. Please set up Chart of Accounts properly or add an Income Account. | `get_income_account` |
| Cannot close event. The following days are not completed: {0} | `validate_can_close` |
| Commission Agent is required when commission is enabled. Please specify a commission agent or contact person. | `validate_commission` |
| Commission Amount is required for fixed amount commission | `validate_commission` |
| Commission Rate is required for percentage based commission | `validate_commission` |
| Commission Rate must be between 0 and 100 | `validate_commission` |
| Commission amount cannot exceed total booking amount | `validate_commission` |
| At least one event day is required | `validate_event_days` |
| Row {0}: End time must be after start time | `validate_event_days` |
| Row {0}: Event Date is required | `validate_event_days` |
| Row {0}: Expected Guests must be greater than 0 | `validate_event_days` |
| Row {0}: Expected guests ({1}) exceed hall capacity ({2}) | `validate_event_days` |
| Row {0}: Invalid time format | `validate_event_days` |
| Advance amount cannot exceed the grand total | `validate_payment` |

## Event bookings

Module `hoteli.hoteli.api.event_booking_api`.

| Message | Raised by |
|---|---|
| Commission amount must be greater than zero | `approve_commission` |
| Commission has already been paid | `approve_commission` |
| Event Booking not found | `approve_commission` |
| Failed to approve commission: {0} | `approve_commission` |
| Invalid booking name provided | `approve_commission` |
| Please select a commission agent (supplier) first | `approve_commission` |
| This booking does not have commission enabled | `approve_commission` |
| Booking is already cancelled | `cancel_event_booking` |
| Invalid booking name provided | `cancel_event_booking` |
| Booking name is required | `close_event` |
| Event Booking not found | `close_event` |
| Failed to close event: {0} | `close_event` |
| Stock issue failed: {0} | `close_event` |
| Actual guests must be greater than 0 | `complete_event_day` |
| Event Booking not found | `complete_event_day` |
| Event day not found | `complete_event_day` |
| Failed to complete event day: {0} | `complete_event_day` |
| Missing required parameters | `complete_event_day` |
| Only open, submitted bookings can be updated | `complete_event_day` |
| Event Booking must be submitted before creating invoice | `create_event_invoice` |
| Event Booking not found | `create_event_invoice` |
| Failed to create invoice: {0} | `create_event_invoice` |
| Invalid booking name provided | `create_event_invoice` |
| Nothing to invoice for this booking | `create_event_invoice` |
| Sales Invoice already exists: {0} | `create_event_invoice` |
| Booking name is required | `create_event_items_material_request` |
| Event Booking not found | `create_event_items_material_request` |
| Failed to create event items material request: {0} | `create_event_items_material_request` |
| Main store warehouse not configured in Hotel Settings | `create_event_items_material_request` |
| No event items found for material request | `create_event_items_material_request` |
| No valid event items for material request | `create_event_items_material_request` |
| Warehouse not configured for item group '{0}' in Hotel Settings | `create_event_items_material_request` |
| Booking name is required | `create_kitchen_material_request` |
| Event Booking not found | `create_kitchen_material_request` |
| Failed to create kitchen material request: {0} | `create_kitchen_material_request` |
| Kitchen warehouse not configured in Hotel Settings | `create_kitchen_material_request` |
| Event Booking not found | `get_commission_details` |
| Failed to fetch commission details | `get_commission_details` |
| Invalid booking name provided | `get_commission_details` |
| Event Booking not found | `get_event_booking` |
| Invalid booking name provided | `get_event_booking` |
| Invalid booking name provided | `submit_event_booking` |
| Only draft bookings can be submitted | `submit_event_booking` |
| Event Booking not found | `update_commission` |
| Failed to update commission: {0} | `update_commission` |
| Cannot modify a submitted booking. Please amend instead. | `update_event_booking` |
| Invalid booking name provided | `update_event_booking` |

## Front desk shifts

Module `hoteli.hoteli.api.front_desk_shift`.

| Message | Raised by |
|---|---|
| Closing ID is required | `download_shift_report_pdf` |
| Error generating report: {…} | `download_shift_report_pdf` |
| POS Closing Entry {…} not found | `download_shift_report_pdf` |

## Hotel Reservation controller methods

Module `hoteli.hoteli.doctype.hotel_reservation.hotel_reservation`.

| Message | Raised by |
|---|---|
| Guest {0} is blacklisted: {1} | `assert_guest_not_blacklisted` |
| Cannot cancel {0} reservation | `cancel_reservation_api` |
| Cannot check in more than 1 day before arrival date | `check_in` |
| Invoice creation failed, so the check-in was not completed. Fix the invoice problem and try again. | `check_in` |
| Only reservations with Check In Arrival status can be checked in | `check_in` |
| Select the rooms to check the guest into | `check_in` |
| Only checked-in guests can be checked out | `check_out` |
| Only draft reservations can be confirmed | `confirm_reservation` |
| Cannot mark as no show before arrival date | `mark_no_show` |
| Only reservations with Check In Arrival status can be marked as no show | `mark_no_show` |
| Arrival date cannot be in the past | `validate_dates` |
| Departure date must be after arrival date | `validate_dates` |
| Cannot change meal plan from '{…}' to '{…}' after check-in. Meal plan is locked once checked in. | `validate_meal_plan_changes` |
| Room type '{0}': Total guests ({1}) exceeds maximum occupancy ({2}) | `validate_room_occupancy` |
| Status can only change by confirming, checking in, checking out, cancelling or marking no show. | `validate_status_change` |

## Hotel Room controller methods

Module `hoteli.hoteli.doctype.hotel_room.hotel_room`.

| Message | Raised by |
|---|---|
| Room {…} has no available beds | `check_in_guest` |
| Room {…} is not available for check-in (Status: {…}) | `check_in_guest` |
| Room {…} is not occupied | `check_out_guest` |
| Maximum occupancy must be at least 1 | `validate_occupancy` |
| Room number {…} already exists | `validate_room_number` |

## Housekeeping Task controller methods

Module `hoteli.hoteli.doctype.housekeeping_task.housekeeping_task`.

| Message | Raised by |
|---|---|
| Task {0} is {1} and cannot be {2}. | `_assert_open` |
| Cannot complete task — mandatory checklist items still open: {0} | `complete_task` |
| This task is {0} and can no longer be edited. | `enforce_locked_status` |
| Checklist item {0} not found on task {1} | `toggle_checklist_item` |
| Hotel Room {0} does not exist | `validate_location` |
| Public Area is required when Location Type is Public Area | `validate_location` |
| Public Area {0} does not exist | `validate_location` |
| Room is required when Location Type is Room | `validate_location` |
| Only a Supervisor or Manager can verify housekeeping tasks. | `verify_task` |
| Only completed tasks can be verified | `verify_task` |
| You cannot verify a task that was assigned to you. Please ask a supervisor. | `verify_task` |

## Key cards

Module `hoteli.hoteli.api.key_card_api`.

| Message | Raised by |
|---|---|
| Cannot extend an invalidated card | `extend_card` |
| Error extending card: {0} | `extend_card` |
| Error extending reservation cards: {0} | `extend_reservation_cards` |
| Error handling room change: {0} | `handle_room_change` |
| Error invalidating reservation cards: {0} | `invalidate_reservation_cards` |
| Error invalidating room cards: {0} | `invalidate_room_cards` |
| Error issuing guest card: {0} | `issue_guest_card` |

## Kitchen and bar display, restaurant invoices

Module `hoteli.hoteli.api.restaurant_kitchen_api`.

| Message | Raised by |
|---|---|
| Cannot create invoice: POS Opening Entry {0} is {1} | `create_restaurant_invoice` |
| Failed to create restaurant invoice: {0} | `create_restaurant_invoice` |
| Invalid rate for item {0} | `create_restaurant_invoice` |
| Item {0} not found | `create_restaurant_invoice` |
| POS Opening Entry {0} does not exist | `create_restaurant_invoice` |

## POS Profile override

Module `hoteli.hoteli.overrides.pos_profile`.

| Message | Raised by |
|---|---|
| Cost Center is required for restaurant POS | `validate_restaurant_settings` |
| Default Kitchen Section '{0}' must be one of the active kitchen sections defined in the table below | `validate_restaurant_settings` |
| Income Account is required for restaurant POS | `validate_restaurant_settings` |

## POS integration

Module `hoteli.hoteli.api.pos_integration_api`.

| Message | Raised by |
|---|---|
| Order {0} not found | `get_order_payment_status` |

## Payment Reconciliation override

Module `hoteli.hoteli.overrides.payment_reconciliation`.

| Message | Raised by |
|---|---|
| No payments or invoices to allocate | `allocate_staff_payments` |

## Petty cash

Module `hoteli.hoteli.api.petty_cash_api`.

| Message | Raised by |
|---|---|
| No company found. Please create a company first. | `create_default_settings` |
| Amount must be greater than zero | `create_expense` |
| Error creating expense: {0} | `create_expense` |
| Expense template '{0}' not found | `create_expense` |
| Insufficient petty cash balance. Current balance: {0} | `create_expense` |
| No expense account configured for this template | `create_expense` |
| Not permitted to create journal entries | `create_expense` |
| Petty Cash Settings not configured | `create_expense` |
| Receipt reference is required | `create_expense` |
| Error creating journal entry: {0} | `create_journal_entry` |
| Not permitted to create journal entries | `create_journal_entry` |
| Bank account not configured in Petty Cash Settings | `create_replenishment_request` |
| Error creating replenishment request: {0} | `create_replenishment_request` |
| Not permitted to create replenishment requests | `create_replenishment_request` |
| Petty cash account not configured | `create_replenishment_request` |
| Requested amount must be greater than zero | `create_replenishment_request` |
| Not permitted | `get_petty_cash_dashboard` |
| Not permitted to view petty cash settings | `get_petty_cash_settings` |
| Not permitted | `get_petty_cash_transactions` |
| Error getting invoice details: {0} | `get_purchase_invoice_details` |
| Not permitted to view Purchase Invoice details | `get_purchase_invoice_details` |
| Purchase Invoice {0} not found | `get_purchase_invoice_details` |
| Not permitted | `get_recent_journal_entries` |
| Not permitted | `get_recent_payment_entries` |
| Not permitted | `get_replenishment_requests` |
| Error getting supplier details: {0} | `get_supplier_details` |
| Not permitted to view supplier details | `get_supplier_details` |
| Amount must be greater than zero | `pay_supplier_with_references` |
| Error creating Payment Entry: {0} | `pay_supplier_with_references` |
| Insufficient petty cash balance. Current balance: {0} | `pay_supplier_with_references` |
| Not permitted to create payment entries | `pay_supplier_with_references` |
| Petty Cash Settings not configured | `pay_supplier_with_references` |
| Supplier {0} not found | `pay_supplier_with_references` |
| Bank account not specified and no default configured | `replenish_petty_cash` |
| Error replenishing petty cash: {0} | `replenish_petty_cash` |
| No replenishment needed. Petty cash is at or above imprest level. | `replenish_petty_cash` |
| Not permitted to replenish petty cash. Requires Accounts Manager role. | `replenish_petty_cash` |
| Petty Cash Settings not configured | `replenish_petty_cash` |
| Error saving settings: {0} | `save_petty_cash_settings` |
| Not permitted to modify petty cash settings | `save_petty_cash_settings` |

## Reservations

Module `hoteli.hoteli.api.reservation_api`.

| Message | Raised by |
|---|---|
| Set the day check-in rate in Hotel Settings before checking in a day stay | `_apply_day_checkin_rate` |
| Room {0} does not exist | `_assert_rooms_ready` |
| Room {0} is dirty. Clean it or pick a ready room. | `_assert_rooms_ready` |
| Room {0} is {1} and cannot be assigned. | `_assert_rooms_ready` |
| Reservation name is required | `_get_reservation_for_write` |
| Room {0} is not assigned to this reservation | `_validate_room_change` |
| Room {0} is not available (Status: {1}) | `_validate_room_change` |
| Can only add guests to checked-in reservations. Current status: {0} | `add_guest_during_stay` |
| Cannot add {0} guest(s) on {1}. Room '{2}' allows maximum {3} total guests (already {4} for that day). | `add_guest_during_stay` |
| Charge date cannot be after the departure date {0} | `add_guest_during_stay` |
| Charge date cannot be in the past | `add_guest_during_stay` |
| Failed to add guest: {0} | `add_guest_during_stay` |
| Invalid room index: {0} | `add_guest_during_stay` |
| Please specify at least one additional adult or child | `add_guest_during_stay` |
| A cancellation reason is required | `bulk_cancel_reservations` |
| No reservations selected for cancellation | `bulk_cancel_reservations` |
| Can only change rooms for checked-in reservations. Current status: {0} | `change_room` |
| Error checking in guest: {…} | `check_in_guest` |
| Error checking out guest: {…} | `check_out_guest` |
| Error creating customer: {0} | `create_customer` |
| Error creating deposit invoice: {0} | `create_deposit_invoice` |
| Failed to create reservation. Please try again. | `create_reservation` |
| Guest '{0}' not found. Create guest first. | `create_reservation` |
| Guest is required for reservation | `create_reservation` |
| Could not create the sales invoice for this reservation. | `create_reservation_invoice` |
| Can only change rooms for checked-in reservations | `get_available_rooms_for_change` |
| Error getting invoice status: {…} | `get_invoice_status` |
| Reservation name/ID is required | `get_reservation_details` |
| Failed to get room info: {0} | `get_room_guest_info` |
| Room Type '{0}' not found | `get_room_type_bed_pricing` |
| There are no separate draft invoices to merge | `merge_reservation_invoices` |
| Corporate customer is required when guest type is Corporate | `update_guest_type` |
| Reservation name is required | `update_guest_type` |
| check_in_type must be 'Individual' or 'Corporate' | `update_guest_type` |

## Reservations, billing, reports and dashboards (public_api)

Module `hoteli.hoteli.api.public_api`.

| Message | Raised by |
|---|---|
| Failed to create stock entry: {…} | `create_stock_entry` |
| Stock entry data is required | `create_stock_entry` |
| Error getting event analytics data: {0} | `get_event_analytics_data` |
| Error getting guest analytics data: {0} | `get_guest_analytics_data` |
| Error getting kitchen analytics data: {0} | `get_kitchen_analytics_data` |
| Error getting KPI data: {0} | `get_kpi_data` |
| Error getting restaurant analytics data: {0} | `get_restaurant_analytics_data` |
| Error getting revenue report data: {0} | `get_revenue_report_data` |
| Purpose parameter is required | `get_stock_entries_by_purpose` |
| Settings data is required | `save_cleaning_supplies_settings` |

## Restaurant POS

Module `hoteli.hoteli.api.restaurant_pos_api`.

| Message | Raised by |
|---|---|
| Cannot create invoice: POS Opening Entry {0} is {1} | `create_restaurant_invoice` |
| Item {…} not found | `create_restaurant_invoice` |
| POS Opening Entry {0} does not exist | `create_restaurant_invoice` |
| Failed to load restaurant POS config: {…} | `get_restaurant_pos_config` |
| POS Profile is required | `get_restaurant_pos_config` |
| POS profile is not restaurant-enabled. Restaurant POS requires a restaurant-enabled POS profile. | `get_restaurant_pos_config` |

## Restaurant Settings controller methods

Module `hoteli.hoteli.doctype.restaurant_settings.restaurant_settings`.

| Message | Raised by |
|---|---|
| Failed to save settings: {0} | `save_restaurant_settings` |
| Insufficient permissions to update BOM costs | `update_bom_costs` |
| {0} must belong to company {1} | `validate_account` |
| Duplicate kitchen section: {0} | `validate_kitchen_sections` |
| Kitchen sections are required when KDS is enabled | `validate_kitchen_sections` |
| KDS refresh interval cannot exceed 300 seconds (5 minutes) | `validate_refresh_interval` |
| KDS refresh interval must be at least 5 seconds | `validate_refresh_interval` |

## Restaurant settings and access

Module `hoteli.api.restaurant_settings`.

| Message | Raised by |
|---|---|
| Failed to get user accessible sections: {0} | `get_user_accessible_sections` |

## Restaurant tables and waiters

Module `hoteli.hoteli.api.restaurant_core_api`.

| Message | Raised by |
|---|---|
| Failed to update table status: {0} | `update_table_status` |

## Server-side printing

Module `hoteli.hoteli.api.print_format`.

| Message | Raised by |
|---|---|
| PDF generation failed | `print_by_server` |
| Printing failed | `print_by_server` |
| You need to install pycups to use this feature! | `print_by_server` |

## Staff Account Transaction controller methods

Module `hoteli.hoteli.doctype.staff_account_transaction.staff_account_transaction`.

| Message | Raised by |
|---|---|
| Cannot cancel transaction linked to Additional Salary {0}. Cancel the Additional Salary first. | `before_cancel` |

## Staff accounts

Module `hoteli.hoteli.api.staff_account_api`.

| Message | Raised by |
|---|---|
| No transactions selected | `bulk_convert_to_salary_deductions` |
| Invoice has no amount to charge | `charge_invoice_to_staff_account` |
| Sales Invoice and Employee are required | `charge_invoice_to_staff_account` |
| Sales Invoice {0} not found | `charge_invoice_to_staff_account` |
| Amount must be greater than zero | `charge_to_staff_account` |
| Employee is required | `charge_to_staff_account` |
| Employee {0} is not active | `charge_to_staff_account` |
| &lt;b&gt;Staff Charges Account Not Found&lt;/b&gt;&lt;br&gt;&lt;br&gt; 		The "Staff Charges" account does not exist for company &lt;b&gt;{0}&lt;/b&gt;.&lt;br&gt;&lt;br&gt; 		Please create this account in your Chart of Accounts:&lt;br&gt; 		&lt;ol&gt; 			&lt;li&gt;Go to &lt;b&gt;Chart of Accounts&lt;/b&gt;&lt;/li&gt; 			&lt;li&gt;Navigate to &lt;b&gt;Assets &gt; Current Assets &gt; Loans and Advances&lt;/b&gt; (or similar)&lt;/li&gt; 			&lt;li&gt;Create a new account named &lt;b&gt;"Staff Charges"&lt;/b&gt;&lt;/li&gt; 			&lt;li&gt;Set Account Type to &lt;b&gt;"Receivable"&lt;/b&gt; or leave empty&lt;/li&gt; 		&lt;/ol&gt; | `get_staff_payment_account` |
| Only charge transactions can be settled | `settle_staff_charge_manual` |
| Transaction is already settled | `settle_staff_charge_manual` |
| Additional Salary record already exists for this transaction | `settle_staff_charge_via_salary` |
| Only charge transactions can be added to salary deduction | `settle_staff_charge_via_salary` |
| Salary Component '{0}' not found. Please create it first. | `settle_staff_charge_via_salary` |
| Transaction is already settled | `settle_staff_charge_via_salary` |

## Supplier Statement Report

Module `hoteli.hoteli.report.supplier_statement_report.supplier_statement_report`.

| Message | Raised by |
|---|---|
| Default payable account not set for company {0} | `execute` |
| Please set filter: {0} | `execute` |
| Default payable account not set for company {0} | `get_all_suppliers_aging_summary` |

## hoteli.hoteli.api.api_utils

Module `hoteli.hoteli.api.api_utils`.

| Message | Raised by |
|---|---|
| M-Pesa payments require the frappe_mpsa_payments app to be installed | `require_mpesa_app` |

## hoteli.hoteli.doc_events.pos_closing_entry

Module `hoteli.hoteli.doc_events.pos_closing_entry`.

| Message | Raised by |
|---|---|
| POS Closing Entry {0} already exists for this shift. | `validate_single_closing` |

## hoteli.hoteli.doc_events.pos_opening_entry

Module `hoteli.hoteli.doc_events.pos_opening_entry`.

| Message | Raised by |
|---|---|
| Cannot cancel opening entry. Sales transactions exist for this session. | `handle_cancel` |
| Opening balances are required | `validate_opening_balances` |
| Previous POS session is still open. Please close it first. | `validate_previous_session` |

## hoteli.hoteli.doctype.advance_refund_approval.advance_refund_approval

Module `hoteli.hoteli.doctype.advance_refund_approval.advance_refund_approval`.

| Message | Raised by |
|---|---|
| A new refund request must be Pending | `enforce_maker_checker` |
| A {0} refund can no longer be changed | `enforce_maker_checker` |
| The requester cannot approve or reject their own refund request | `enforce_maker_checker` |
| Failed to execute refund: {…} | `execute_refund` |
| No cash account found for company {…} | `process_cash_refund` |
| Customer Advances account not found for company {…} | `process_customer_credit` |
| Customer Advances and customer receivable accounts must differ for company {0} | `process_customer_credit` |
| Refund amount cannot exceed total advance amount of {…} | `validate_refund_amount` |
| Refund amount cannot exceed total booking amount of {…} | `validate_refund_amount` |

## hoteli.hoteli.doctype.banquet_hall.banquet_hall

Module `hoteli.hoteli.doctype.banquet_hall.banquet_hall`.

| Message | Raised by |
|---|---|
| Invalid time format provided | `get_available_halls` |
| Capacity must be greater than 0 | `validate_capacity` |
| Invalid capacity value. Please enter a valid number | `validate_capacity` |
| Closing time must be after opening time for {0} | `validate_operating_hours` |
| Base hourly rate must be greater than 0 | `validate_pricing` |
| Invalid base hourly rate. Please enter a valid number | `validate_pricing` |
| Invalid minimum booking hours. Please enter a valid number | `validate_pricing` |
| Minimum booking hours must be greater than 0 | `validate_pricing` |

## hoteli.hoteli.doctype.chef_settings.chef_settings

Module `hoteli.hoteli.doctype.chef_settings.chef_settings`.

| Message | Raised by |
|---|---|
| Default Batch Size must be at least 1 | `validate` |
| Kitchen Warehouse and Main Store Warehouse should be different | `validate` |
| Low Stock Threshold cannot be negative | `validate` |

## hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies

Module `hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies`.

| Message | Raised by |
|---|---|
| Error creating Material Request: {…} | `create_material_request` |
| Error creating Stock Entry Issue: {…} | `create_stock_entry_issue` |
| Stock Entry Transfer is required before creating Material Issue | `create_stock_entry_issue` |
| Error creating Stock Entry Transfer: {…} | `create_stock_entry_transfer` |
| Material Request is required to create Stock Entry | `create_stock_entry_transfer` |

## hoteli.hoteli.doctype.hotel_guest.hotel_guest

Module `hoteli.hoteli.doctype.hotel_guest.hotel_guest`.

| Message | Raised by |
|---|---|
| Email is required | `validate_required_fields` |
| First Name is required | `validate_required_fields` |
| Guest Name is required | `validate_required_fields` |
| Invalid email address format | `validate_required_fields` |
| Last Name is required | `validate_required_fields` |
| Passport Image is required | `validate_required_fields` |
| Passport Number is required | `validate_required_fields` |
| Phone is required | `validate_required_fields` |
| Email {…} already exists for another guest | `validate_unique_fields` |
| Passport number {…} already exists for another guest | `validate_unique_fields` |
| Phone number {…} already exists for another guest | `validate_unique_fields` |

## hoteli.hoteli.doctype.housekeeping_checklist_template.housekeeping_checklist_template

Module `hoteli.hoteli.doctype.housekeeping_checklist_template.housekeeping_checklist_template`.

| Message | Raised by |
|---|---|
| Another default template ({0}) already exists for {1} / {2}. Unset it before making this one the default. | `_enforce_single_default` |

## hoteli.hoteli.doctype.housekeeping_settings.housekeeping_settings

Module `hoteli.hoteli.doctype.housekeeping_settings.housekeeping_settings`.

| Message | Raised by |
|---|---|
| Invalid time format for Daily Task Creation Time. Use HH:MM format. | `validate_time_format` |

## hoteli.hoteli.doctype.key_card.key_card

Module `hoteli.hoteli.doctype.key_card.key_card`.

| Message | Raised by |
|---|---|
| End date must be after begin date | `validate_dates` |

## hoteli.hoteli.doctype.kitchen_bar_order.kitchen_bar_order

Module `hoteli.hoteli.doctype.kitchen_bar_order.kitchen_bar_order`.

| Message | Raised by |
|---|---|
| Kitchen Bar Order must have at least one item | `validate` |

## hoteli.hoteli.doctype.maintenance_task.maintenance_task

Module `hoteli.hoteli.doctype.maintenance_task.maintenance_task`.

| Message | Raised by |
|---|---|
| Please specify a Room, Public Area, or Location Description | `validate_location` |

## hoteli.hoteli.doctype.petty_cash_replenishment_request.petty_cash_replenishment_request

Module `hoteli.hoteli.doctype.petty_cash_replenishment_request.petty_cash_replenishment_request`.

| Message | Raised by |
|---|---|
| Current petty cash balance is sufficient. No replenishment needed. | `validate_requested_amount` |

## hoteli.hoteli.doctype.petty_cash_settings.petty_cash_settings

Module `hoteli.hoteli.doctype.petty_cash_settings.petty_cash_settings`.

| Message | Raised by |
|---|---|
| Bank Account must belong to {0} | `validate_accounts` |
| Default Expense Account must belong to {0} | `validate_accounts` |
| Petty Cash Account must belong to {0} | `validate_accounts` |

## hoteli.hoteli.doctype.reservation_room.reservation_room

Module `hoteli.hoteli.doctype.reservation_room.reservation_room`.

| Message | Raised by |
|---|---|
| Quantity must be greater than 0 | `validate_quantity` |
| Rate must be greater than 0 | `validate_rate` |
| Room Type is required | `validate_room_type` |
| Room Type {…} does not exist | `validate_room_type` |

## hoteli.hoteli.doctype.restaurant_settings_petty_cash_template.restaurant_settings_petty_cash_template

Module `hoteli.hoteli.doctype.restaurant_settings_petty_cash_template.restaurant_settings_petty_cash_template`.

| Message | Raised by |
|---|---|
| Only one default template allowed per purpose: {0} | `validate` |

## hoteli.hoteli.doctype.restaurant_table.restaurant_table

Module `hoteli.hoteli.doctype.restaurant_table.restaurant_table`.

| Message | Raised by |
|---|---|
| Table {0} is not occupied | `free_table` |
| Cannot mark occupied table available. Please use free_table() instead. | `mark_available` |
| Cannot mark table {0} for cleaning - table in {1} status | `mark_cleaning` |
| Cannot mark occupied table {0} out of service. Please free the table first. | `mark_out_of_service` |
| Table {0} is not available for occupation | `occupy_table` |
| Table {0} is not available for reservation | `reserve_table` |
| Table capacity cannot exceed 50 guests | `validate_capacity` |
| Table capacity must be greater than 0 | `validate_capacity` |
| Reservation time cannot be in the past | `validate_reservation` |
| Reservation time is required when table is reserved | `validate_reservation` |
| Reserved by is required when table is reserved | `validate_reservation` |
| Occupied table must have a current order | `validate_status_change` |

## hoteli.hoteli.doctype.room_rate_plan.room_rate_plan

Module `hoteli.hoteli.doctype.room_rate_plan.room_rate_plan`.

| Message | Raised by |
|---|---|
| Valid From date must be before Valid To date | `validate_dates` |
| Room Only Rate must be greater than 0 | `validate_rates` |
| {…} cannot be negative | `validate_rates` |

## hoteli.hoteli.doctype.room_type.room_type

Module `hoteli.hoteli.doctype.room_type.room_type`.

| Message | Raised by |
|---|---|
| {…} cannot be negative | `validate_rates` |
| Room type '{…}' already exists | `validate_room_type_name` |

## hoteli.hoteli.doctype.table_reservation.table_reservation

Module `hoteli.hoteli.doctype.table_reservation.table_reservation`.

| Message | Raised by |
|---|---|
| Party size ({…}) exceeds table capacity ({…}) | `validate_party_size` |
| Cannot create reservation in the past | `validate_reservation_time` |
| Table {…} is already reserved for {…} at {…} | `validate_table_availability` |

## hoteli.hoteli.doctype.user_warehouse_assignment.user_warehouse_assignment

Module `hoteli.hoteli.doctype.user_warehouse_assignment.user_warehouse_assignment`.

| Message | Raised by |
|---|---|
| User {…} already has an active warehouse assignment. Please disable the existing assignment first. | `validate` |

## hoteli.hoteli.doctype.waiter_secret_key.waiter_secret_key

Module `hoteli.hoteli.doctype.waiter_secret_key.waiter_secret_key`.

| Message | Raised by |
|---|---|
| This secret key is already used by another waiter | `validate` |
| Waiter name '{0}' already exists | `validate` |

## hoteli.hoteli.events.sales_invoice

Module `hoteli.hoteli.events.sales_invoice`.

| Message | Raised by |
|---|---|
| This invoice has been merged into another invoice and cannot be submitted. | `validate_merged_invoice` |

## hoteli.hoteli.overrides.pos_opening_entry

Module `hoteli.hoteli.overrides.pos_opening_entry`.

| Message | Raised by |
|---|---|
| Cannot cancel opening entry. Sales transactions exist for this session. | `on_cancel` |

## hoteli.hoteli.overrides.sales_invoice

Module `hoteli.hoteli.overrides.sales_invoice`.

| Message | Raised by |
|---|---|
| Invalid table selected: {0} | `validate_restaurant_order` |
| Table is required for dine-in orders | `validate_restaurant_order` |
| Invalid table selected: {0} | `validate_table_availability` |
| Table {0} is already occupied. Please free the table first or add items to existing order. | `validate_table_availability` |

## hoteli.hoteli.report.daily_revenue_report.daily_revenue_report

Module `hoteli.hoteli.report.daily_revenue_report.daily_revenue_report`.

| Message | Raised by |
|---|---|
| From Date cannot be after To Date | `validate_filters` |
| Please set filter: {0} | `validate_filters` |

## hoteli.hoteli.report.occupancy_report.occupancy_report

Module `hoteli.hoteli.report.occupancy_report.occupancy_report`.

| Message | Raised by |
|---|---|
| From Date cannot be after To Date | `execute` |
| Please set From Date and To Date | `execute` |

## hoteli.hoteli.report.repack_yield_report.repack_yield_report

Module `hoteli.hoteli.report.repack_yield_report.repack_yield_report`.

| Message | Raised by |
|---|---|
| From Date and To Date are required | `_validate` |
| From Date must be on or before To Date | `_validate` |

## hoteli.hoteli.utils.permissions

Module `hoteli.hoteli.utils.permissions`.

| Message | Raised by |
|---|---|
| Login required | `require_roles` |
| You need one of these roles to do this: {0} | `require_roles` |

## hoteli.hoteli.utils.reservation_billing

Module `hoteli.hoteli.utils.reservation_billing`.

| Message | Raised by |
|---|---|
| Default currency not set in system | `create_advance_payment` |
| No account configured for payment mode {0} | `create_advance_payment` |
| Guest is required to create sales invoice | `create_sales_invoice` |
| Room Type '{0}' not found | `create_sales_invoice` |
| No income account is configured for company {0} | `get_default_income_account` |
| Failed to auto-create primary invoice for checkout | `validate_invoices_for_checkout` |
| Failed to retrieve reservation invoices | `validate_invoices_for_checkout` |
| Invoice {0} has outstanding amount of {1}. Please process payment before checkout. | `validate_invoices_for_checkout` |
| Invoice {0} must be submitted before checkout (only corporate invoices can remain draft) | `validate_invoices_for_checkout` |
| Invoice {0} not found. Please check the invoice reference. | `validate_invoices_for_checkout` |
| No invoices found for reservation even after auto-creation | `validate_invoices_for_checkout` |

## hoteli.hoteli.utils.shift

Module `hoteli.hoteli.utils.shift`.

| Message | Raised by |
|---|---|
| An active front desk shift is required to {0} guests. Please open a shift first. | `assert_open_shift` |
