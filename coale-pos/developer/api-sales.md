---
title: API — Sales
order: 51
---

Sales-facing API methods: item lookup, invoice creation, order management, past orders, exchanges, receipts, serial/batch, and product bundles. Source files: `coale_pos/api/pos.py`, `order_api.py`, `past_orders.py`, `exchange.py`, `checkout.py`, `print.py`, `serial_batch.py`, `bundles.py`.

## pos.py

### `get_pos_items`
`coale_pos.api.pos.get_pos_items(**kwargs)`

Returns the item catalogue for a POS session, optimised with JOINs to avoid N+1 queries.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `search` | str | `''` | Full-text search on item name and code |
| `item_group` | str | `''` | Filter to a single item group |
| `barcode` | str | `''` | Look up by barcode |
| `limit` | int | `50` | Page size |
| `start` | int | `0` | Pagination offset |
| `warehouse` | str | `''` | Warehouse for stock qty; falls back to POS Profile warehouse |
| `include_stock` | bool | `True` | Include `stock_qty` in response |
| `price_list` | str | `''` | Price list for rates |
| `pos_profile` | str | `''` | POS Profile name (required for permission check) |
| `item_codes` | str | `''` | Comma-separated list of specific item codes |
| `variant_of` | str | `''` | Template item; returns only its variants |

Permission: `require_pos_access(pos_profile)`.  
Returns: `{"success": true, "items": [...], "total": int}`.

---

### `lookup_barcode`
`coale_pos.api.pos.lookup_barcode(barcode, pos_profile, warehouse, price_list)`

Single barcode lookup. Returns the matched item with stock and price, or `{"success": false}` if not found.

---

### `get_item_groups`
`coale_pos.api.pos.get_item_groups(pos_profile)`

Returns the item groups applicable to the given POS Profile (filtered by the profile's item group list).

---

### `search_customers`
`coale_pos.api.pos.search_customers(search_term, limit, pos_profile)`

Searches customer name, mobile, email, and tax ID. Returns matching customers with loyalty status.

---

### `get_customer_price_list`
`coale_pos.api.pos.get_customer_price_list(customer, pos_profile)`

Returns the customer's default price list (from the Customer master's `default_price_list` field). Falls back to the POS Profile price list.

---

### `create_customer`
`coale_pos.api.pos.create_customer(customer_name, mobile_no, email, territory, customer_group, tax_id, pos_profile)`

Creates a new Customer document. Requires `can_manage_customers` capability. Returns `{"success": true, "customer": "<name>"}`.

---

### `get_customer_stats`
`coale_pos.api.pos.get_customer_stats(customer)`

Returns lifetime purchase count, total spend, last purchase date, and loyalty point balance for a customer.

---

### `get_recent_customers`
`coale_pos.api.pos.get_recent_customers(pos_profile, limit)`

Returns recently-served customers for the quick-select panel.

---

### `create_pos_invoice`
`coale_pos.api.pos.create_pos_invoice(invoice_data)`

The core checkout method. Creates and submits a Sales Invoice from the cart payload.

Key fields in `invoice_data`:

| Field | Type | Description |
|---|---|---|
| `pos_profile` | str | Required |
| `customer` | str | Customer name |
| `items` | list | `[{item_code, qty, rate, discount_percentage, ...}]` |
| `payments` | list | `[{mode_of_payment, amount}]` |
| `offline_id` | str | UUID for idempotency; prevents duplicate invoices on retry |
| `coupon_code` | str | Applied coupon (validated server-side before submission) |
| `loyalty_points` | float | Points to redeem |
| `discount_amount` | float | Manual discount amount |
| `additional_discount_percentage` | float | Manual discount percent |
| `sales_person` | str | Sales person link |

Permission: `frappe.has_permission("Sales Invoice", "create")` + `require_pos_access` + `check_permission("can_process_payment")`.  
Returns: `{"success": true, "invoice_name": "SINV-...", "grand_total": float, "total_taxes": float}`.

**Idempotency:** If `offline_id` matches an existing invoice, returns the existing invoice without creating a duplicate.

---

### `get_outstanding_invoices`
`coale_pos.api.pos.get_outstanding_invoices(customer, pos_profile, limit)`

Lists submitted POS invoices with `outstanding_amount > 0`. Used for split-payment or on-account scenarios.

---

### `complete_outstanding_payment`
`coale_pos.api.pos.complete_outstanding_payment(invoice_name, payment_data)`

Creates and submits a Payment Entry against an outstanding Sales Invoice. Requires `can_process_payment`.

---

### `get_invoice_details`
`coale_pos.api.pos.get_invoice_details(invoice_name)`

Returns full invoice details including items, payments, taxes, and linked eTIMS data.

---

### `get_payment_methods`
`coale_pos.api.pos.get_payment_methods(pos_profile)`

Returns the payment modes configured on the POS Profile.

---

### `get_pos_profiles`
`coale_pos.api.pos.get_pos_profiles()`

Returns all POS Profiles the current user is assigned to.

---

