---
title: API reference
order: 30
---

Every server function that the Hotel web app, the Desk client scripts and external clients can call over HTTP. All of them are decorated with `@frappe.whitelist()`; none is declared with `allow_guest`, so every call needs a logged-in session or API token. Call them with `POST /api/method/<dotted path>` (the Hotel app uses the frappe-ui `call` helper, which does the same). Arguments are passed as form or JSON parameters. Responses are wrapped by Frappe in `{"message": ...}`. Errors raised with `frappe.throw` come back as HTTP 417 with the text in `_server_messages`; a missing role raises `frappe.PermissionError` (HTTP 403).

This page lists 330 endpoints in 47 modules, generated from the source of this release. The **Role gate** column shows the roles named in a `require_roles(...)` call inside the function (System Manager and Administrator always pass); an empty value means the function has no `require_roles` call; read its body for `frappe.has_permission` or `frappe.only_for` checks before exposing it to other users. The **Used by** column lists the Hotel web app pages or components that reference the endpoint by its full dotted path; `-` means no static reference in the web app (it is called from Desk, from other server code or by integrations). Some function names are descriptive only: read the function before building on it.

Role groups used by `require_roles` (from `hoteli/hoteli/utils/permissions.py`):

| Group | Roles |
|---|---|
| `FRONT_DESK` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager |
| `MANAGERS` | Hotel Manager, Accounts Manager, Restaurant Manager |
| `FINANCE` | Accounts Manager, Accounts User, Hotel Manager |
| `INVENTORY` | Stock Manager, Stock User, Purchase Manager, Hotel Manager |
| `RESTAURANT` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager |
| `HOUSEKEEPING` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff |

## Additional charges

Module `hoteli.hoteli.api.additional_charges_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_laundry_items` | none |  | Get all items in the Laundry item group with their prices. | - |
| `get_service_items` | none |  | Get all items in the Services item group with their prices. | - |
| `add_additional_charges` | `reservation_name`, `charges` |  | Add additional charges (laundry/services) to a reservation. | - |
| `get_additional_charges` | `reservation_name` |  | Get all additional charges for a reservation. | `pages/reservations/Detail.vue` |
| `remove_additional_charge` | `reservation_name`, `charge_name` |  | Remove an uninvoiced additional charge from a reservation. | `pages/reservations/Detail.vue` |
| `create_additional_charges_invoice` | `reservation_name`, `charge_names` |  | Create a Sales Invoice for additional charges on a reservation. | - |

## Advance payments

Module `hoteli.hoteli.api.advance_payment_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `process_advance_payment` | `reservation_name`, `payment_data` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Accounts User | Process advance payment for hotel reservation | `components/ui/AdvancePaymentDialog.vue`, `desk:hotel_reservation.js` |
| `get_advance_payment_summary` | `reservation_name` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Accounts User | Get advance payment summary for reservation | `desk:advance_refund_approval.js`, `desk:hotel_reservation.js`, `pages/reservations/Detail.vue` |
| `print_advance_payment_receipt` | `payment_entry_name`, `print_format` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Accounts User | Generate HTML receipt for printing | `desk:hotel_reservation.js`, `pages/reservations/Detail.vue` |

## Banquet halls

Module `hoteli.hoteli.api.banquet_hall_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_banquet_hall_list` | none |  | Get list of banquet halls with proper permissions | `pages/banquet-halls/List.vue`, `pages/event-bookings/Form.vue`, `pages/event-bookings/List.vue` |
| `get_banquet_hall` | `name` |  | Get a single banquet hall with all details | `pages/banquet-halls/Detail.vue`, `pages/banquet-halls/Form.vue` |
| `get_banquet_hall_stats` | none |  | Get statistics for banquet halls | `pages/banquet-halls/List.vue` |
| `create_banquet_hall` | `hall_data` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Create a new banquet hall | `pages/banquet-halls/Form.vue` |
| `update_banquet_hall` | `name`, `hall_data` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Update an existing banquet hall | `pages/banquet-halls/Form.vue` |
| `toggle_hall_status` | `name` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Toggle the active status of a banquet hall | `pages/banquet-halls/Detail.vue`, `pages/banquet-halls/List.vue` |
| `get_hall_availability_calendar` | `hall_name`, `start_date`, `end_date` |  | Get availability calendar for a specific hall | `pages/banquet-halls/Detail.vue` |

## Chef dashboard, production and kitchen stock

Module `hoteli.hoteli.api.chef_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_chef_settings` | none |  | Get Chef Settings or create default if not exists | `pages/chef/List.vue` |
| `save_chef_settings` | `settings_data` |  | Save Chef Settings | `components/chef/SettingsTab.vue` |
| `get_chef_dashboard_stats` | none |  | Get comprehensive dashboard statistics for chef | `components/chef/DashboardTab.vue`, `pages/chef/List.vue` |
| `get_stock_balances` | `warehouse` |  | Get stock balances for kitchen and main store warehouses | `components/chef/MaterialRequestTab.vue`, `components/chef/StockBalancesTab.vue` |
| `get_warehouse_items` | `warehouse`, `search` |  | Get items available in a warehouse for stock issue | `components/chef/StockIssueTab.vue` |
| `get_bom_items` | `search` |  | Get all active BOM items for meal planning | `components/chef/DailyMealPrepTab.vue` |
| `get_upcoming_events_for_meals` | `days` |  | Get upcoming events that need meal planning | `components/chef/EventMealPlanningTab.vue` |
| `get_breakfast_guests_today` | none |  | Get guests with breakfast meal plans for today's breakfast. | `components/chef/BreakfastPlanningTab.vue` |
| `get_kitchen_shift_assignments` | `date`, `shift_type` |  | Get shift assignments for kitchen department staff | `components/chef/KitchenStaffTab.vue` |
| `confirm_staff_attendance` | `employee`, `status`, `attendance_date`, `shift`, `leave_type` |  | Confirm/mark staff attendance | `components/chef/KitchenStaffTab.vue` |
| `get_low_stock_items` | none |  | Get items below low stock threshold in kitchen warehouse | `components/chef/MaterialRequestTab.vue` |
| `create_chef_material_request` | `items`, `from_warehouse`, `to_warehouse`, `remarks`, `reference` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Create Material Request for kitchen restocking | `components/chef/EventMealPlanningTab.vue`, `components/chef/MaterialRequestTab.vue` |
| `issue_stock_items` | `items`, `from_warehouse`, `purpose`, `remarks` |  | Issue multiple stock items in a single Stock Entry (Material Issue) | `components/chef/StockIssueTab.vue` |
| `get_item_stock_qty` | `item_code`, `warehouse` |  | Get real-time stock quantity and valuation rate for an item in warehouse | `components/chef/StockIssueTab.vue` |
| `get_daily_prep_bom_items` | none |  | Get BOM items marked for daily preparation | `components/chef/DailyMealPrepTab.vue` |
| `get_work_orders_by_reference` | `reference` |  | Get Work Orders by custom_kitchen_reference | `components/chef/DailyMealPrepTab.vue` |
| `get_all_production_history` | `days`, `reference_type`, `status`, `limit` |  | Get all production history (Work Orders) with optional filtering | `components/chef/ProductionHistoryTab.vue` |
| `get_event_production_costs` | `event_id`, `reference` |  | Get production costs for an event by aggregating Stock Entry values | `pages/event-bookings/Detail.vue` |
| `produce_and_complete_meals` | `items`, `reference`, `wip_warehouse`, `fg_warehouse`, `source_warehouse` |  | Produce and complete meals in one step - creates Work Orders with all Stock Entries | `components/chef/DailyMealPrepTab.vue` |
| `get_raw_materials_with_valuation` | none |  | Get raw materials with actual valuation from Bin (not Item Master) | `components/chef/BreakfastPlanningTab.vue`, `components/chef/EventMealPlanningTab.vue` |

## Cleaning supplies

Module `hoteli.hoteli.doctype.cleaning_supplies.cleaning_supplies_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_cleaning_supplies` | `filters`, `limit_start`, `limit_page_length` |  | Get cleaning supplies with filters | `data/cleaningSupplies.js` |
| `create_cleaning_supplies_request` | `data` |  | Create a new cleaning supplies request | `data/cleaningSupplies.js` |
| `update_cleaning_supplies_status` | `name`, `status`, `remarks` |  | Update cleaning supplies status | `data/cleaningSupplies.js` |
| `get_common_cleaning_items` | none |  | Get commonly requested cleaning items | `data/cleaningSupplies.js` |
| `get_warehouse_options` | none |  | Get warehouse options for dropdown | `data/cleaningSupplies.js` |
| `get_user_options` | none | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Stock Manager, Stock User, Purchase Manager | Get user options for dropdown | `data/cleaningSupplies.js` |
| `get_department_options` | none |  | Get department options for dropdown | `data/cleaningSupplies.js` |
| `get_company_options` | none |  | Get company options for dropdown | `components/ui/MaterialRequestFormDialog.vue`, `components/ui/StockIssueFormDialog.vue`, `components/ui/StockTransferFormDialog.vue` (+1) |
| `get_default_company` | none |  | Get user's default company | `data/cleaningSupplies.js` |
| `update_cleaning_supplies_request` | `name`, `data` |  | Update an existing cleaning supplies request | `data/cleaningSupplies.js` |
| `delete_cleaning_supplies_request` | `name` |  | Delete a cleaning supplies request | `data/cleaningSupplies.js` |
| `create_material_request_from_cleaning_supplies` | `name` |  | Create Material Request from Cleaning Supplies | `data/cleaningSupplies.js` |
| `create_stock_entry_transfer_from_cleaning_supplies` | `name` |  | Create Stock Entry Transfer from Cleaning Supplies | `data/cleaningSupplies.js` |
| `create_stock_entry_issue_from_cleaning_supplies` | `name` |  | Create Stock Entry Issue from Cleaning Supplies | `data/cleaningSupplies.js` |
| `submit_stock_entry` | `stock_entry_name` |  | Submit Stock Entry | `data/cleaningSupplies.js` |
| `get_cleaning_supplies_workflow_status` | `name` |  | Get workflow status for cleaning supplies | `data/cleaningSupplies.js` |
| `get_warehouse_balance` | `warehouse`, `item_code` |  | Get warehouse balance for an item | `data/cleaningSupplies.js` |

## Customer Statement Report

Module `hoteli.hoteli.report.customer_statement_report.customer_statement_report`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_all_customers_aging_summary` | `company`, `to_date` |  | Get aging summary for all customers with outstanding balances | - |

