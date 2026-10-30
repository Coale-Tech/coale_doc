---
title: API — Pricing & Offers
order: 53
---

Pricing, promotions, loyalty, gift cards, store credit, customer credit, contactless payments, and AI recommendations. Source files: `pricing.py`, `pricing_rules.py`, `offers.py`, `coupon.py`, `loyalty.py`, `gift_card.py`, `store_credit.py`, `customer_credit.py`, `contactless_payment.py`, `ai_recommendations.py`.

## pricing.py

Global Item Pricing — the margin-based price-setting workflow that starts from Purchase Receipts.

### `get_pricing_settings`
`coale_pos.api.pricing.get_pricing_settings() → dict`

Returns the current Global Item Pricing settings from `Coale POS Settings`.

### `get_available_purchase_receipts`
`coale_pos.api.pricing.get_available_purchase_receipts(supplier, from_date, to_date) → list`

Lists submitted Purchase Receipts that have not yet been fully priced.

### `get_items_from_purchase_receipt`
`coale_pos.api.pricing.get_items_from_purchase_receipt(receipt_name) → list`

Returns items from a Purchase Receipt with their landed cost and current selling price, ready for margin entry.

### `get_items_by_filter`
`coale_pos.api.pricing.get_items_by_filter(item_group, brand, supplier, limit) → list`

Ad-hoc item filter for the pricing screen.

### `get_brands`
`coale_pos.api.pricing.get_brands() → list`

Returns all item brands for the pricing filter.

### `get_item_groups`
`coale_pos.api.pricing.get_item_groups() → list`

Returns all item groups for the pricing filter.

### `get_buying_price_lists`
`coale_pos.api.pricing.get_buying_price_lists() → list`

Returns buying price lists for the purchase receipt lookup.

### `get_brands_from_purchase_receipt`
`coale_pos.api.pricing.get_brands_from_purchase_receipt(receipt_name) → list`

Returns the distinct brands present in a given Purchase Receipt.

### `save_global_pricing`
`coale_pos.api.pricing.save_global_pricing(items, price_list, effective_date) → dict`

Saves a set of selling prices to `Item Price` records. Creates or updates a `Global Item Pricing` document to track the pricing run. Requires System Manager or POS Manager.

### `get_item_pricing_for_pos`
`coale_pos.api.pricing.get_item_pricing_for_pos(pos_profile) → dict`

Returns the current selling prices for all POS items, respecting territory and customer price list overrides.

### `calculate_selling_prices`
`coale_pos.api.pricing.calculate_selling_prices(items, margin_type, margin_value) → list`

Calculates suggested selling prices from buying prices given a margin type (`Percentage` or `Fixed Amount`) and value.

---

## pricing_rules.py

### `apply_pricing_rules_to_cart`
`coale_pos.api.pricing_rules.apply_pricing_rules_to_cart(cart_data, pos_profile, customer) → dict`

Evaluates all active ERPNext Pricing Rules against the current cart. Returns modified item rates, discounts, free items, and the list of applied rule names.

### `get_applicable_pricing_rules`
`coale_pos.api.pricing_rules.get_applicable_pricing_rules(pos_profile, customer, items) → list`

Returns pricing rules that match the given profile, customer, and item list — without applying them.

### `get_pricing_rules_for_offline`
`coale_pos.api.pricing_rules.get_pricing_rules_for_offline(company) → list`

Returns all active pricing rules serialised for the offline IndexedDB cache.

### `check_pricing_rule_applicability`
`coale_pos.api.pricing_rules.check_pricing_rule_applicability(rule_name, cart_data, customer) → dict`

Checks whether a specific pricing rule applies to the given cart and customer.

---

## offers.py

Coale POS Offers are app-specific promotional rules (separate from ERPNext Pricing Rules).

### `get_offers`
`coale_pos.api.offers.get_offers(pos_profile) → list`