### `get_pos_profile_details`
`coale_pos.api.pos.get_pos_profile_details(pos_profile)`

Returns the full POS Profile document including warehouse, price list, payment methods, and all custom settings.

---

### `get_stock_for_items`
`coale_pos.api.pos.get_stock_for_items(item_codes, warehouse)`

Batch stock check for a list of item codes. Returns `{item_code: stock_qty}` dict.

---

### `validate_stock_availability`
`coale_pos.api.pos.validate_stock_availability(items, warehouse)`

Pre-checkout validation that all cart items have sufficient stock. Returns per-item status.

---

### `get_sales_commission_report`
`coale_pos.api.pos.get_sales_commission_report(pos_profile, from_date, to_date, sales_person)`

Returns commission-relevant sales data per sales person for the period.

---

### `get_customer_addresses`
`coale_pos.api.pos.get_customer_addresses(customer)`

Returns all addresses linked to the customer.

---

### `get_customer_payment_terms`
`coale_pos.api.pos.get_customer_payment_terms(customer)`

Returns the customer's payment terms template.

---

### `get_pos_custom_fields`
`coale_pos.api.pos.get_pos_custom_fields(pos_profile)`

Returns the custom field definitions configured on the POS Profile for display in the POS form.

---

### `get_current_user_sales_person`
`coale_pos.api.pos.get_current_user_sales_person()`

Returns the Sales Person linked to the current Frappe user.

---

## order_api.py

Manages the **Order Mode** workflow (table/queue orders that are created as drafts, held, and later finalised at checkout).

### `call_attendant`
`coale_pos.api.order_api.call_attendant(order_name, table_number)`

Sends a realtime alert to the floor staff that a table requires attention.

### `create_pos_order`
`coale_pos.api.order_api.create_pos_order(order_data)`

Creates a draft Sales Invoice representing an active order. Returns `{"success": true, "order_name": "SINV-DRAFT-..."}`.

### `get_pending_orders`
`coale_pos.api.order_api.get_pending_orders(pos_profile, status, limit)`

Returns draft orders for the profile. Status filter: `Draft`, `In Progress`, etc.

### `get_order_details`
`coale_pos.api.order_api.get_order_details(order_name)`

Full order document including items and current status.

### `finalize_order`
`coale_pos.api.order_api.finalize_order(order_name, payments)`

Submits a draft order as a completed POS invoice with payment.

### `void_order`
`coale_pos.api.order_api.void_order(order_name, reason)`

Cancels a draft order. Requires appropriate permission.

### `print_order_ticket`
`coale_pos.api.order_api.print_order_ticket(order_name)`

Returns HTML for a kitchen/order ticket print.

### `update_order_items`
`coale_pos.api.order_api.update_order_items(order_name, items)`

Updates the item list on a draft order.

---

## past_orders.py

### `get_past_orders`
`coale_pos.api.past_orders.get_past_orders(pos_profile, from_date, to_date, customer, limit, offset)`

Returns submitted POS invoices for the profile with pagination. Requires `can_view_past_orders`.

### `get_order_details`
`coale_pos.api.past_orders.get_order_details(invoice_name)`

Full invoice detail including items, payments, eTIMS status. Used by the Past Orders screen.

### `check_return_policy`
`coale_pos.api.past_orders.check_return_policy(invoice_name)`

Validates whether a return is allowed: checks return window days (from Coale POS Settings), whether invoice is already returned, and whether partial returns are possible.

### `get_return_reasons`
`coale_pos.api.past_orders.get_return_reasons()`

Returns the configured return reason options.

### `create_return_invoice`
`coale_pos.api.past_orders.create_return_invoice(invoice_name, items, reason, payments)`

Creates and optionally submits a Sales Invoice return (negative qty). Requires `can_process_return`. Returns `{"success": true, "return_invoice": "SINV-..."}`.

### `get_return_analytics`
`coale_pos.api.past_orders.get_return_analytics(pos_profile, from_date, to_date)`

Aggregate return stats (count, total value, top return reasons).

### `delete_invoice`
`coale_pos.api.past_orders.delete_invoice(invoice_name)`

Deletes a draft (un-submitted) POS invoice. Requires System Manager or POS Manager role.

---

## exchange.py

### `process_exchange`
`coale_pos.api.exchange.process_exchange(exchange_data)`

Processes a product exchange as two atomic operations:

1. Creates a credit note (return) for the returned items.
2. Creates a new sales invoice for the exchanged items.
3. Settles the net difference via payment entries if the new items cost more than the return.

Requires `can_process_return`.

`exchange_data` fields: `customer`, `pos_profile`, `return_against` (original invoice), `return_items`, `new_items`, `payments`, `return_reason`.

Returns: `{"success": true, "credit_note_name": ..., "sales_invoice_name": ..., "settlement": {...}}`.

---

## checkout.py

### `get_checkout_totals`
`coale_pos.api.checkout.get_checkout_totals(cart_data, pos_profile)`

Pre-checkout tax and total calculation. Returns line-level and aggregate tax breakdown without creating a document. Used by the payment dialog to show exact amounts before the cashier enters payment.

