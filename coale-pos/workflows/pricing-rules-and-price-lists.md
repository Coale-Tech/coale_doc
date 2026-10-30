---
title: Pricing Rules and Price Lists
order: 170
---

Coale POS uses ERPNext's native **Pricing Rule** system as the first and primary pricing layer. Pricing Rules evaluate automatically against each cart item and can provide percentage discounts, fixed discounts, or free items. They also back **Coupon Codes** when a code-triggered discount is needed. The `PricingPanel` in the Desk-side Pricing management page and `pricing_rules.py` coordinate how rules are fetched, cached for offline, and applied.

## How Pricing Rules fit into the full pricing pipeline

Full order of price determination per cart line:

1. **Item Price lookup** — `get_latest_selling_price(item_code, price_list, date)` resolves the base rate from the `Item Price` table (latest valid row for the price list).
2. **ERPNext Pricing Rules** — `apply_pricing_rules_to_cart` wraps `erpnext.accounts.doctype.pricing_rule.utils.get_pricing_rules` to apply the highest-priority applicable rule per item. This can produce a `discount_percentage`, `discount_amount`, `rate`, or a free item.
3. **Coale POS Offers** — applied additionally on top of the post-rule price (see [Offers and Coupons](offers-and-coupons.md)).
4. **Coupon Codes** — applied independently of Offers (see [Offers and Coupons](offers-and-coupons.md)).
5. **Manual discount** — cashier-level discount, if the cashier has the `can_apply_discount` permission.

## Price list resolution

`apply_pricing_rules_to_cart` in `pricing_rules.py` resolves the effective price list in this order (first non-empty wins):

1. `Customer.default_price_list`
2. `Customer Group.default_price_list` (if customer is set and has a group)
3. POS Profile's `selling_price_list`
4. Selling Settings global default

This means a customer with a specific price list (e.g. Wholesale Selling) always gets their price list, regardless of the POS Profile default.

## Applying Pricing Rules at checkout

![Pricing Rule list showing PRLE-0001 in the POS Dashboard](../images/pricing-rules-01-list.png)

![Pricing Rule form for PRLE-0001: 10% Discount Percentage on all transactions](../images/pricing-rules-02-form.png)


### Automatic application

When items are added to the cart, the POS frontend calls `coale_pos.api.pricing_rules.apply_pricing_rules_to_cart`:

```
items, customer, pos_profile, transaction_date, coupon_code, company
```

For each item, it constructs an `args` dict and calls `get_pricing_rules(args)` from ERPNext. If a rule matches, it extracts:

- `discount_percentage` → `applied_rate = original_rate × (1 − pct/100)`
- `discount_amount` → `applied_rate = original_rate − amount`
- `price_list_rate` or `rate` → used as the applied rate directly

`applied_rate = max(0, applied_rate)` ensures the rate is never negative.

Free items from `free_item_data` are collected separately and can be added to the invoice.

The return value includes:
```json
{
  "items": [{ "original_rate", "applied_rate", "discount_percentage", "pricing_rules", ... }],
  "free_items": [...],
  "applied_rules": ["PRLE-0001", ...],
  "coupon_applied": true/false,
  "total_discount": 59.40
}
```

### Multiple rules per item

ERPNext's `get_pricing_rules` returns a list. `pricing_rules.py` takes only `pricing_rules[0]` — the highest-priority rule. Other applicable rules are ignored for that item. ERPNext's own `apply_multiple_pricing_rules` field on the Pricing Rule controls whether multiple rules can stack within ERPNext itself, but the POS wrapper only ever processes the first returned rule.

> **Known limitation:** When `apply_multiple_pricing_rules` is enabled on a Pricing Rule, ERPNext may internally stack rules. The POS wrapper at `pricing_rules.py:142-148` extracts only the first element of the returned list and passes it on; downstream stacking by ERPNext (inside `get_pricing_rules` itself) may still apply.

## Offline caching of Pricing Rules

`get_pricing_rules_for_offline(last_sync)` provides a sync snapshot for the offline store:

- Fetches all active selling Pricing Rules (modified since `last_sync` if incremental).
- Fetches child rows from `Pricing Rule Item Code`, `Pricing Rule Item Group`, and `Pricing Rule Brand`.
- Fetches all `Customer Group` records for offline tier resolution.

Returns `{ rules, rule_items, customer_groups, last_updated }`.

The offline JavaScript store (`stores/pricing.js`) applies a simplified version of pricing rule matching locally when the POS is offline. Complex ERPNext-side conditions (like `is_cumulative`, `mixed_conditions`, per-customer restrictions) may not be fully honoured offline.

## Checking a specific rule

`check_pricing_rule_applicability(pricing_rule, item_code, qty, rate, customer, customer_group, transaction_date)` tests a single named rule against supplied parameters and returns `{ applicable, reason, discount, applied_rate }`. Useful for debugging why a rule is or is not applying.

Checks performed (in order):
1. Rule exists and is not disabled.
2. Date validity.
3. `min_qty` / `max_qty`.
4. `min_amt` / `max_amt` (on `qty × rate`).
5. Customer / Customer Group applicability.
6. Coupon-code-based gate (`coupon_code_based = 1` → not applicable without a coupon).