Returns all active `Coale POS Offer` records applicable to the profile.

### `apply_offer_to_cart`
`coale_pos.api.offers.apply_offer_to_cart(offer_name, cart_data) → dict`

Applies a specific offer to the cart and returns the modified cart with discount/free-item additions.

---

## coupon.py

### `validate_coupon`
`coale_pos.api.coupon.validate_coupon(coupon_code, pos_profile, customer, cart_total) → dict`

Validates a coupon code: checks existence, active status, expiry, usage limit, minimum order, and customer eligibility. Returns `{"valid": bool, "discount": {...}, "message": "..."}`.

### `apply_coupon_to_cart`
`coale_pos.api.coupon.apply_coupon_to_cart(coupon_code, cart_data, pos_profile, customer) → dict`

Applies the coupon discount to the cart and returns updated totals.

### `mark_coupon_used`
`coale_pos.api.coupon.mark_coupon_used(coupon_code, invoice_name) → dict`

Increments the coupon's `used_count` and records the invoice link. Called after the invoice is submitted.

### `unmark_coupon_used`
`coale_pos.api.coupon.unmark_coupon_used(coupon_code, invoice_name) → dict`

Decrements `used_count` when the invoice is cancelled.

### `get_available_coupons`
`coale_pos.api.coupon.get_available_coupons(pos_profile, customer) → list`

Returns coupons that the customer is eligible for, for display in the offers panel.

---

## loyalty.py

### `get_customer_loyalty_details`
`coale_pos.api.loyalty.get_customer_loyalty_details(customer) → dict`

Returns the customer's enrolled loyalty program, current point balance, and redemption value.

### `calculate_loyalty_points_earned`
`coale_pos.api.loyalty.calculate_loyalty_points_earned(customer, invoice_total, loyalty_program) → dict`

Pre-checkout: computes how many points the customer will earn for the sale.

### `validate_loyalty_redemption`
`coale_pos.api.loyalty.validate_loyalty_redemption(customer, points_to_redeem, loyalty_program) → dict`

Validates that the customer has enough points and the redemption meets minimum requirements.

### `get_redemption_factor`
`coale_pos.api.loyalty.get_redemption_factor(loyalty_program) → dict`

Returns the conversion rate: points per monetary unit, and monetary value per point.

### `get_loyalty_point_entries`
`coale_pos.api.loyalty.get_loyalty_point_entries(customer, limit) → list`

Returns the customer's loyalty point transaction history.

### `get_loyalty_programs`
`coale_pos.api.loyalty.get_loyalty_programs() → list`

Returns all active loyalty programs.

### `enroll_customer_in_loyalty_program`
`coale_pos.api.loyalty.enroll_customer_in_loyalty_program(customer, loyalty_program) → dict`

Enrolls the customer by setting `loyalty_program` on the Customer document.

---

## gift_card.py

### `create_gift_card`
`coale_pos.api.gift_card.create_gift_card(amount, customer, expiry_date, pos_profile) → dict`

Issues a new `Gift Card` document with the specified balance. Returns the gift card code. Requires `can_manage_gift_cards`.

### `check_balance`
`coale_pos.api.gift_card.check_balance(card_code) → dict`

Returns current balance, expiry date, and status of a gift card.

### `redeem`
`coale_pos.api.gift_card.redeem(card_code, amount, invoice_name) → dict`

Redeems up to `amount` from the gift card. Creates a `Gift Card Transaction` row. Returns remaining balance. Requires `can_redeem_gift_card`.

### `top_up`
`coale_pos.api.gift_card.top_up(card_code, amount, pos_profile) → dict`

Adds credit to an existing gift card. Requires `can_manage_gift_cards`.

### `get_all_gift_cards`
`coale_pos.api.gift_card.get_all_gift_cards(status, limit) → list`

Returns all gift cards, optionally filtered by status (`Active`, `Expired`, `Used`). Requires POS Manager.