### `get_tax_settings_cache`
`coale_pos.api.checkout.get_tax_settings_cache(pos_profile)`

Returns the tax template linked to the POS Profile for use by the offline tax estimator.

### `preview_item_taxes`
`coale_pos.api.checkout.preview_item_taxes(item_code, rate, qty, pos_profile)`

Returns the tax amounts for a single item. Used for real-time tax preview in the cart.

---

## print.py

### `get_receipt_html`
`coale_pos.api.print.get_receipt_html(invoice_name, print_format, letterhead)`

Renders the receipt HTML using `frappe.get_print`. Resolves the print format from the invoice's POS Profile (so eTIMS invoices get the fiscal receipt). Requires Sales Invoice read.

### `get_receipt_content`
`coale_pos.api.print.get_receipt_content(invoice_name, output_type, print_format, letterhead)`

Returns receipt content in the requested `output_type` (`html`, `pdf`, `text`). Used by `printService.js` for hardware printing.

### `get_receipt_pdf`
`coale_pos.api.print.get_receipt_pdf(invoice_name, print_format, letterhead)`

Returns a base64-encoded PDF blob.

### `send_receipt_to_printer`
`coale_pos.api.print.send_receipt_to_printer(invoice_name, printer_name, print_format)`

Sends the receipt to a named network printer (via Frappe's print server integration).

### `email_receipt`
`coale_pos.api.print.email_receipt(invoice_name, email, print_format)`

Emails the receipt PDF to the specified address.

### `send_receipt_sms`
`coale_pos.api.print.send_receipt_sms(invoice_name, mobile)`

Sends a receipt summary SMS via the Frappe SMS integration.

### `get_session_summary_html`
`coale_pos.api.print.get_session_summary_html(session_name)`

Renders the session closing summary for print.

### `get_session_summary_content`
`coale_pos.api.print.get_session_summary_content(session_name, output_type)`

Session summary in HTML, PDF, or text.

### `get_available_print_formats`
`coale_pos.api.print.get_available_print_formats()`

Lists all active Print Format documents with `ref_doctype = Sales Invoice`.

### `get_receipt_data`
`coale_pos.api.print.get_receipt_data(invoice_name)`

Returns the raw data dict used to populate receipt templates.

### `get_pos_print_format`
`coale_pos.api.print.get_pos_print_format(pos_profile)`

Returns the print format name configured on the POS Profile.

### `get_etims_signing_status`
`coale_pos.api.print.get_etims_signing_status(invoice_name)`

Returns whether the invoice has been signed by KRA eTIMS and the assigned `custom_cu_invoice_number`.

---

## serial_batch.py

### `get_item_serial_batch_info`
`coale_pos.api.serial_batch.get_item_serial_batch_info(item_code, warehouse)`

Returns whether an item requires serial numbers, batch numbers, or both.

### `get_available_serial_nos`
`coale_pos.api.serial_batch.get_available_serial_nos(item_code, warehouse, limit)`

Lists available serial numbers for the item.

### `get_available_batches`
`coale_pos.api.serial_batch.get_available_batches(item_code, warehouse)`

Lists batches with available qty and expiry dates.

### `suggest_batch_for_item`
`coale_pos.api.serial_batch.suggest_batch_for_item(item_code, qty, warehouse)`

Suggests the best batch using FEFO (first-expiry-first-out) logic.

### `validate_serial_batch_selection`
`coale_pos.api.serial_batch.validate_serial_batch_selection(item_code, serial_nos, batch_no, qty, warehouse)`

Pre-submission validation of the selected serial numbers and batch against warehouse stock.

### `get_items_requiring_serial_batch`
`coale_pos.api.serial_batch.get_items_requiring_serial_batch(item_codes, warehouse)`

Batch check: for a list of item codes, returns which ones require serial/batch input.

---

## bundles.py

Product Bundle support (a bundle is an ERPNext `Product Bundle` document that defines a set of component items).

### `get_product_bundle`
`coale_pos.api.bundles.get_product_bundle(bundle_item_code)`

Returns the bundle definition: parent item and component items with quantities.

### `expand_bundle_for_cart`
`coale_pos.api.bundles.expand_bundle_for_cart(bundle_item_code, qty, warehouse, price_list)`

Expands a bundle into its components with individual rates and stock levels.

### `get_bundles_for_offline`
`coale_pos.api.bundles.get_bundles_for_offline()`

Returns all active product bundles for the offline cache.

### `check_bundle_stock`
`coale_pos.api.bundles.check_bundle_stock(bundle_item_code, qty, warehouse)`

Checks whether the warehouse has enough components to fulfil the requested bundle quantity.

### `get_bundle_items_list`
`coale_pos.api.bundles.get_bundle_items_list(item_codes)`

Returns bundle expansion for multiple bundle item codes in a single call.

### `create_packed_items_for_invoice`
`coale_pos.api.bundles.create_packed_items_for_invoice(invoice_name, bundle_items)`

Adds the packed item child table entries to an existing draft Sales Invoice.