## Daily Operations Report

Module `hoteli.hoteli.api.daily_report`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `generate_daily_report` | `report_date` |  | Generate (or regenerate) the Daily Operations Report for the given date. | `pages/reports/DailyOperations.vue` |
| `get_daily_report` | `report_date` |  | Retrieve an existing Daily Operations Report. | `pages/reports/DailyOperations.vue` |
| `send_report_email` | `report_date` |  | Send the Daily Operations Report for the given date via email. | `pages/reports/DailyOperations.vue` |
| `get_breakfast_stock_entries` | `report_date` |  | Get breakfast-related stock entries (Material Issues) for a given date. | `pages/reports/DailyOperations.vue` |
| `get_purchases_stock_summary` | `report_date` |  | Get purchases and stock activity for a given date. | `pages/reports/DailyOperations.vue` |
| `get_kitchen_orders` | `report_date` |  | Get detailed kitchen and bar orders for a given date. | `pages/reports/DailyOperations.vue` |

## Dashboard and navigation counts

Module `hoteli.hoteli.api.dashboard`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_dashboard_stats` | none |  | Get comprehensive hotel dashboard statistics | `data/dashboard.js` |
| `get_nav_counts` | none |  | Action-needed counts for sidebar badges; a count is None when the user cannot read its doctype. | `components/Sidebar.vue` |

## Day board (rack)

Module `hoteli.hoteli.api.rack_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_day_board` | none |  | Rooms with their live state, KPIs, today's arrivals and overdue arrivals (no-show candidates). | `pages/reservations/List.vue`, `pages/rooms/DayView.vue` |

## Employees

Module `hoteli.hoteli.api.employee_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_employee` | `employee_id` |  | Get single employee by ID | - |
| `create_employee` | `employee_data` |  | Create a new employee | `components/staff-management/EmployeeForm.vue` |
| `update_employee` | `employee_id`, `employee_data` |  | Update an existing employee | `components/staff-management/EmployeeForm.vue` |

## Event Booking controller methods

Module `hoteli.hoteli.doctype.event_booking.event_booking`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `create_commission_payment` | `booking_name`, `payment_account`, `amount`, `payment_date` | Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User | Create payment entry for commission | `pages/event-bookings/Detail.vue` |
| `create_invoice_payment` | `booking_name`, `payment_account`, `amount`, `payment_date`, `mode_of_payment`, `reference_no`, `mpesa_payments` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User | Create payment entry for invoice | `pages/event-bookings/Detail.vue` |

## Event bookings

Module `hoteli.hoteli.api.event_booking_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_event_booking_list` | `filters` |  | Get list of event bookings with proper permissions | `pages/event-bookings/List.vue` |
| `get_event_booking` | `name` |  | Get a single event booking with all details | `pages/event-bookings/Detail.vue`, `pages/event-bookings/Form.vue` |
| `get_event_booking_stats` | none |  | Get statistics for event bookings using event_days child table for dates | `pages/event-bookings/List.vue` |
| `submit_event_booking` | `name` |  | Submit an event booking | `pages/event-bookings/Detail.vue` |
| `cancel_event_booking` | none |  | Cancel an event booking with enhanced options | `pages/event-bookings/Detail.vue` |
| `get_commission_details` | `booking_name` |  | Get commission details for an event booking | `pages/event-bookings/Detail.vue` |
| `update_commission` | `booking_name`, `commission_data` | Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User | Update commission details for an event booking | `pages/event-bookings/Detail.vue` |
| `approve_commission` | `booking_name` | Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User | Approve commission for payment | `pages/event-bookings/Detail.vue` |
| `get_suppliers_for_commission` | none |  | Get list of suppliers for commission agent selection | `pages/event-bookings/Detail.vue`, `pages/event-bookings/Form.vue` |
| `get_payment_modes` | none |  | Get list of payment modes | `pages/event-bookings/Detail.vue` |
| `get_bank_accounts` | none |  | Get list of bank/cash accounts for payment | `pages/event-bookings/Detail.vue` |
| `create_event_invoice` | `booking_name`, `sign_with_kra`, `customer_tax_id` |  | Create Sales Invoice for an Event Booking | `pages/event-bookings/Detail.vue` |
| `save_event_booking` | `name`, `data` |  | Unified save function for creating and updating event bookings | `pages/event-bookings/Form.vue` |
| `get_stock_items_for_event` | none |  | Get stock items that can be added to event items (filtered by configured item groups) | `pages/event-bookings/Detail.vue`, `pages/event-bookings/Form.vue` |
| `complete_event_day` | `booking_name`, `day_name`, `actual_guests` |  | Mark a specific event day as completed with actual guest count | `pages/event-bookings/Detail.vue` |
| `add_event_items` | `booking_name`, `items`, `event_day` |  | Add items to event booking, accumulating quantities for duplicate items. | `components/chef/EventMealPlanningTab.vue` |
| `update_event_items` | `booking_name`, `items` |  | Full sync of event items for a booking (used by detail page). | `pages/event-bookings/Detail.vue` |
| `create_event_day_stock_issue` | `booking_name`, `day_number` |  | Create a Material Issue (Stock Entry) for items belonging to a specific event day. | `pages/event-bookings/Detail.vue` |
| `get_event_cost_tracking` | `booking_name` |  | Get cost tracking information for an event booking | `components/chef/EventCostTracker.vue` |
| `close_event` | `booking_name`, `submit_invoice` |  | Close an event booking and automatically create stock issue for event items | `pages/event-bookings/Detail.vue` |
| `create_kitchen_material_request` | `booking_name` |  | Create Material Request for kitchen/BOM items | `pages/event-bookings/Detail.vue` |
| `create_event_items_material_request` | `booking_name` |  | Create Material Request for event items (non-BOM) | `pages/event-bookings/Detail.vue` |

## Front desk shifts

Module `hoteli.hoteli.api.front_desk_shift`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_active_shift` | none |  | Get the current user's active POS Opening Entry (shift) | `stores/frontDeskShift.js` |
| `open_shift` | `balance_details`, `pos_profile`, `company`, `shift_supervisor` |  | Open a new shift by creating a POS Opening Entry | `stores/frontDeskShift.js` |
| `close_shift` | `opening_entry`, `payment_details`, `handover_notes` |  | Close a shift by creating a POS Closing Entry and handover notes | `stores/frontDeskShift.js` |
| `get_shift_summary` | `shift_id` |  | Get summary statistics for a shift | `stores/frontDeskShift.js` |
| `get_reservations_financials` | `reservation_ids` |  | Whitelisted wrapper around _get_reservations_financials_map for the UI. | `utils/shiftReportPrint.js` |
| `get_current_shift_details` | `shift_id`, `limit` |  | Get detailed reservation data for the current active shift. | `stores/frontDeskShift.js` |
| `get_shift_history` | `limit`, `status` |  | Get shift history (POS Opening Entries) | `stores/frontDeskShift.js` |
| `get_pending_handover_notes` | none |  | Get unacknowledged handover notes | `stores/frontDeskShift.js` |
| `acknowledge_handover_note` | `note_id` |  | Acknowledge a handover note | `stores/frontDeskShift.js` |
| `get_payment_modes` | `pos_profile` |  | Get payment modes from POS Profile with account balances | `stores/frontDeskShift.js` |
| `get_pos_profiles` | `company` |  | Get available POS Profiles for front desk shifts (excluding restaurant profiles) | `stores/frontDeskShift.js` |
| `get_shift_report` | `closing_id` |  | Get shift closing report with caching | `stores/frontDeskShift.js` |
| `get_active_shift_preview_report` | `shift_id` |  | Generate preview report for an active shift by creating a temporary draft POS Closing Entry | `stores/frontDeskShift.js` |
| `get_shift_transactions_for_print` | `shift_id` |  | Shift check-ins, check-outs and collections shaped for the 'Front Desk Shift Report' print format. | - |
| `get_shift_payment_mode_summary` | `shift_name` |  | Get payment mode summary for a front desk shift from Payment Entry transactions. | `components/shifts/CloseShiftForm.vue`, `components/shifts/ShiftDetail.vue` |
| `get_previous_shift_handover_data` | `limit` |  | Get comprehensive handover data from the previous closed shift. | `stores/frontDeskShift.js` |
| `get_shift_checkin_checkout_list` | `shift_name` |  | Get check-in and check-out lists for a specific shift's time window | `components/shifts/ShiftDetail.vue` |
| `get_shift_handover_notes` | `pos_closing_entry` |  | Get handover notes for a POS closing entry. | `components/shifts/ShiftDetail.vue` |

