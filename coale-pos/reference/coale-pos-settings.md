---
title: Coale POS Settings
order: 10
---

`Coale POS Settings` is the site-wide configuration for Coale POS. It is a Single DocType — one record, named `Coale POS Settings`, opened at `/app/coale-pos-settings` or from the **POS Dashboard** workspace sidebar. The record is created automatically on install.

![Coale POS Settings form showing General Settings and Offline Mode sections](../images/coale-pos-settings-01-general.png)

Changes are cached and propagated to the frontend on the next sync. The `on_update` hook calls `coale_pos.api.cache.invalidate_settings_cache` to clear the server-side cache immediately.

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | Yes |
| Submittable | No |
| Track Changes | Yes |
| Named | `Coale POS Settings` (fixed) |

## Fields

The table below lists every non-structural field (Section Breaks and Column Breaks are omitted). The **Used by** column cites the API or frontend code that reads the field. Fields marked "Not read" exist in the schema but have no code consumers; changing them has no runtime effect.

### General Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Barcode Input Field | `enable_barcode_field` | Check | 1 | Frontend `pos.js` store: shows/hides the keyboard-wedge barcode text input in the item grid. Overridden per-profile by `custom_enable_barcode_field` on POS Profile. |
| Enable Camera Scanner | `enable_camera_scanner` | Check | 1 | Frontend: shows/hides the camera scan button. |
| Default Print Method | `default_print_method` | Select (`Browser`, `Thermal`) | Browser | `coale_pos.api.print.*`: fallback when the POS Profile's `custom_print_method` is blank. |
| Thermal Printer URL | `thermal_printer_url` | Data | — | `coale_pos.api.print.*`: ESC/POS HTTP endpoint. Required when **Default Print Method** is `Thermal`. Validation in `CoalePOSSettings.validate()` throws if empty when method is Thermal. |
| Enable Kenya eTIMS Integration | `enable_etims_integration` | Check | 0 | `is_etims_integration_enabled()`: gates all eTIMS-related features. The toggle can only be turned on when `kenya_etims_compliance` is installed **and** has the required schema fields (Account, eTIMS Settings, POS Profile, Sales Invoice). See [Enabling eTIMS](../workflows/enabling-etims.md). |

### Offline Mode Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Offline Mode | `offline_mode_enabled` | Check | 1 | Frontend `offline.js` store: activates IndexedDB queue; when off, the UI operates online-only. |
| Maximum Offline Days | `max_offline_days` | Int | 7 | Frontend: hard stop after this many days offline — prevents new sales until sync completes. |
| Warning After Days | `warning_offline_days` | Int | 5 | Frontend: shows a yellow banner after this many days without a successful sync. |
| Auto-Sync Interval (minutes) | `sync_interval_minutes` | Int | 15 | Frontend `offline.js`: interval timer for automatic sync when online. |
| Allow Negative Stock Approval | `allow_negative_stock_approval` | Check | 1 | `coale_pos.api.approvals.*`: when on, managers can approve sales that would result in negative stock. |

### Receipt Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Receipt Header | `receipt_header` | Small Text | — | `coale_pos.api.print.*` and the receipt template: text printed above the line items. |
| Receipt Footer | `receipt_footer` | Small Text | — | Receipt template: text printed below the totals (e.g. "Thank you for shopping with us!"). |
| Show Item Code on Receipt | `show_item_code_on_receipt` | Check | 0 | Receipt template: adds the item code column. |
| Show Tax Breakdown on Receipt | `show_tax_breakdown` | Check | 1 | Receipt template: shows a VAT / tax summary line. |

### Security Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Secret Key Authentication | `enable_secret_key_authentication` | Check | 0 | Frontend and `coale_pos.api.secret_key_auth_api.*`: master switch for PIN prompts. When off, all `require_auth_for_*` flags are ignored. |
| Authentication Timeout (minutes) | `auth_timeout_minutes` | Int | 3 | Frontend: valid PIN session duration before re-entry is required. |
| QR Payment Webhook Secret | `qr_payment_webhook_secret` | Password | — | `coale_pos.api.contactless_payment.*`: HMAC secret to verify QR payment confirmation callbacks. Without it, anyone with a QR code URL could mark a payment as complete. |

### Operation Security Settings section

These flags gate specific cashier-UI actions behind a PIN prompt. They are only evaluated when `enable_secret_key_authentication` is on.

| Label | Fieldname | Type | Default |
|---|---|---|---|
| Require Secret Key for Discounts | `require_auth_for_discounts` | Check | 0 |
| Require Secret Key for Voids | `require_auth_for_voids` | Check | 0 |
| Require Secret Key for Returns | `require_auth_for_returns` | Check | 0 |
| Require Secret Key for Clear Cart | `require_auth_for_clear_cart` | Check | 0 |
| Require Secret Key for Return Mode | `require_auth_for_return_mode` | Check | 0 |
| Require Secret Key for Session Close | `require_auth_for_session_close` | Check | 0 |

### Return Policy Settings section (custom field)

These fields are added by the `Coale POS Settings` custom field fixture.

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Return Policy (Days) | `return_policy_days` | Int | 30 | `coale_pos.api.past_orders.*`: maximum days after purchase to allow a return. 0 disables the age check. |
| Return Reasons | `return_reasons` | Small Text | — | Frontend: pre-fills the return reason dropdown with one reason per line. If empty, built-in defaults are used. |

