---
title: Custom fields on stock DocTypes
order: 80
---

Coale POS adds custom fields to several standard ERPNext DocTypes. These are defined in `coale_pos/fixtures/custom_field.json` and loaded during `bench migrate`. This page documents every field added to each DocType, its type, default, and how it is used.

## Item

Fields are inserted after `stock_uom` in a dedicated **Coale POS** section.

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Primary Barcode | `custom_barcode` | Data | — | EAN-13, UPC-A, or any other barcode format. Scanned by the keyboard-wedge input or camera scanner in the POS. Validated for uniqueness across all items by `coale_pos.api.item_barcode.validate_barcode_uniqueness` on `Item.validate`. |
| Secondary Barcode | `custom_barcode_2` | Data | — | Alternative barcode for the same item (e.g. a case barcode vs. unit barcode). Also validated for uniqueness. |
| POS Display Image | `custom_pos_item_image` | Attach Image | — | Image shown in the POS product grid. Displayed as a thumbnail on item cards. Falls back to the standard Item `image` field if blank. |

![Custom Field list filtered to DocType Item and module Coale POS](../images/custom-fields-01-item-form.png)
*Custom Field list showing the Coale POS fields on Item.*

> **Note:** When the Kenya eTIMS Compliance app is installed, it owns `custom_barcode` (label **Barcode**, inside the eTIMS Information tab, shown only when **Update Item To eTIMS** is ticked). The list above therefore shows only the fields Coale POS itself creates: `coale_pos_section`, `custom_barcode_2` and `custom_pos_item_image`. The **Coale POS** section on the Item form stays empty and hidden on such sites.

## POS Profile

Fields are inserted in a **Coale POS Settings** section after `applicable_for_users`. See [POS Profiles and Stores](../getting-started/pos-profiles-and-stores.md) for the full table with effect descriptions. Summary:

| Fieldname | Type | Default | Purpose |
|---|---|---|---|
| `custom_enable_session_management` | Check | 1 | Require POS Opening Entry before ringing sales |
| `custom_enable_offline_mode` | Check | 1 | Enable IndexedDB sync queue |
| `custom_max_offline_days` | Int | 7 | Hard offline limit at profile level |
| `custom_print_method` | Select | Browser | Receipt print method (Browser / Thermal / QZ Tray) |
| `custom_thermal_printer_url` | Data | — | ESC/POS HTTP endpoint |
| `custom_qz_printer_name` | Data | — | QZ Tray printer name |
| `custom_qz_host` | Data | localhost | QZ Tray WebSocket host |
| `custom_qz_certificate` | Long Text | — | QZ signing certificate (PEM) |
| `custom_qz_private_key` | Password | — | QZ signing private key (PEM) |
| `custom_enable_barcode_field` | Check | 1 | Show barcode text input in POS |
| `custom_enable_camera_scanner` | Check | 1 | Enable camera scan button |
| `custom_session_supervisor_role` | Link → Role | — | Role for shift supervisor sign-off |
| `custom_enable_section_support` | Check | 0 | Show Section selector at session open |
| `custom_default_section` | Link → POS Section | — | Pre-fill for section selector |
| `custom_cash_variance_threshold` | Percent | 5 | Warn if cash differs by this % |
| `custom_cash_variance_account` | Link → Account | — | GL account for cash over/short |
| `custom_enable_variance_gl` | Check | 1 | Post Journal Entry for cash variances |
| `custom_enable_etims_signing` | Check | 0 | Enable eTIMS signing for this profile (requires `kenya_etims_compliance`) |

## Sales Invoice