## Guests

Module `hoteli.hoteli.api.guest_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_guest_list` | none | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Get list of hotel guests with proper permissions | `pages/guests/List.vue`, `pages/rooms/List.vue` |
| `get_guest` | `guest_id` |  | Get single hotel guest by ID | `pages/guests/Detail.vue`, `pages/guests/Form.vue`, `utils/routeValidation.js` |
| `verify_guest_id` | `guest_id` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Record that front desk checked the guest's ID document. | - |
| `create_guest` | `guest_data` |  | Create a new hotel guest | `components/reservations/NewGuestPanel.vue`, `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/guests/Form.vue` |
| `update_guest` | `guest_id`, `guest_data` |  | Update an existing hotel guest | `components/reservations/NewGuestPanel.vue`, `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/guests/Form.vue` |
| `delete_guest` | `guest_id` |  | Delete a hotel guest | `pages/guests/Form.vue` |

## Hotel Reservation controller methods

Module `hoteli.hoteli.doctype.hotel_reservation.hotel_reservation`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `check_out` | none | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Check out the guest | - |

## Hotel Room controller methods

Module `hoteli.hoteli.doctype.hotel_room.hotel_room`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `check_in_guest` | `guest`, `check_in_date`, `reservation_name`, `beds_to_occupy` |  | Check in a guest to the room (supports partial bed occupancy for per-bed pricing rooms). | - |
| `check_out_guest` | `reservation_name` |  | Check out guest from the room (supports partial bed release for per-bed rooms). | - |
| `mark_for_maintenance` | `reason` |  | Mark room for maintenance | - |

## Hotel Settings controller methods

