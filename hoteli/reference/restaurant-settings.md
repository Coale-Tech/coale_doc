---
title: Restaurant Settings
order: 270
---

Restaurant Settings is the single record that configures the restaurant, bar and kitchen side of Hoteli: which item groups are cooked in the kitchen and which are served from the bar, which printers and print formats are used for bills, receipts and kitchen tickets, which roles may use the POS, the kitchen displays and the front desk screens, the cash-variance rules applied when a POS session is closed, and the scheduled stock take. The restaurant screens read it when they open: [Restaurant POS](../workflows/restaurant-pos.md), [Kitchen and bar displays](../workflows/kitchen-and-bar-displays.md), [POS sessions and closing](../workflows/pos-sessions-and-closing.md) and the [Kitchen Bar Order](kitchen-bar-order.md) and [Kitchen Order Status](kitchen-order-status.md) records they create.

**Open it:** Hotel workspace > Settings > **Restaurant Settings**, or `/desk/restaurant-settings`. A reduced version of the same settings is available in the Hotel web app under **Settings** > Restaurant tab (`/Hotel/settings?tab=restaurant`).

![Restaurant Settings, Basic Settings and Kitchen & Bar Order Separation sections](../images/restaurant-settings-01-basic.png)

The Kitchen Display System section holds the kitchen sections table, the priority levels table and the display options.

![Restaurant Settings, Kitchen Display System section](../images/restaurant-settings-02-kitchen-display.png)

The Payment & Accounting and Notifications & Alerts sections follow.

![Restaurant Settings, Payment and Accounting and Notifications and Alerts sections](../images/restaurant-settings-03-payment-notifications.png)

The User Roles Configuration section maps your own Frappe roles to the restaurant duties. An example configuration is shown below.

![Restaurant Settings, User Roles Configuration section](../images/restaurant-settings-roles-02-user-roles.png)

The Stock Take Configuration section and the Update BOM Costs button are at the bottom of the form.