---

## store_credit.py

### `issue_store_credit`
`coale_pos.api.store_credit.issue_store_credit(amount, customer, invoice_name, expiry_months) → dict`

Issues a `Store Credit` document with an auto-generated 8-character alphanumeric code. Default expiry: 12 months. Requires Store Credit create permission.

### `get_credit_balance`
`coale_pos.api.store_credit.get_credit_balance(code) → dict`

Returns balance, expiry, and status for a store credit code.

### `redeem_store_credit`
`coale_pos.api.store_credit.redeem_store_credit(code, amount, invoice_name) → dict`

Redeems store credit against an invoice. Requires `can_redeem_store_credit`.

---

## customer_credit.py

Handles customer overpayment credit (change that the customer chooses to leave on account).

### `get_customer_overpayment`
`coale_pos.api.customer_credit.get_customer_overpayment(customer) → dict`

Returns the customer's current credit balance from open Payment Entries.

### `apply_overpayment_to_invoice`
`coale_pos.api.customer_credit.apply_overpayment_to_invoice(customer, invoice_name, amount) → dict`

Applies the overpayment credit to a new invoice, reducing outstanding amount.

---

## contactless_payment.py

QR code and NFC payment integration for M-Pesa, bank, and card wallets.

### `generate_qr_payment`
`coale_pos.api.contactless_payment.generate_qr_payment(amount, invoice_name, payment_method, pos_profile) → dict`

Generates a payment QR code (e.g. M-Pesa paybill QR, bank transfer QR). Returns an image URL or data URI.

### `verify_qr_payment`
`coale_pos.api.contactless_payment.verify_qr_payment(payment_reference, invoice_name) → dict`  
`allow_guest=True`

Callback from the payment gateway to verify and confirm a QR payment.

### `check_qr_payment_status`
`coale_pos.api.contactless_payment.check_qr_payment_status(payment_reference) → dict`

Polls the status of an initiated QR payment.

### `initiate_nfc_payment`
`coale_pos.api.contactless_payment.initiate_nfc_payment(amount, invoice_name, payment_method) → dict`

Initiates an NFC (tap-to-pay) payment session with the connected IoT device.

### `nfc_payment_callback`
`coale_pos.api.contactless_payment.nfc_payment_callback(device_id, transaction_data) → dict`  
`allow_guest=True`

Callback endpoint for the NFC reader device. Records the transaction and marks the invoice payment.

### `check_nfc_payment_status`
`coale_pos.api.contactless_payment.check_nfc_payment_status(transaction_id) → dict`

Polls the status of an NFC payment.

### `get_payment_capabilities`
`coale_pos.api.contactless_payment.get_payment_capabilities(pos_profile) → dict`

Returns the contactless payment methods supported by the profile's IoT device configuration.

---

## ai_recommendations.py

### `get_recommendations`
`coale_pos.api.ai_recommendations.get_recommendations(cart_items, customer, limit) → dict`

Returns product recommendations based on the current cart items and customer purchase history. Uses a heuristic engine with a 15-minute Redis cache. Falls back to frequency-based recommendations when sales history is thin.

Permission: Item read.  
Returns: `{"success": true, "recommendations": [{item_code, item_name, reason, source, price, image}], "cached": bool}`.

### `get_sales_insights`
`coale_pos.api.ai_recommendations.get_sales_insights(days) → dict`

Returns a plain-text AI summary of sales patterns for the past `days` days: total orders, revenue, average order value, top 5 items, and peak hours.

Permission: Sales Invoice read.  
Returns: `{"success": true, "summary": "...", "ai_powered": bool}`.

`ai_powered` is `true` when `call_openrouter` succeeded (i.e. an `openrouter_api_key` is configured in Coale POS Settings and the API call returned a response). It is `false` in the statistical fallback path (no key, network error, or quota exceeded). The flag accurately reflects whether an LLM produced the summary.