Module `hoteli.hoteli.doctype.hotel_settings.hotel_settings`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_stuck_rooms_count` | none |  | Get count of rooms that are stuck as Occupied with no active reservation | `desk:hotel_settings.js`, `pages/settings/HotelSettings.vue` |
| `release_stuck_rooms` | none | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Release all rooms that are stuck as Occupied with no active reservation | `desk:hotel_settings.js`, `pages/settings/HotelSettings.vue` |

## Housekeeping

Module `hoteli.hoteli.api.housekeeping_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_warehouse_items` | `warehouse` |  |  | `components/housekeeping/HousekeepingForm.vue` |
| `get_item_stock_qty` | `item_code`, `warehouse` |  | Get real-time stock quantity for an item in a warehouse | `components/housekeeping/HousekeepingForm.vue` |
| `create_housekeeping_stock_issue` | `items`, `warehouse`, `task_name`, `remarks` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Stock Manager, Stock User, Purchase Manager | Create a submitted Stock Entry (Material Issue) for housekeeping supplies. | `components/housekeeping/HousekeepingForm.vue`, `pages/housekeeping/Detail.vue` |
| `get_housekeeping_items` | `warehouse`, `search` |  | Return a list of items available for housekeeping supply requests. | `components/housekeeping/HousekeepingForm.vue`, `components/housekeeping/HousekeepingStockBalancesTab.vue`, `pages/housekeeping/Detail.vue` |
| `get_housekeeping_stock_summary` | `search`, `limit` |  | Return stock balances for the configured housekeeping warehouse plus | `components/housekeeping/HousekeepingStockBalancesTab.vue` |
| `create_housekeeping_transfer_request` | `items`, `remarks`, `schedule_date` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Stock Manager, Stock User, Purchase Manager | Create a Material Request (Material Transfer) requesting stock from | `components/housekeeping/HousekeepingStockBalancesTab.vue` |
| `complete_task` | `task_name`, `qc_passed`, `qc_notes`, `quality_rating` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Stock Manager, Stock User, Purchase Manager | Complete a housekeeping task | `data/hotel.js` |
| `update_room_housekeeping_status` | `room_name`, `status` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager, Stock Manager, Stock User, Purchase Manager | Update the housekeeping status of a Hotel Room | `pages/housekeeping/List.vue` |

## Housekeeping Task controller methods

Module `hoteli.hoteli.doctype.housekeeping_task.housekeeping_task`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `assign_task` | `task_name`, `assigned_to` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Assign a housekeeping task to a user | `data/hotel.js`, `desk:housekeeping_task.js` |
| `start_task` | `task_name` |  | Mark a task as started and assign it to the logged-in user when it is | `data/hotel.js`, `desk:housekeeping_task.js` |
| `complete_task` | `task_name`, `qc_passed`, `qc_notes` |  | Mark a task as completed | `desk:housekeeping_task.js` |
| `create_daily_cleaning_tasks` | `date` | Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Accounts Manager, Restaurant Manager | Create daily cleaning tasks for currently occupied hotel rooms. | `data/hotel.js` |
| `verify_task` | `task_name`, `verification_notes`, `passed` |  | Verify a completed housekeeping task (supervisor action) | `data/hotel.js`, `pages/housekeeping/Detail.vue` |
| `toggle_checklist_item` | `task_name`, `row_name`, `completed`, `notes` |  | Toggle (or explicitly set) the completed flag on a single checklist row. | `pages/housekeeping/Detail.vue` |

## Inventory, stock take and requisitions

Module `hoteli.hoteli.api.inventory_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_user_roles` | none |  | Get current user's relevant inventory roles | `components/cleaning-supplies/MaterialRequestsTab.vue`, `components/cleaning-supplies/PurchaseInvoicesTab.vue`, `components/cleaning-supplies/PurchaseOrdersTab.vue` (+6) |
| `get_user_accessible_warehouses` | none |  | Get warehouses accessible to current user based on role | `components/dialogs/StockTakeDialog.vue` |
| `get_consumables_items` | `search`, `limit` |  | List items belonging to the ``Consumables`` item group. | `components/ui/ConsumablesRequestDialog.vue` |
| `create_consumables_material_request` | `items`, `schedule_date`, `remarks`, `warehouse` |  | Create a Material Issue ``Material Request`` restricted to the | `components/ui/ConsumablesRequestDialog.vue` |
| `get_material_request_detail` | `name` |  | Get Material Request details safely using pure SQL to bypass ERPNext ORM issues | `components/ui/MaterialRequestDetailDialog.vue` |
| `get_material_requests` | `filters`, `limit`, `offset` |  | Get Material Requests with role-based filtering | `data/materialRequests.js` |
| `get_material_request_stats` | none |  | Get statistics for Material Requests dashboard | `data/materialRequests.js` |
| `create_material_request` | `data` |  | Create a new Material Request | - |
| `update_material_request_workflow_status` | `mr_name`, `new_status`, `remarks` |  | Update workflow status of a Material Request - uses docstatus for approval | `data/materialRequests.js` |
| `get_purchase_orders` | `filters`, `limit`, `offset` |  | Get Purchase Orders with role-based access | `data/inventoryResources.js` |
| `get_purchase_order_stats` | none |  | Get Purchase Order statistics including workflow states | `data/inventoryResources.js` |
| `get_stock_reconciliations` | `filters`, `limit`, `offset` |  | Get Stock Reconciliations with role-based filtering | `data/inventoryResources.js` |
| `get_stock_reconciliation_stats` | none |  | Get Stock Reconciliation statistics | `data/inventoryResources.js` |
| `get_warehouse_stock_snapshot` | `warehouse`, `include_zero_qty` |  | Get current stock snapshot for a warehouse to create stock reconciliation | `components/dialogs/StockTakeDialog.vue` |
| `create_stock_reconciliation` | `data` |  | Create Stock Reconciliation from stock take data | `components/dialogs/StockTakeDialog.vue` |
| `get_purchase_receipts` | `filters`, `limit`, `offset` |  | Get Purchase Receipts with role-based access | `data/inventoryResources.js` |
| `get_purchase_receipt_stats` | none |  | Get Purchase Receipt statistics | `data/inventoryResources.js` |
| `get_purchase_invoices` | `filters`, `limit`, `offset` |  | Get Purchase Invoices with role-based access | `data/inventoryResources.js` |
| `get_purchase_invoice_stats` | none |  | Get Purchase Invoice statistics | `data/inventoryResources.js` |
| `get_suppliers` | none |  | Get list of suppliers for dropdown | - |
| `get_stock_transfers` | `filters`, `limit`, `offset` |  | Get Stock Entry documents with purpose Material Transfer | `data/inventoryResources.js` |
| `get_stock_transfer_stats` | none |  | Get statistics for Stock Transfers | `data/inventoryResources.js` |
| `get_stock_issues` | `filters`, `limit`, `offset` |  | Get Stock Entry documents with purpose Material Issue | `data/inventoryResources.js` |
| `get_stock_issue_stats` | none |  | Get statistics for Stock Issues | `data/inventoryResources.js` |
| `update_stock_entry_workflow_status` | `se_name`, `new_status`, `remarks` |  | Update workflow status of a Stock Entry (Transfer/Issue) - uses docstatus | `components/ui/StockIssueDetailDialog.vue`, `components/ui/StockTransferDetailDialog.vue` |
| `get_all_warehouse_stock_balances` | `search` |  | Get stock balances for all configured warehouses from Hotel Settings | `components/cleaning-supplies/StockBalancesTab.vue` |
| `get_purchase_receipt_for_return` | `purchase_receipt_name` |  | Get Purchase Receipt details formatted for creating a return. | `components/ui/PurchaseReturnFormDialog.vue` |
| `get_purchase_invoice_for_return` | `purchase_invoice_name` |  | Get Purchase Invoice details formatted for creating a debit note (return). | `components/ui/DebitNoteFormDialog.vue` |
| `create_purchase_receipt_return` | `purchase_receipt_name`, `items`, `posting_date`, `remarks`, `create_debit_note`, `submit_return` |  | Create a Purchase Receipt return using ERPNext's native return mechanism. | `components/ui/PurchaseReturnFormDialog.vue` |
| `create_debit_note` | `purchase_invoice_name`, `items`, `posting_date`, `remarks`, `update_stock` |  | Create a Debit Note (Purchase Invoice return) using ERPNext's native return mechanism. | `components/ui/DebitNoteFormDialog.vue` |
| `submit_purchase_return` | `doctype`, `name` |  | Submit a draft Purchase Receipt return or Debit Note - use approve_purchase_return for PR returns | `components/ui/DebitNoteFormDialog.vue` |
| `approve_purchase_return` | `return_name` |  | Approve a draft Purchase Receipt return. | `components/ui/PurchaseReceiptDetailDialog.vue` |
| `reject_purchase_return` | `return_name`, `reason` |  | Reject/cancel a draft Purchase Receipt return. | `components/ui/PurchaseReceiptDetailDialog.vue` |
| `get_returns_against` | `doctype`, `doc_name` |  | Get all returns created against a document | `components/ui/PurchaseInvoiceDetailDialog.vue`, `components/ui/PurchaseReceiptDetailDialog.vue` |
| `auto_create_purchase_invoice_from_receipt` | `purchase_receipt_name`, `submit` |  |  | `components/cleaning-supplies/PurchaseReceiptsTab.vue`, `components/ui/PurchaseReceiptFormDialog.vue` |
| `get_item_warehouse_balances` | `item_codes`, `warehouses` |  | Return current actual quantities for the given (item, warehouse) pairs. | `components/ui/StockIssueFormDialog.vue`, `components/ui/StockTransferFormDialog.vue` |

## Key cards

Module `hoteli.hoteli.api.key_card_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `issue_guest_card` | `reservation_name`, `room_name`, `checkout_datetime`, `workstation` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Issue a new guest key card for a room during check-in. | `services/cardBridgeService.js` |
| `invalidate_reservation_cards` | `reservation_name`, `reason` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Invalidate all active key cards for a reservation. | `services/cardBridgeService.js` |
| `handle_room_change` | `reservation_name`, `old_room_name`, `new_room_name`, `new_checkout_datetime`, `workstation` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Handle key card operations during a room change. | `services/cardBridgeService.js` |
| `get_key_card_settings` | none |  | Get key card related settings for the frontend. | `components/ui/dialogs/KeyCardDialog.vue` |