![Restaurant Settings, Stock Take Configuration and Inventory Management sections](../images/restaurant-settings-04-stock-take.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Basic Settings** *(section break)* | | | | |
| Enable Restaurant Mode | `is_restaurant_mode_enabled` | Check | No | Default `1`. Stored with the settings record. |
| Enable Production Integration | `enable_production_integration` | Check | No | Default `0`. Stored with the settings record. The production workflow itself is configured in [Chef Settings](chef-settings.md). |
| Auto-Complete Kitchen Orders (Skip KDS Workflow) | `auto_complete_kitchen_orders` | Check | No | Default `0`. When on, a new restaurant order skips the In Progress / Ready / Served steps: its [Kitchen Order Status](kitchen-order-status.md) rows are set to **Served** as soon as the invoice is created, which also completes the related production. The order then appears in the POS **Finalize Order** list at once. |
| Default POS Profile | `default_pos_profile` | Link | No | Link to **POS Profile**. Only profiles with **Is Restaurant POS** (`custom_is_restaurant_pos`) ticked are offered. |
| Default Walk-in Customer | `default_walk_in_customer` | Link | No | Link to **Customer**. Set on a restaurant Sales Invoice when no customer is chosen. |
| Require Table for Dine-In Orders | `require_table_for_dine_in` | Check | No | Default `1`. Stored with the settings record. |
| Allow Table Merge/Split | `allow_table_merge_split` | Check | No | Default `1`. Shown on the web Settings page. |
| Auto Print KOT | `auto_print_kot` | Check | No | Default `1`. Stored with the settings record. Kitchen and bar tickets are printed according to the printers and print format in the Kitchen & Bar Order Separation section. |
| Enable QZ Printing | `enable_qz_printing` | Check | No | Default `0`. Use QZ Tray to print bills and receipts on the printer set as the default on the POS computer. When on, **Bill Printer** is hidden. |
| Bill Printer | `bill_printer` | Link | No | Link to **Network Printer Settings**. Shown when **Enable QZ Printing** is off. Printer for the guest bill printed after an order is sent to the kitchen. |
| Bill Print Format | `bill_print_format` | Link | No | Link to **Print Format**. Format of the guest bill. When empty the POS shows `Bill print format is not configured in Restaurant Settings`. |
| Receipt Printer | `receipt_printer` | Link | No | Link to **Network Printer Settings**. Printer for the receipt printed after payment. |
| Receipt Print Format | `receipt_print_format` | Link | No | Link to **Print Format**. Format of the receipt. A receipt is printed after payment only when this is set. |
| **Kitchen & Bar Order Separation** *(section break)* | | | | |
| Food Item Group (Kitchen) | `food_item_group` | Link | No | Link to **Item Group**. Items in this group or any of its child groups go to the kitchen ticket. Also drives the POS menu categories. |
| Beverage Item Group (Bar) | `beverage_item_group` | Link | No | Link to **Item Group**. Items in this group or any of its child groups go to the bar ticket. Also drives the POS menu categories. |
| Kitchen Order Printer | `kitchen_order_printer` | Link | No | Link to **Network Printer Settings**. Printer for kitchen tickets. |
| Bar Order Printer | `bar_order_printer` | Link | No | Link to **Network Printer Settings**. Printer for bar tickets. |
| Kitchen/Bar Order Print Format | `kitchen_bar_order_print_format` | Link | No | Link to **Print Format**. Format used for both kitchen and bar tickets. |
| **Kitchen Display System** *(section break)* | | | | |
| Enable Kitchen Display System | `kds_enabled` | Check | No | Default `1`. When on, at least one row is required in **Kitchen Sections**. |
| Kitchen Sections | `default_kitchen_sections` | Table | No | Rows of **Restaurant Kitchen Section** (below). |
| Order Priority Levels | `order_priority_levels` | Table | No | Rows of **Restaurant Priority Level** (below). |
| Auto Refresh KDS | `auto_refresh_kds` | Check | No | Default `1`. When on, **KDS Refresh Interval** is validated. |
| KDS Refresh Interval (seconds) | `kds_refresh_interval` | Int | No | Default `30`. Between 5 and 300 when **Auto Refresh KDS** is on. |
| Show Preparation Time | `show_preparation_time` | Check | No | Default `1`. Stored with the settings record. |
| Enable Order Bumping | `enable_order_bumping` | Check | No | Default `1`. Stored with the settings record. |
| Max Concurrent Production Orders | `max_concurrent_production` | Int | No | Default `10`. Stored with the settings record. |
| **Payment & Accounting** *(section break)* | | | | |
| Default Tax Template | `default_tax_template` | Link | No | Link to **Sales Taxes and Charges Template**. Stored with the settings record. |
| Service Charge Account | `service_charge_account` | Link | No | Link to **Account**. Must belong to the default company. |
| Service Charge Rate (%) | `service_charge_rate` | Float | No | Default `10`. |
| Rounding Account | `rounding_account` | Link | No | Link to **Account**. Must belong to the default company. |
| Write Off Account | `write_off_account` | Link | No | Link to **Account**. Must belong to the default company. |
| Cash Account | `cash_account` | Link | No | Link to **Account**. Must belong to the default company. |
| Cash Variance Account | `cash_variance_account` | Link | No | Link to **Account**. When a POS session is closed and the counted cash differs from the expected cash, the difference is posted between the cash account of the POS Profile and this account (see [POS sessions and closing](../workflows/pos-sessions-and-closing.md)). Nothing is posted if it is empty. |
| Max Cash Variance Percentage (%) | `max_cash_variance_percentage` | Float | No | Default `5`. A cash difference above this percentage of the expected cash shows a warning when the POS Closing Entry is saved. It does not block the closing. |
| Payment Entry Print Format | `payment_entry_print_format` | Link | No | Link to **Print Format**. Print format used for payment entries printed from the restaurant and reservation screens. |
| **Notifications & Alerts** *(section break)* | | | | |
| Enable Sound Alerts | `enable_sound_alerts` | Check | No | Default `1`. |
| Order Ready Sound File | `order_ready_sound` | Data | No | File path of the sound. |
| New Order Sound File | `new_order_sound` | Data | No | File path of the sound. |
| Enable Email Notifications | `enable_email_notifications` | Check | No | Default `0`. |
| Email Template | `notification_email_template` | Link | No | Link to **Email Template**. |
| Kitchen Notification Emails | `kitchen_notification_emails` | Small Text | No | Email addresses for kitchen notifications. |
| **User Roles Configuration** *(section break)* | | | | |
| Chef Role | `chef_role` | Link | No | Link to **Role**. Grants access to the kitchen dashboard and the kitchen display. |
| Cook Role | `cook_role` | Link | No | Link to **Role**. Grants access to the kitchen display only (no chef dashboard). |
| Waiter Role | `waiter_role` | Link | No | Link to **Role**. Grants access to the restaurant POS. A user with only this role takes orders and sends them to the kitchen but cannot take payment or open a session. |
| Cashier Role | `cashier_role` | Link | No | Link to **Role**. Grants access to the restaurant POS with payment, session opening and closing. |
| Receptionist Role | `receptionist_role` | Link | No | Link to **Role**. Grants access to the front desk, rooms and housekeeping screens. |
| Housekeeper Role | `housekeeper_role` | Link | No | Link to **Role**. Grants access to housekeeping tasks and supplies. |
| Manager Role | `manager_role` | Link | No | Link to **Role**. Grants access to every section, including payment and closing in the POS. |
| **Stock Take Configuration** *(section break)* | | | | |
| Enable Scheduled Stock Take | `enable_scheduled_stocktake` | Check | No | Default `0`. When on, the daily scheduler creates a draft Stock Reconciliation for every warehouse due that day. |
| Auto Submit for Approval | `stocktake_auto_submit` | Check | No | Default `0`. Shown when **Enable Scheduled Stock Take** is on. |
| Stock Take Warehouses | `stocktake_warehouses` | Table | No | Shown when **Enable Scheduled Stock Take** is on. Rows of **Restaurant Settings Stock Take Warehouse** (below). |
| **Inventory Management** *(section break)* | | | | |
| Update BOM Costs | `update_bom_costs_btn` | Button | No | Recalculates the cost of every active BOM from the current item valuation rates (see Controller behaviour). |

The role fields work together with the roles each user holds: the web app reads the fields and shows each user only the sections that match their roles (kitchen display, POS, front desk, rooms, housekeeping, management). Example role names are Kitchen Staff, Kitchen User, Restaurant Staff, Restaurant Cashier, Front Desk, Housekeeping and Restaurant Manager. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Child table: Kitchen Sections (`default_kitchen_sections`, DocType Restaurant Kitchen Section)

One row describes one preparation station of the kitchen, for example a hot section or a cold section. At least one row is required while **Enable Kitchen Display System** is on, and two rows cannot share a section name.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Section Name | `section_name` | Data | Yes | Name of the station. Unique in the table. |
| Section Code | `section_code` | Data | Yes | Short code of the station. |
| Is Active | `is_active` | Check | No | Default `1`. |
| Display Order | `display_order` | Int | No | Order in which stations are listed. |
| Description | `description` | Small Text | No |  |
| Color Code | `color_code` | Color | No | Default `#3B82F6`. |
| Default Preparation Time (minutes) | `preparation_time` | Int | No | Default `15`. |
| Max Concurrent Orders | `max_concurrent_orders` | Int | No | Default `10`. |

## Child table: Order Priority Levels (`order_priority_levels`, DocType Restaurant Priority Level)

One row defines a named priority that an order can carry, with a rank from 1 to 10, a colour and a time multiplier. The table can stay empty.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Priority Name | `priority_name` | Data | Yes | Name shown for the priority. |
| Priority Level (1-10) | `priority_level` | Int | Yes | Rank of the priority. |
| Is Default | `is_default` | Check | No | Default `0`. Marks the priority used when none is chosen. |
| Time Multiplier | `time_multiplier` | Float | No | Default `1.0`. Factor applied to the preparation time. |
| Description | `description` | Small Text | No |  |
| Color Code | `color_code` | Color | No | Default `#22C55E`. |
| Notification Threshold (minutes) | `notification_threshold` | Int | No | Default `30`. |
| Auto Assign Conditions | `auto_assign_conditions` | Small Text | No | Free text describing when the priority applies. |

## Child table: Stock Take Warehouses (`stocktake_warehouses`, DocType Restaurant Settings Stock Take Warehouse)

One row schedules one warehouse for the automatic stock take: how often it is counted and, for weekly counts, on which day.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Warehouse | `warehouse` | Link | Yes | Link to **Warehouse**. |
| Enabled | `enabled` | Check | No | Default `1`. |
| Frequency | `frequency` | Select | Yes | Options: `Daily`, `Weekly`. Default `Weekly`. |
| Day of Week | `day_of_week` | Select | No | Options: `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday`. Shown when **Frequency** is `Weekly`. |

## Naming, structure and links

Module `hoteli`. Single DocType: one record, no list view. Track changes is on (version history) and renaming is allowed. Links to: **Account**, **Customer**, **Email Template**, **Item Group**, **Network Printer Settings**, **POS Profile**, **Print Format**, **Role**, **Sales Taxes and Charges Template**, **Warehouse**.

The three child DocTypes (`Restaurant Kitchen Section`, `Restaurant Priority Level`, `Restaurant Settings Stock Take Warehouse`) are child tables: their rows live inside Restaurant Settings and have no list or form of their own.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes |  |  |  |  |  |

## Controller behaviour

**On save (`validate`)**

- `Kitchen sections are required when KDS is enabled`: **Enable Kitchen Display System** is on and **Kitchen Sections** is empty.
- `Duplicate kitchen section: {0}`: two rows have the same **Section Name**.
- `{0} must belong to company {1}`: the **Service Charge Account**, **Rounding Account**, **Write Off Account** or **Cash Account** belongs to a company other than the default company in Global Defaults. `{0}` is the field label.
- `KDS refresh interval must be at least 5 seconds` and `KDS refresh interval cannot exceed 300 seconds (5 minutes)`: checked when **Auto Refresh KDS** is on.

**After save (`on_update`)**

- The cached copy of the settings is cleared. The settings are cached for 300 seconds when the apps read them, so a change is normally visible on the next screen load.
- A realtime event `restaurant_settings_updated` is published to the `restaurant` room so open restaurant screens can reload.

**Actions**

- **Actions > Update BOM Costs** (and the **Update BOM Costs** button) asks `This will recalculate costs for all active BOMs based on current item valuation rates. This may take a few minutes. Continue?`. On success a **BOM Cost Update Complete** summary shows Total BOMs, Updated, Unchanged, Errors and Duration. The call needs write permission on Restaurant Settings: `Insufficient permissions to update BOM costs`. Other messages: `BOM costs updated successfully` and `Failed to update BOM costs: {0}`.
- The web app Settings page saves through the same document; the confirmation is `Restaurant settings saved successfully`.

**Scheduled stock take.** When **Enable Scheduled Stock Take** is on, the daily scheduler creates one draft Stock Reconciliation for every row of **Stock Take Warehouses** that is enabled and due: every day for `Daily`, and only on the chosen **Day of Week** for `Weekly`. A warehouse that already has an automatic stock take for the day is skipped. The reconciliation's variance explanation reads `Auto-generated {frequency} stock take`. The scheduler reports `Scheduled stock take is disabled` or `No warehouses configured for stock take` when there is nothing to do.

**Cash variance at closing.** **Cash Variance Account** and **Max Cash Variance Percentage (%)** are used by the POS Closing Entry: the alert is `Cash variance of {0:.2f}% exceeds the maximum allowed variance of {1}%. Please verify the cash count.`

## Related pages

- [Restaurant POS](../workflows/restaurant-pos.md), [Kitchen and bar displays](../workflows/kitchen-and-bar-displays.md), [POS sessions and closing](../workflows/pos-sessions-and-closing.md), [Tables and table reservations](../workflows/tables-and-table-reservations.md).
- [Kitchen Bar Order](kitchen-bar-order.md), [Kitchen Order Status](kitchen-order-status.md), [Restaurant Table](restaurant-table.md), [Waiter Secret Key](waiter-secret-key.md).
- [Chef Settings](chef-settings.md), [Production Log](production-log.md), [User Warehouse Assignment](user-warehouse-assignment.md), [Petty Cash Settings](petty-cash-settings.md), [Hotel Settings](hotel-settings.md).