### Order Management Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Order Mode | `enable_order_mode` | Check | 0 | Frontend `pos.js`: shows the "Save as Order" button in the cart; enables draft invoice creation without payment. |
| Sales Person Role | `sales_person_role` | Link → Role | POS Sales Person | `coale_pos.api.order_api.*`: the role that can create orders. |
| Cashier Role | `cashier_role` | Link → Role | POS Cashier | `coale_pos.api.order_api.*`: the role that can finalise orders and process payments. |
| Enable Order Notifications | `enable_order_notifications` | Check | 1 | Frontend: sends realtime WebSocket notifications to cashiers when orders are created by sales persons. |
| Allow Taking Payments When Making Order | `allow_payment_on_order` | Check | 0 | Frontend: when on, the payment dialog opens at order creation time so payment modes can be pre-recorded on the draft. Visible only when `enable_order_mode` is on. |
| Auto-Print Receipt on Submit | `auto_print_receipt_on_submit` | Check | 1 | Frontend: triggers automatic print immediately after invoice submission. When off, cashier must click Print Receipt. |

### Order Printing Settings section

Visible only when `enable_order_mode` is on.

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Order Printing | `enable_order_printing` | Check | 1 | Frontend: prints an order ticket when a new order is created. |
| Order Print Format | `order_print_format` | Link → Print Format | — | `coale_pos.api.print.*`: print format used for order tickets. |

### Global Item Pricing Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Global Item Pricing | `enable_global_pricing` | Check | 1 | `coale_pos.api.pricing.*`, `coale_pos.api.purchase_pricing.*`: master switch for the cost-based pricing module. |
| Show Pricing Panel in POS | `show_pricing_panel` | Check | 0 | Frontend: shows a side panel in the cashier UI with buying price and all selling price tiers. Visible only when `enable_global_pricing` is on. |
| Auto-Create Pricing on Purchase Receipt | `auto_create_pricing_on_purchase` | Check | 1 | `coale_pos.api.purchase_pricing.on_purchase_receipt_submit`: creates a draft `Global Item Pricing` when a Purchase Receipt with new or repriced items is submitted. |
| Default Tax Rate (%) | `default_tax_rate` | Float | 16 | `coale_pos.api.pricing.*`: tax rate applied when calculating selling prices from cost. |
| Round Prices to Nearest | `round_to_nearest` | Select (``, `5`, `10`, `50`, `100`) | (none) | `coale_pos.api.pricing.*`: rounds calculated prices to the chosen increment. |
| Minimum Selling Price List | `minimum_price_list` | Link → Price List | — | `coale_pos.api.pricing.*`: the price list where the minimum selling tier is written. |
| Retail Selling Price List | `retail_price_list` | Link → Price List | — | The price list for retail/standard selling prices. |
| Enable Maximum Price | `enable_maximum_price` | Check | 0 | Frontend and pricing API: adds a third (maximum) selling price tier. |
| Maximum Selling Price List | `maximum_price_list` | Link → Price List | — | Visible only when `enable_maximum_price` is on. |

### Tax Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Default Tax Template | `default_tax_template` | Link → Sales Taxes and Charges Template | — | `coale_pos.api.pos.*`: applied to invoices when the POS Profile has no tax template. |
| Pricing Mode | `pricing_mode` | Select (`Tax Inclusive`, `Tax Exclusive`) | Tax Inclusive | `coale_pos.api.pricing.*`: whether prices in the price list already include VAT (inclusive) or tax is added on top at checkout (exclusive). |
| Fallback Tax Rate (%) | `fallback_tax_rate` | Float | 16 | `coale_pos.api.tax.*`: used in offline mode when the tax template is unavailable. |

### Default Margins section

Used by the Global Item Pricing module when calculating prices from cost.

| Label | Fieldname | Type | Default |
|---|---|---|---|
| Default Minimum Margin (%) | `default_minimum_margin` | Float | 10 |
| Default Retail Margin (%) | `default_retail_margin` | Float | 25 |
| Default Maximum Margin (%) | `default_maximum_margin` | Float | 15 (only when `enable_maximum_price` is on) |

### AI & ML Settings section

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable AI Recommendations | `enable_ai_recommendations` | Check | 0 | `coale_pos.api.ai_recommendations.*`: shows AI-suggested products in the cart panel. |
| OpenRouter API Key | `openrouter_api_key` | Password | — | `coale_pos.api.ai_recommendations.*`: key from openrouter.ai. If empty, the engine uses SQL-only collaborative filtering. Visible only when `enable_ai_recommendations` is on. |
| AI Model | `ai_model` | Select | `meta-llama/llama-3.1-8b-instruct:free` | `coale_pos.api.ai_recommendations.*`: OpenRouter model for LLM-enhanced recommendations. Options: `meta-llama/llama-3.1-8b-instruct:free`, `google/gemma-2-9b-it:free`, `mistralai/mistral-7b-instruct:free`. |
| Enable ML Models | `enable_ml_models` | Check | 0 | `coale_pos.api.ml_engine.*`: enables SQL-based collaborative filtering and customer segmentation without external API calls. |

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | ✅ |
| POS Manager | ✅ | ✅ | — | — |
| POS Cashier | ✅ | — | — | — |
| POS Sales Person | ✅ | — | — | — |

(The Single DocType has one record; create/delete are not meaningful in practice.)

## Controller behaviour

`CoalePOSSettings.validate()` enforces two rules:

1. If `enable_etims_integration` is on and `is_etims_integration_available()` returns false (because the optional app or required schema fields are missing), it throws: *"Kenya eTIMS Integration requires kenya_etims_compliance app with all required custom fields"*.
2. If `default_print_method == "Thermal"` and `thermal_printer_url` is blank, it throws: *"Thermal Printer URL is required when using Thermal print method"*.

## eTIMS enable toggle

The `enable_etims_integration` field is described in depth in [Enabling eTIMS](../workflows/enabling-etims.md). This reference page summarises it as: a master switch that, when on, causes the checkout flow to call the `kenya_etims_compliance` signing API for each submitted invoice from an eTIMS-enabled POS Profile.