## Kitchen and bar display, restaurant invoices

Module `hoteli.hoteli.api.restaurant_kitchen_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_kitchen_display_orders` | `section`, `status_filter`, `priority_filter` |  | Get orders for kitchen display with enhanced filtering - Sales Invoice based approach | `composables/restaurantCall.js` |
| `create_restaurant_invoice` | `customer`, `items`, `table`, `waiter`, `payment_data`, `pos_opening_entry`, `pos_profile`, `sign_with_kra` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Create restaurant invoice with enhanced validation | `composables/restaurantCall.js`, `pages/pos/restaurant/POS.vue` |
| `get_served_orders_for_finalization` | none |  | Get orders that have been served and are ready for finalization/payment | `composables/restaurantCall.js` |
| `get_order_details` | `order_id` |  | Get detailed information about an order for finalization | `composables/restaurantCall.js` |
| `finalize_draft_invoice` | `invoice_id`, `payment_data`, `table_id`, `waiter_id` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Finalize a draft invoice by adding payment data and submitting it | `composables/restaurantCall.js` |
| `update_kitchen_order_status` | `order_id`, `status`, `notes`, `section` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Update kitchen order status for Sales Invoice | `composables/restaurantCall.js` |
| `split_restaurant_invoice` | `original_invoice_name`, `split_items` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Split a restaurant invoice by creating a new invoice with selected items | `composables/restaurantCall.js` |

## Landing page

Module `hoteli.hoteli.api.landing`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_announcements` | none |  | Get active announcements within their display date range. | `pages/LandingPage.vue` |

## M-Pesa integration

Module `hoteli.hoteli.api.mpsa_integration`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_unallocated_mpesa_payments` | `amount`, `tolerance`, `minutes_back`, `company` |  | Fetch unallocated M-Pesa payments from the Mpesa C2B Payment Register. | `components/shifts/RestaurantShiftDetail.vue` |

## POS Profile override

Module `hoteli.hoteli.overrides.pos_profile`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_waiter_list` | `restaurant_section` |  | Get list of available waiters/servers | - |

## POS closing

Module `hoteli.hoteli.api.pos_closing_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `create_pos_closing_entry` | `closing_data` |  | Create POS Closing Entry for Restaurant POS session with ERPNext native fields | `components/pos/ClosingDialog.vue` |
| `check_existing_closing_entry` | `pos_opening_entry` |  | Check if a closing entry already exists for this opening entry | `components/pos/ClosingDialog.vue` |
| `submit_existing_closing_entry` | `closing_entry_name` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Submit an existing draft closing entry | `components/pos/ClosingDialog.vue` |
| `get_closing_entry_data` | `pos_opening_entry` |  | Get data needed for creating POS Closing Entry | `components/pos/ClosingDialog.vue` |
| `get_pos_session_report` | `pos_opening_entry` |  | Generate comprehensive session report for restaurant operations | `components/shifts/RestaurantShiftDetail.vue` |
| `get_session_pending_orders` | `pos_opening_entry` |  | Get draft/unpaid POS invoices for a session | `components/shifts/RestaurantShiftDetail.vue` |

## POS integration

Module `hoteli.hoteli.api.pos_integration_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `finalize_table_order` | `table_number`, `payment_data`, `finalize_options` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Complete finalization of table order - submit invoice, process payment, clear table | - |
| `process_invoice_payment` | `invoice_name`, `payment_data` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Process payment for a specific invoice | - |
| `clear_table_status` | `table_number`, `options` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Clear table status and prepare for next customer | - |
| `get_order_payment_status` | `order_name` |  | Get detailed payment status for an order | - |
| `get_finalization_summary` | `table_number` |  | Get complete summary for table order finalization | - |

## POS opening

Module `hoteli.hoteli.api.pos_opening_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `create_pos_opening_entry` | `opening_data` |  | Create POS Opening Entry for Restaurant POS session | `components/pos/OpeningDialog.vue` |
| `get_current_pos_opening` | `pos_profile`, `user`, `restaurant_mode` |  | Get current open POS Opening Entry for a profile/user | `components/ui/PaymentEntryDialog.vue`, `pages/pos/restaurant/POS.vue` |
| `get_pos_opening_defaults` | `pos_profile` |  | Get default values for creating POS Opening Entry | `components/pos/OpeningDialog.vue` |

## Payment Entry override

Module `hoteli.hoteli.overrides.payment_entry`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `allocate_amount_to_references` | `paid_amount`, `paid_amount_change`, `allocate_payment_amount` |  |  | - |
| `get_outstanding_staff_references` | `args` |  | Outstanding Staff Account Transactions for the party in `args`, shaped like ERPNext's reference rows. | - |

## Payment Reconciliation override

Module `hoteli.hoteli.overrides.payment_reconciliation`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_unreconciled_staff_entries` | none |  |  | - |
| `allocate_staff_payments` | none |  |  | - |

## Payment processing

Module `hoteli.hoteli.api.payment_processing_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `process_refund` | `refund_data` | Hotel Manager, Accounts Manager, Restaurant Manager, Accounts User | Process refund for restaurant order using embedded payments | - |

## Petty cash