Fields are inserted in a **Coale POS** section after `is_pos`.

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Offline Transaction ID | `custom_offline_id` | Data | — | UUID generated offline. A DB unique index prevents duplicate invoices on retry syncs. |
| Offline Created At | `custom_offline_created_at` | Datetime | — | Timestamp from the device clock when the sale was created offline. |
| Applied Coupon Code | `custom_applied_coupon` | Data | — | Coupon code applied at checkout. Used by `coale_pos.api.coupon.unmark_coupon_used` to validate revocation requests match the coupon actually used on this invoice. |
| Synced At | `custom_synced_at` | Datetime | — | Server timestamp when the offline transaction was received and processed. |
| Sync Status | `custom_offline_sync_status` | Select | (blank) | Options: `Pending`, `Synced`, `Failed`, `Needs Approval`. Tracked by `coale_pos.api.offline_sync`. |
| Is POS Order | `custom_is_pos_order` | Check | 0 | Marks a draft Sales Invoice created in Order Mode, awaiting finalisation by a cashier. |
| Created By Sales Person | `custom_created_by_sales_person` | Link → User | — | Frappe user who created the order (stamped from the PIN identity in Order Mode). |
| Order Created At | `custom_order_created_at` | Datetime | — | Timestamp of order creation. |
| Finalized By | `custom_finalized_by` | Link → User | — | Cashier who processed payment and submitted the invoice. |
| POS Opening Entry | `custom_pos_opening_entry` | Link → POS Opening Entry | — | Written by `coale_pos.api.session_management.link_invoice_to_session` on `Sales Invoice.validate`. Links the invoice to the active session. |
| Tip Amount | `custom_tip_amount` | Currency | — | Tip added by the customer at payment time. |
| POS Session ID | `custom_pos_session_id` | Data | — | Session identifier string (complements the link to POS Opening Entry). |
| Applied POS Offers | `custom_applied_offers` | Small Text | — | JSON list of Coale POS Offer names applied to this invoice. |
| Return Reason | `custom_return_reason` | Data | — | Inserted after `return_against`. Reason given when the invoice is a return. |

## POS Invoice

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Return Reason | `custom_return_reason` | Data | — | Same as on Sales Invoice; applied to the `POS Invoice` DocType for compatibility with sites using the classic POS Invoice flow. |

## POS Opening Entry

Fields inserted after `user`.

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Offline ID | `custom_offline_id` | Data | — | UUID for sessions created offline. |
| Offline Created At | `custom_offline_created_at` | Datetime | — | Device-side creation timestamp. |
| Synced At | `custom_synced_at` | Datetime | — | Server-side sync timestamp. |
| Shift Supervisor | `custom_supervisor_user` | Link → User | — | Supervisor user for this session. |
| Section/Area | `custom_section` | Link → POS Section | — | Section selected at session open when `custom_enable_section_support` is on. |
| Planned Duration Hours | `custom_planned_duration_hours` | Float | — | Expected shift length for scheduling and reconciliation reports. |
| POS Session ID | `custom_pos_session_id` | Data | — | Inserted after `pos_profile`; unique session identifier string. |
| Session Status | `custom_session_status` | Select | Draft | Options: `Draft`, `Open`, `Closed`, `Cancelled`. Managed by `coale_pos.api.session_management`. |

## POS Closing Entry

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| POS Session ID | `custom_pos_session_id` | Data | — | Mirrors the opening entry's session ID for easy cross-reference. |
| Cash Difference | `custom_cash_difference` | Currency | — | Calculated difference between expected and counted cash. |
| Difference Reason | `custom_difference_reason` | Small Text | — | Explanation entered by the cashier when a variance exists. |
| Has Variance | `custom_has_variance` | Check | 0 | Set to 1 by session management if any payment method had a variance above threshold. |
| Cash Variance | `custom_card_variance` | Currency | — | Variance in card payments (implied label from fixture; fieldname is `custom_card_variance`). |
| M-Pesa Variance | `custom_mpesa_variance` | Currency | — | Variance in M-Pesa payments. |
| Other Payment Variance | `custom_other_variance` | Currency | — | Aggregate variance for all other payment methods. |
| Variance Journal Entry | `custom_variance_journal_entry` | Link → Journal Entry | — | Journal Entry created by session management when variance GL posting is enabled. |

## POS Secret Key

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Biometric Enabled | `custom_biometric_enabled` | Check | 0 | Set by `coale_pos.api.biometric_auth` when WebAuthn credentials are registered. |
| Biometric Credentials (JSON) | `custom_biometric_credentials` | Password | — | Encrypted credential blob from the WebAuthn API. Managed by the backend; do not edit manually. |

## Item Price

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Global Item Pricing | `custom_coale_pos_pricing` | Link → Global Item Pricing | — | Back-link to the `Global Item Pricing` document that created this price entry. |

## Territory

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Price List | `custom_price_list` | Table → Territory Price Lists | — | Price lists applicable to customers in this territory. See [Territory Price Lists](./territory-price-lists.md). |
| Parent Warehouse | `custom_parent_warehouse` | Link → Warehouse | — | Warehouse associated with this territory. Used by stock alert queries. |

## Coale POS Settings (custom field additions)

Two fields are added to the `Coale POS Settings` DocType itself via the fixture (in addition to the core fields defined in the DocType JSON):

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Return Policy (Days) | `return_policy_days` | Int | 30 | Maximum days after purchase to allow a return. See [Coale POS Settings](./coale-pos-settings.md). |
| Return Reasons | `return_reasons` | Small Text | — | Newline-separated list of return reason options shown in the return flow. |