## Coupon Codes and Pricing Rules

An ERPNext Coupon Code is always linked to exactly one Pricing Rule (`Coupon Code.pricing_rule`). The `validate_coupon` API reads the rule's `rate_or_discount`, `discount_percentage`, `discount_amount`, or `rate` and exposes them to the frontend. The rule itself does not fire through `get_pricing_rules` on the item; instead `apply_coupon_to_cart` applies the discount independently against the displayed cart rates.

This means if a coupon-backed Pricing Rule also happens to be active without a coupon (i.e. `coupon_code_based = 0`), it can apply twice — once automatically through `get_pricing_rules` and once manually via the coupon. Guard against this by always setting `coupon_code_based = 1` on the rule when creating coupon codes.

## Territory Price Lists

The `Territory Price Lists` child table (custom fields on the `Territory` DocType, fieldname `custom_price_list`) holds per-territory price list assignments. It is defined and editable in Desk but is **not currently integrated** into price list resolution in `apply_pricing_rules_to_cart`.

What `apply_pricing_rules_to_cart` does with territory:
1. Resolves `customer.territory` from the Customer document.
2. Passes `territory` in the `args` dict to ERPNext's `get_pricing_rules`.
3. ERPNext's Pricing Rule engine uses this to check territory-level applicability conditions defined on the Pricing Rule itself (the `applicable_for = "Territory"` field on the Pricing Rule DocType).

This is distinct from the Coale-specific `territory_price_lists` feature. That custom child table — and any traversal of the territory tree to override the price list — is not wired into `apply_pricing_rules_to_cart` or any other server-side pricing function. A customer's territory does not currently change which price list their cart prices are pulled from; only `Customer.default_price_list`, `Customer Group.default_price_list`, or the POS Profile's `selling_price_list` do.

## PricingPanel (Desk)

The `PricingPanel` Vue component is a manager-facing tool for setting and reviewing item prices. It surfaces:

- A filter (by brand, item group, item code) to display current GIP-sourced prices from `get_item_pricing_for_pos`.
- A repricing workflow using `get_items_from_purchase_receipt` or `get_items_by_filter` to load items, then `save_global_pricing` to create and optionally submit a GIP.
- A price calculator showing the effect of different margins and tax rates via `calculate_selling_prices`.

The panel is shown in the POS Pricing management page, not in the cashier UI. Set `show_pricing_panel = 1` in Coale POS Settings to enable it.

## Purchase pricing (`purchase_pricing.py`)

`purchase_pricing.py` handles the **buying side** of repricing:

- Lists submitted Purchase Receipts with unpriced items.
- Fetches items from a specific PR (with `valuation_rate` as the buying cost).
- Supports creating a GIP with `price_type = "Buying"` and a buying price list, which writes buying `Item Price` records rather than selling prices.

Buying prices are informational for the POS selling flow but are used as the `standard_buying_price` input in GIP margin calculations.

## Worked example: How a cart item price is computed end-to-end

Setup:
- Item `DOCS-FLOUR-2KG`, Retail Selling price list rate: KES 210.00 (from the GIP submitted today).
- Pricing Rule `PRLE-0001`: 10% Discount Percentage on all transactions.
- Coale POS Offer `DOCS-Weekend Grocery Deal`: 15% off Groceries if cart ≥ KES 500.

Cashier adds 1× Maize Flour 2kg:

| Step | Action | Rate |
|---|---|---|
| 1. Item Price lookup | `get_latest_selling_price("DOCS-FLOUR-2KG", "Retail Selling", today)` | KES 210.00 |
| 2. Pricing Rule | PRLE-0001: 10% discount → `210 × 0.9` | KES 189.00 |
| 3. Offer | DOCS-Weekend Grocery Deal: 15% on qualifying total. At cart total = KES 594, discount = KES 89.10 applied as a cart-level deduction | Cart−KES 89.10 |
| 4. Coupon | DOCS-SAVE10: 10% off, distributed per-line. Flour share ≈ 189/594 × 59.40 = KES 18.90 | Line −KES 18.90 |

Effective flour rate at counter: KES 189.00 − share of offer deduction − share of coupon deduction.

## Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Pricing rule not found` | `check_pricing_rule_applicability` received a non-existent rule name. | Confirm the rule name in Desk. |
| `Rule is disabled` | Pricing Rule has `disable = 1`. | Enable the rule in Desk. |
| `Rule requires coupon code` | Rule has `coupon_code_based = 1` but no coupon was supplied. | Enter the coupon code in the CouponInput. |
| `ERPNext pricing rules not available` | ERPNext not properly installed (logged to error log). | Verify the ERPNext app is running and `get_pricing_rules` is importable. |
| Prices not updating after GIP submit | Old `Item Price` rows still match for the same date. | Check `valid_from` on the old rows. If `valid_from = today`, the new GIP rows (created later = newer `creation`) should win the `ORDER BY valid_from DESC, creation DESC` tie-break. If old rows have a future `valid_upto`, they remain valid; set their `valid_upto = yesterday` or delete them. |