Module `hoteli.hoteli.api.petty_cash_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_petty_cash_dashboard` | none |  | Get petty cash dashboard data including balance, recent transactions, | `pages/petty-cash/List.vue` |
| `create_expense` | `template_name`, `amount`, `posting_date`, `description`, `receipt_reference`, `pos_session` |  | Create a Journal Entry for a direct expense using a template. | `components/petty-cash/ExpenseDialog.vue` |
| `replenish_petty_cash` | `amount`, `bank_account`, `posting_date`, `reference_no`, `pos_session` |  | Create a Journal Entry to replenish petty cash. | `components/petty-cash/ReplenishDialog.vue` |
| `get_petty_cash_transactions` | `from_date`, `to_date`, `transaction_type`, `limit` |  | Get petty cash transactions with optional filters | `components/petty-cash/TransactionsTab.vue` |
| `get_petty_cash_settings` | none |  | Get petty cash settings for the settings tab | `components/petty-cash/JournalEntryTab.vue`, `components/petty-cash/SettingsTab.vue` |
| `check_user_access` | none |  | Check if current user has access to petty cash settings | `pages/petty-cash/List.vue` |
| `save_petty_cash_settings` | `settings` |  | Save petty cash settings including expense templates | `components/petty-cash/SettingsTab.vue` |
| `get_supplier_details` | `supplier`, `company` |  | Get supplier details including name and outstanding invoices | `components/petty-cash/PaySupplierDialog.vue` |
| `get_purchase_invoice_details` | `invoice_name` |  | Get detailed information about a Purchase Invoice | `components/petty-cash/InvoiceDetailDialog.vue` |
| `get_recent_journal_entries` | `limit` |  | Get recent journal entries related to petty cash | `components/petty-cash/JournalEntryTab.vue` |
| `get_recent_payment_entries` | `limit` |  | Get recent payment entries related to petty cash | `components/petty-cash/PaymentEntryTab.vue` |
| `get_replenishment_requests` | `limit` |  | Get petty cash replenishment requests | `components/petty-cash/ReplenishmentTab.vue` |
| `create_journal_entry` | `data` |  | Create a journal entry from the Journal Entry tab form | `components/petty-cash/JournalEntryTab.vue` |
| `create_replenishment_request` | `data` |  | Create a replenishment request as a bank entry journal entry | `components/petty-cash/ReplenishmentTab.vue` |
| `pay_supplier_with_references` | `supplier`, `amount`, `mode_of_payment`, `posting_date`, `reference_no`, `reference_date`, `remarks`, `pos_session`, `references` |  | Create a Payment Entry to pay a supplier from petty cash with invoice references. | `components/petty-cash/PaySupplierDialog.vue` |

## Reservations

Module `hoteli.hoteli.api.reservation_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `create_customer` | `customer_data` |  | Create a new customer | `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Form.vue` |
| `create_reservation` | `reservation_data` |  | Create a new hotel reservation with proper validation - requires existing guest. | - |
| `get_reservation_list` | `filters`, `limit_page_length`, `limit_start` |  | Get list of reservations with proper guest display names | `pages/reports/Occupancy.vue` |
| `create_deposit_invoice` | `reservation_name`, `deposit_amount` |  | Create and submit a deposit invoice for a hotel reservation (one per reservation and amount). | `pages/reservations/Form.vue` |
| `create_reservation_invoice` | `reservation_name` |  | Create (or return) the primary draft Sales Invoice of a reservation. | - |
| `get_invoice_status` | `reservation_name` |  | Get invoice status for a reservation | `pages/reservations/Detail.vue` |
| `check_in_guest` | `reservation_name`, `form_data` |  | Check in a guest with optional form data | `components/ui/dialogs/QuickCheckInDialog.vue` |
| `check_out_guest` | `reservation_name`, `form_data` |  | Check out a guest with optional form data | - |
| `bulk_cancel_reservations` | `reservation_names`, `reason` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Cancel Draft and Check In Arrival reservations through the single-cancel path. | `pages/reservations/List.vue` |
| `sign_invoice_with_kra` | `invoice_name` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Accounts Manager, Accounts User | Manually sign an invoice with KRA (for retry after errors) | `components/pos/RestaurantPaymentProcessor.vue`, `components/ui/InvoiceViewDialog.vue`, `desk:sales_invoice.js` (+1) |
| `get_reservation_invoices` | `reservation_id` |  | Get all invoices linked to a reservation from multiple sources: | `pages/reservations/Detail.vue` |
| `get_room_folio` | `reservation_name` |  | Read-only stay statement: room lines, extra charges, invoices and balance. | `pages/reservations/Detail.vue` |
| `calculate_additional_person_charges` | `rooms_data`, `nights` |  | Calculate additional person charges for reservation rooms in real-time. | `pages/reservations/Form.vue` |
| `add_guest_during_stay` | `reservation_name`, `room_idx`, `additional_adults`, `additional_children`, `create_charge`, `notes`, `charge_date` |  |  | `components/ui/dialogs/AddGuestDialog.vue` |
| `get_room_guest_info` | `reservation_name`, `charge_date` |  |  | `components/ui/dialogs/AddGuestDialog.vue` |
| `get_available_rooms_for_change` | `reservation_name`, `room_type_filter` |  | Get available rooms for a room change during an active stay. | `components/ui/dialogs/RoomChangeDialog.vue` |
| `change_room` | `reservation_name`, `old_room_name`, `new_room_name`, `reason`, `auto_adjust_rate` |  | Transfer a guest from one room to another during an active stay. | `components/ui/dialogs/RoomChangeDialog.vue` |
| `get_room_type_bed_pricing` | `room_type_name` |  | Get bed pricing information for a room type. | `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Form.vue` |
| `get_checked_in_rooms_for_charging` | none |  | Get list of checked-in rooms for POS room charging. | `components/pos/RestaurantPaymentProcessor.vue` |
| `merge_reservation_invoices` | `reservation_name` |  | Fold a reservation's draft invoices (one customer) into a single draft so checkout needs one submit. | - |
| `merge_restaurant_order_to_room` | `restaurant_invoice`, `reservation`, `room_number`, `amount_to_charge`, `guest_name` |  | Charge a restaurant bill to a checked-in room. Each bill gets its own draft 'Restaurant Bills' | `components/pos/RestaurantPaymentProcessor.vue` |
| `unmerge_restaurant_order` | `restaurant_invoice` |  | Unmerge a restaurant order from a room's restaurant-bills invoice. | `components/pos/OrderFinalizationSelector.vue` |
| `get_reservation_details` | `name`, `reservation_name` |  | Get full reservation details with related data | `pages/reservations/Detail.vue`, `pages/reservations/Form.vue`, `utils/routeValidation.js` |
| `confirm_reservation` | `name` |  | Confirm a reservation (Draft → Check In Arrival). Raises on failure. | `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Detail.vue`, `pages/reservations/Form.vue` (+1) |
| `mark_no_show` | `name`, `reason` |  | Mark reservation as No Show. Raises on failure. | `pages/reservations/Detail.vue`, `pages/reservations/Form.vue`, `pages/rooms/DayView.vue` |
| `cancel_reservation` | `name`, `cancellation_reason` |  | Cancel a reservation, releasing any room it holds. Raises on failure. | `pages/reservations/Detail.vue`, `pages/reservations/Form.vue` |
| `extend_stay` | `reservation_id`, `new_checkout_date`, `reason` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Extend a checked-in stay to `new_checkout_date`, billing each added night like the auto-extension does. | `pages/reservations/Detail.vue`, `pages/rooms/List.vue` |
| `get_reservation_rooms` | `reservation_names` |  | Get room numbers for multiple reservations efficiently in one query | `pages/reservations/Detail.vue`, `pages/reservations/List.vue` |
| `update_guest_type` | `reservation_name`, `check_in_type`, `corporate_customer` |  | Update the guest type (Individual/Corporate) on a reservation. | `components/ui/dialogs/ChangeGuestTypeDialog.vue` |

## Reservations, billing, reports and dashboards (public_api)

Module `hoteli.hoteli.api.public_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_guest_list` | none | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Get list of hotel guests - authenticated access for frontend | `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Form.vue` |
| `get_room_type_list` | none |  | Get list of room types - authenticated access for frontend | `pages/reservations/Form.vue` |
| `get_customer_list` | none | Accounts Manager, Accounts User, Hotel Manager | Get list of customers - authenticated access for frontend | `components/ui/dialogs/ChangeGuestTypeDialog.vue`, `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Form.vue` |
| `get_occupancy_report_data` | none |  | Get comprehensive occupancy data for reports - authenticated access for frontend | `pages/reports/Occupancy.vue` |
| `get_guest_details` | `guest_name` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager | Get guest details by name - authenticated access for frontend | `components/ui/dialogs/QuickCheckInDialog.vue`, `pages/reservations/Form.vue` |
| `get_room_type_details` | `room_type_name` |  | Get room type details by name - authenticated access for frontend | - |
| `get_available_rooms` | `arrival_date`, `departure_date`, `room_type` |  | Get list of available hotel rooms for check-in - authenticated access for frontend. | `pages/reservations/Form.vue` |
| `get_stock_entries_by_purpose` | `purpose` |  | Get list of stock entries by purpose - public access | `components/ui/StockIssueFormDialog.vue` |
| `get_warehouses` | none |  | Get list of warehouses - public access | `components/ui/MaterialRequestFormDialog.vue`, `components/ui/StockIssueFormDialog.vue`, `components/ui/StockTransferFormDialog.vue` (+1) |
| `get_accounts` | none |  | Get list of expense accounts - public access | `components/ui/StockIssueFormDialog.vue`, `components/ui/StockTransferFormDialog.vue`, `data/cleaningSuppliesSettings.js` |
| `get_cost_centers` | none |  | Get list of cost centers - public access | `components/ui/StockIssueFormDialog.vue`, `components/ui/StockTransferFormDialog.vue`, `data/cleaningSuppliesSettings.js` |
| `get_cleaning_supplies_settings` | none |  | Get cleaning supplies settings - public access | `data/cleaningSuppliesSettings.js` |
| `save_cleaning_supplies_settings` | none |  | Save cleaning supplies settings - public access | `data/cleaningSuppliesSettings.js` |
| `create_stock_entry` | `stock_entry_data` |  | Create stock entry - public access | `components/ui/StockIssueFormDialog.vue` |
| `get_revenue_report_data` | `from_date`, `to_date` |  | Get comprehensive revenue report data with date range filtering | `pages/reports/Revenue.vue` |
| `get_guest_analytics_data` | `from_date`, `to_date` |  | Get comprehensive guest analytics data with date range filtering | `pages/reports/Guests.vue` |
| `get_rate_plans_for_room_type` | `room_type`, `check_date` |  | Get all active rate plans for a specific room type | `pages/reservations/Form.vue` |
| `get_all_room_types_availability` | `arrival_date`, `departure_date` |  | Get availability for all active room types in one API call | `pages/reservations/Form.vue` |
| `get_booking_patterns_by_day` | `from_date`, `to_date` |  | Get booking patterns by day of week for analytics | `pages/reports/Occupancy.vue` |
| `get_revenue_analytics` | `from_date`, `to_date` |  | Get comprehensive revenue analytics including room type breakdown | `pages/reports/Occupancy.vue` |
| `get_occupancy_analytics` | `from_date`, `to_date`, `period_days` |  | Get comprehensive occupancy analytics data for trends and metrics | `pages/reports/Occupancy.vue` |
| `get_occupancy_operational_metrics` | `date` |  | Get operational metrics for occupancy report | `pages/reports/Occupancy.vue` |
| `get_checkin_checkout_analytics` | `date` |  | Get today's check-in/check-out analytics | `pages/reports/Occupancy.vue` |
| `get_room_utilization_analytics` | none |  | Get room utilization breakdown by floor, wing, and room type | `pages/reports/Occupancy.vue` |
| `get_occupancy_guest_demographics` | `from_date`, `to_date` |  | Get guest demographics analytics for occupancy report | `pages/reports/Occupancy.vue` |
| `get_housekeeping_impact_on_occupancy` | none |  | Get housekeeping impact on room availability and occupancy | `pages/reports/Occupancy.vue` |
| `get_cost_analytics` | `from_date`, `to_date` |  | Get comprehensive cost analytics for hotel operations. | `pages/reports/Occupancy.vue` |
| `get_kpi_data` | `from_date`, `to_date` |  | Get KPI data for hotel performance dashboard | `pages/reports/KPIs.vue` |
| `get_event_analytics_data` | `from_date`, `to_date` |  | Get event analytics data for the events report | `pages/reports/Events.vue` |
| `get_kitchen_analytics_data` | `from_date`, `to_date` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager | Get kitchen analytics data for the kitchen report | `pages/reports/Kitchen.vue` |
| `get_restaurant_analytics_data` | `from_date`, `to_date` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager | Get bar & restaurant analytics data | `pages/reports/Restaurant.vue` |

## Restaurant POS

Module `hoteli.hoteli.api.restaurant_pos_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_restaurant_pos_data` | `pos_profile` |  | Get essential restaurant POS data (minimal payload to avoid character length errors) | `services/posBridge.ts` |
| `create_restaurant_order` | `order_data` |  | Create restaurant order with Sales Invoice | `composables/restaurantCall.js` |
| `get_restaurant_orders` | `section`, `status_filter`, `priority_filter` |  | Get restaurant orders for kitchen display from Sales Invoice | `composables/restaurantCall.js` |
| `get_restaurant_pos_config` | `pos_profile` |  | Get restaurant-specific POS configuration | `composables/restaurantCall.js` |
| `get_restaurant_menu_items` | `item_group`, `kitchen_section`, `restaurant_only`, `search`, `pos_profile`, `debug`, `fallback_mode` |  | Get menu items with restaurant-specific data | `composables/restaurantCall.js`, `pages/pos/restaurant/POS.vue` |

## Restaurant Settings controller methods

Module `hoteli.hoteli.doctype.restaurant_settings.restaurant_settings`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_restaurant_settings` | none |  | Get restaurant settings with caching | `components/ui/PaymentEntryDialog.vue`, `pages/reservations/Detail.vue`, `pages/restaurant/Settings.vue` |
| `save_restaurant_settings` | `settings_data` |  | Save restaurant settings from frontend | `pages/restaurant/Settings.vue` |
| `update_bom_costs` | none |  | Manually trigger BOM cost update for all active BOMs | `desk:restaurant_settings.js` |

## Restaurant settings and access

Module `hoteli.api.restaurant_settings`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_user_accessible_sections` | none |  | Get sections accessible to current user based on their roles | `components/Sidebar.vue`, `components/chef/RepackTab.vue`, `pages/payments/List.vue` (+2) |

## Restaurant tables and waiters

Module `hoteli.hoteli.api.restaurant_core_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_restaurant_tables` | none |  | Get all restaurant tables with their current status and enhanced information | `components/restaurant/UnifiedTableSelector.vue`, `composables/restaurantCall.js` |
| `open_table` | `table_name`, `order_ref`, `waiter` |  | Open/occupy a table for service | `composables/restaurantCall.js` |
| `close_table` | `table_name` |  | Close/free a table after service | `composables/restaurantCall.js` |
| `merge_orders` | none | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Merge multiple restaurant orders into one invoice | `components/pos/OrderFinalizationSelector.vue` |
| `get_merged_orders` | `date_from`, `date_to`, `limit`, `offset` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Get orders that have been merged to room invoices for audit purposes. | `components/pos/OrderFinalizationSelector.vue` |
| `get_customer_list` | none |  | Get list of customers with their invoice and payment summary | `pages/payments/List.vue` |
| `get_customer_invoices` | `customer` |  | Get all invoices for a customer (both draft and submitted) | `pages/payments/List.vue` |
| `get_customer_payments` | `customer` |  | Get all payment entries for a customer | `pages/payments/List.vue` |
| `merge_customer_invoices` | none | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Front Desk, Front Desk User, Hotel Reception, Accounts Manager, Accounts User | Merge multiple customer invoices into one | `pages/payments/List.vue` |

## Room types

Module `hoteli.hoteli.api.room_type_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_room_type_list` | none |  | Get list of room types with proper permissions | `stores/roomTypes.js` |
| `get_room_type` | `room_type_id` |  | Get single room type by ID | `pages/rooms/Form.vue`, `stores/roomTypes.js` |
| `create_room_type` | `room_type_data` |  | Create a new room type | `stores/roomTypes.js` |
| `update_room_type` | `room_type_id`, `room_type_data` |  | Update an existing room type | `stores/roomTypes.js` |
| `delete_room_type` | `room_type_id` |  | Delete a room type | `stores/roomTypes.js` |
| `get_room_type_stats` | `room_type_id` |  | Get statistics for a room type | - |
| `check_room_availability` | `room_type_id`, `arrival_date`, `departure_date` |  | Check availability for a specific room type | - |

## Rooms

Module `hoteli.hoteli.api.room_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_room_list` | none |  | Get list of hotel rooms with proper permissions. | `pages/rooms/List.vue`, `utils/shiftReportPrint.js` |
| `get_room` | `room_id` |  | Get single hotel room by ID | `pages/rooms/Form.vue`, `utils/routeValidation.js` |
| `create_room` | `room_data` |  | Create a new hotel room | `pages/rooms/Form.vue` |
| `update_room` | `room_id`, `room_data` |  | Update an existing hotel room | `pages/rooms/Form.vue` |
| `delete_room` | `room_id` |  | Delete a hotel room | `pages/rooms/Form.vue` |
| `update_room_status` | `room_id`, `status`, `housekeeping_status`, `maintenance_status` |  | Update room status and related fields | - |
| `get_room_stats` | none |  | Get room statistics for dashboard | `pages/rooms/List.vue` |
| `schedule_maintenance` | `room_id`, `issue_type`, `description`, `priority`, `estimated_completion` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Accounts Manager, Restaurant Manager | Schedule maintenance for a room | `pages/rooms/List.vue` |
| `complete_maintenance` | `room_id` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Accounts Manager, Restaurant Manager | Complete maintenance for a room and set it back to Available | `pages/rooms/List.vue` |
| `update_room_checkout` | `room_id`, `new_checkout_date` | Front Desk, Front Desk User, Hotel Reception, Hotel Manager, Housekeeping, Housekeeping Manager, Housekeeping Supervisor, Housekeeping Staff, Accounts Manager, Restaurant Manager | Update the checkout date for a room | `pages/rooms/List.vue` |

## Server-side printing

Module `hoteli.hoteli.api.print_format`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `print_by_server` | `doctype`, `name`, `printer_setting`, `print_format`, `doc`, `no_letterhead`, `file_path`, `style`, `settings`, `letterhead` |  |  | `components/pos/OrderFinalizationSelector.vue`, `pages/pos/restaurant/POS.vue` |

## Staff Account Transaction controller methods

Module `hoteli.hoteli.doctype.staff_account_transaction.staff_account_transaction`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_staff_account_balance` | `employee` |  | Get current outstanding balance for employee | `desk:staff_account_transaction.js` |

## Staff accounts

Module `hoteli.hoteli.api.staff_account_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_employees_for_charging` | none |  | Get active employees available for charging to staff account | `components/ui/dialogs/StaffAccountChargeDialog.vue` |
| `charge_invoice_to_staff_account` | `sales_invoice`, `employee` | Accounts Manager, Accounts User, Hotel Manager, Restaurant Manager, Front Desk, Front Desk User, Hotel Reception, Restaurant Staff, Restaurant Cashier, Cashier | Convenience method to charge a full invoice to staff account. | `components/ui/dialogs/StaffAccountChargeDialog.vue` |
| `settle_staff_charge_manual` | `staff_account_transaction` | Accounts Manager, Accounts User, Hotel Manager, Restaurant Manager | Mark staff account transaction as settled manually | `desk:staff_account_transaction.js` |
| `settle_staff_charge_via_salary` | `staff_account_transaction`, `payroll_date` | Accounts Manager, Accounts User, Hotel Manager, Restaurant Manager | Create Additional Salary record for staff account charge | `desk:staff_account_transaction.js` |
| `bulk_convert_to_salary_deductions` | `transaction_names`, `payroll_date` |  | Convert multiple pending charge transactions to salary deductions | `desk:staff_account_transaction_list.js` |

## Supplier Statement Report

Module `hoteli.hoteli.report.supplier_statement_report.supplier_statement_report`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_all_suppliers_aging_summary` | `company`, `to_date` |  | Get aging summary for all suppliers with outstanding balances | - |

## Waiter PIN authentication

Module `hoteli.hoteli.api.waiter_auth_api`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `verify_waiter_secret_key` | `secret_key` |  | Verify waiter secret key and return waiter information | `components/pos/SecretKeyPad.vue` |

## hoteli.hoteli.api.pos.operations

Module `hoteli.hoteli.api.pos.operations`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_payment_methods_for_profile` | `pos_profile` |  | Get payment methods configured for a specific POS profile | `components/pos/RestaurantPaymentProcessor.vue` |
| `get_mpesa_c2b_payments` | `amount`, `amount_tolerance`, `minutes_back`, `transaction_code`, `apply_filters`, `invoice_name`, `mode_of_payment` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Accounts Manager, Accounts User | Fetch available M-Pesa C2B Payment Register records for selection. | `components/pos/RestaurantPaymentProcessor.vue`, `components/ui/AdvancePaymentDialog.vue`, `components/ui/PaymentEntryDialog.vue` (+1) |
| `allocate_multiple_mpesa_c2b_payments` | `invoice_name`, `payment_allocations` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Accounts Manager, Accounts User | Allocate multiple M-Pesa C2B payments to an invoice. | `components/pos/RestaurantPaymentProcessor.vue`, `components/ui/PaymentEntryDialog.vue` |
| `get_all_mpesa_payments` | `transaction_code`, `minutes_back`, `amount_min`, `amount_max` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Accounts Manager, Accounts User | Fetch all available M-Pesa C2B Payment Register records without shortcode filtering. | `components/pos/MpesaPaymentsViewer.vue` |
| `pull_all_mpesa_transactions` | `days_back` | Restaurant Manager, Restaurant Staff, Restaurant Cashier, Cashier, Hotel Manager, Accounts Manager, Accounts User | Pull transactions from all registered Mpesa Pull API registers. | `components/pos/MpesaPaymentsViewer.vue` |

## hoteli.hoteli.doctype.banquet_hall.banquet_hall

Module `hoteli.hoteli.doctype.banquet_hall.banquet_hall`.

| Endpoint | Arguments | Role gate | Description | Used by |
|---|---|---|---|---|
| `get_available_halls` | `event_date`, `start_time`, `end_time`, `expected_guests`, `exclude_booking` |  | Get available banquet halls for the specified date and time | - |
| `calculate_hall_rate` | `hall_name`, `start_time`, `end_time`, `event_date` |  | Calculate the total rate for a banquet hall booking with tax-inclusive pricing | - |
| `get_hall_facilities` | `hall_name` |  | Get available facilities for a banquet hall | - |
