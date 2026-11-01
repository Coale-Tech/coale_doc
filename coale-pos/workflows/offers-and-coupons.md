---
title: Offers and Coupons
order: 120
---

Coale POS has two independent promotion mechanisms that can be used together: **Coale POS Offers** (a POS-native engine defined by [Coale POS Offer](../reference/coale-pos-offer.md) records) and **Coupon Codes** (backed by ERPNext's native Coupon Code and Pricing Rule DocTypes). Both run on the server; neither operates offline.

Offers evaluate against cart contents and return a reward type (discount, free item, loyalty points). Coupons validate a code, look up the linked Pricing Rule, and apply the rule's discount to all cart lines proportionally.

## Prerequisites

- At least one active [Coale POS Offer](../reference/coale-pos-offer.md) record **or** an active ERPNext Coupon Code linked to a Pricing Rule.
- The cashier must be online; both `get_offers` and `validate_coupon` make server calls.
- To apply discounts via coupon, the cashier must have the `can_apply_discount` POS Role Permission (checked by `check_permission("can_apply_discount")` in `coupon.py`).

## Evaluation order

The price applied to each cart line goes through three independent layers, in this order:

1. **ERPNext Pricing Rules** — applied automatically by `apply_pricing_rules_to_cart` in `pricing_rules.py`. Wraps `erpnext.accounts.doctype.pricing_rule.utils.get_pricing_rules`; the highest-priority rule for each item wins.
2. **Coale POS Offers** — applied after Pricing Rules. The reward from an applicable Offer is an additional deduction on top of the already-ruled price. The two are additive (stacking is not capped in code).
3. **Coupon Codes** — applied independently of both layers. The coupon's Pricing Rule discount is computed against the displayed (post-rules) rates and distributed proportionally across all lines. **Exception:** if the linked Pricing Rule is not coupon-code based (**Coupon Code Based** unticked, so it applies automatically), layer 1 has already priced it into the cart and the coupon adds no further discount (see below).

> If a Pricing Rule, an Offer, and a Coupon are all active for the same line, all three discounts accumulate, except that a coupon never repeats a discount from a Pricing Rule that already applies automatically. There is no other anti-stacking guard in the current code.

## Part A: Using an offer at the counter

### 1. Open the POS and load the cart

Navigate to **Coale POS** (`/coale-pos/pos`) and select **Smoketest POS Profile** (or the store's configured profile).

![POS profile selector at launch](../images/offers-and-coupons-01-pos-profile-select.png)

Add items to the cart by clicking their rows in the item list.

![POS cart with three Groceries items (Maize Flour, Pishori Rice, Sugar) showing a pricing-rule discount already applied](../images/offers-and-coupons-02-cart-with-groceries.png)

The item prices shown in the cart reflect any auto-applied ERPNext Pricing Rules. In this example the items are priced at KES 189.00, 234.00 and 171.00 — 10% below the standard retail price — because a Pricing Rule `PRLE-0001` applies a 10% discount on all transactions.

### 2. Click **Apply Offer** in the cart sidebar

Scroll down the right-hand cart panel past **Discount** and **Coupon** to find the **Apply Offer** button. The `OfferSelector` component expands and the app calls `coale_pos.api.offers.get_offers` passing the current items, customer, POS profile, and company.

The server:
1. Loads all `Coale POS Offer` records where `disable = 0` and the company/POS profile match (blank = wildcard).
2. Filters by date validity (`valid_from ≤ today ≤ valid_upto`).
3. For each offer, calls `_evaluate_offer`, which first checks the usage limit (`usage_limit > 0 and times_used >= usage_limit` → excluded), then runs `_filter_relevant_items` and `_compute_reward`.
4. Returns a sorted list: highest `priority` first; among equal priority, `auto_apply = 1` before `auto_apply = 0`; then alphabetical by title.

The `OfferSelector` renders the list. **Auto-apply** offers are applied immediately without cashier action.

### 3. Choose an offer (manual-apply only)

For offers with `auto_apply = 0`, the cashier taps the offer card to select it. The component calls `coale_pos.api.offers.apply_offer_to_cart` and displays the reward (discount amount, free item, or loyalty points).

![Offer selector panel showing the DOCS-Weekend Grocery Deal offer](../images/offers-and-coupons-05-offer-selector.png)

### 4. Worked example: DOCS-Weekend Grocery Deal

The sandbox offer `DOCS-Weekend Grocery Deal` is configured as follows:

| Setting | Value |
|---|---|
| Offer Type | Discount Percentage |
| Apply On | Item Group = Groceries |
| Minimum Amount | KES 500 |
| Discount Percentage | 15% |
| Priority | 10 |

Cart: Maize Flour KES 189.00, Pishori Rice KES 234.00, Sugar KES 171.00.  
All three items are in the **Groceries** group, so all qualify.  
Qualifying total = KES 594.00. Minimum amount KES 500 met.

`_compute_reward` result:

```
discount_amount = 594.00 × 15 / 100 = KES 89.10
discount_percentage = 15
```

The cart total after the offer: KES 594.00 − KES 89.10 = **KES 504.90**.

## Part B: Using a coupon code

Coupons use ERPNext's Coupon Code DocType. Create one at **Home > Accounts > Pricing Rule > Coupon Code > New**.

### 1. Create the Coupon Code (manager setup)

A Coupon Code must be linked to a **Pricing Rule** with `selling = 1`. The Pricing Rule defines the discount type and value. Tick **Coupon Code Based** on that Pricing Rule so that it applies only when the coupon is entered. If it is left unticked, ERPNext applies the rule to every matching cart automatically and entering the coupon changes nothing (the POS returns `total_discount` 0 and the message "Coupon applied — discount is auto-applied via pricing rule"). Before this was fixed (Coale POS commit `24b06e0`), the discount was applied twice, once by the rule and again by the coupon, and the invoice total did not match the cart.

Example sandbox coupon:

| Field | Value |
|---|---|
| Coupon Code | DOCS-SAVE10 |
| Coupon Type | Promotional |
| Pricing Rule | PRLE-0001 (10% off all, Discount Percentage) |
| Valid From | 2026-01-01 |
| Valid Upto | 2027-12-31 |
| Maximum Use | 100 |

### 2. Enter the coupon code at the POS

In the cart sidebar, click the **Coupon** button to expand the `CouponInput` component.

Click **Have a coupon code?** to reveal the text input. Type the code and click **Apply**.

![Coupon code input expanded with DOCS-SAVE10 entered](../images/offers-and-coupons-03-coupon-code-entered.png)

### 3. What the server does

`validate_coupon(coupon_code)` is called first:

1. Gates on `Coupon Code` read permission.
2. Looks up the code in `tabCoupon Code` by `coupon_code` field.
3. Checks `valid_from`, `valid_upto`, and `used >= maximum_use`.
4. Reads the linked `Pricing Rule` to get `rate_or_discount`, `discount_percentage` / `discount_amount` / `rate`, and `min_qty` / `min_amt` / `max_qty` / `max_amt`.
5. Returns a full validation object including `remaining_uses` and `coupon_code_based` (1 when the Pricing Rule applies only with a coupon, 0 when it auto-applies).

If valid, `apply_coupon_to_cart` fires:

1. Checks `can_apply_discount` POS Role Permission. If `coupon_code_based` is 0, it returns at once with `total_discount` 0 and the items unchanged, because the Pricing Rule is already applied in the cart.
2. Computes `cart_total` and `cart_qty`; checks minimum quantity/amount thresholds from the Pricing Rule.
3. Applies the discount per line:
   - **Discount Percentage**: `applied_rate = original_rate × (1 − discount/100)`.
   - **Discount Amount**: distributes the flat amount across all lines proportionally by `(rate × qty) / cart_total`.
   - **Rate**: `applied_rate = min(original_rate, fixed_rate)`.
4. Returns updated `result_items` with `original_rate`, `applied_rate`, `coupon_discount` per line, and `total_discount`.

After the invoice is created, `mark_coupon_used(coupon_code, invoice_name)` increments `Coupon Code.used` via `erpnext.accounts.doctype.pricing_rule.utils.update_coupon_code_count`.

If the invoice is cancelled, `unmark_coupon_used` (POS Manager only) reverses the count.

### 4. Worked example: DOCS-SAVE10

Cart before the coupon: Maize Flour KES 189.00 + Rice KES 234.00 + Sugar KES 171.00 = KES 594.00.

Coupon DOCS-SAVE10 applies a 10% Discount Percentage from Pricing Rule PRLE-0001.

| Item | Rate before coupon | Coupon discount (10%) | Applied rate |
|---|---|---|---|
| Maize Flour 2kg | 189.00 | 18.90 | 170.10 |
| Pishori Rice 1kg | 234.00 | 23.40 | 210.60 |
| Sugar 1kg | 171.00 | 17.10 | 153.90 |

`total_discount` = 59.40. New subtotal = **KES 534.60**.

> **Unverified:** These figures were captured before the double-discount fix. They hold only when the linked Pricing Rule has **Coupon Code Based** ticked and is not also applied automatically to the cart; the table has not been re-run since the fix. With an auto-applying rule such as the one that produced the cart prices above, the coupon now adds no discount.

> **Note:** This discount is independent of the offer discount. If both DOCS-Weekend Grocery Deal (−KES 89.10) and DOCS-SAVE10 (−KES 59.40) are applied to the same KES 594.00 cart, the totals stack for a combined deduction of KES 148.50 — unless the POS profile or Role Permission prevents layering.

## Bundles and offers

When a cart item is a **Product Bundle** (expanded by `expand_bundle_for_cart` in `bundles.py`), the expanded component items are the lines passed to `_evaluate_offer`. If the bundle contains Grocery items and an offer applies to the Groceries item group, those lines qualify. The bundle's header item is not present as a line — only its components are.

## Managing offers

Create and edit offers at **Coale POS > Coale POS Offer > New** or the list at `desk#List/Coale POS Offer/List`.

![Coale POS Offer Desk form — DOCS-Weekend Grocery Deal](../images/offers-and-coupons-06-offer-form.png)

Coupon codes are managed at **Home > Promotions & Loyalty > Coupon Code > New** in the POS Dashboard.

![Coupon Code Desk form — DOCS-SAVE10 linked to PRLE-0001](../images/offers-and-coupons-07-coupon-form.png)

See [Coale POS Offer reference](../reference/coale-pos-offer.md) for all fields.

## Errors and fixes

| Error message | Cause | Fix |
|---|---|---|
| `Offers require online connection` | Browser is offline when the offer list is requested. | Wait for connectivity; offers cannot be evaluated offline. |
| `Coupon is not yet valid` | Today < `valid_from`. | Wait for the valid period or update the coupon. |
| `Coupon has expired` | Today > `valid_upto`. | Extend the coupon in Desk or create a new one. |
| `Coupon usage limit has been reached` | `used >= maximum_use`. | Increase `maximum_use` or create a new coupon. |
| `Invalid coupon code` | The `coupon_code` field value doesn't match any record. | Check capitalisation; the lookup is exact. |
| `Minimum quantity of N required` | Cart quantity below the Pricing Rule's `min_qty`. | Add more items. |
| `Permission denied` (apply coupon) | Cashier role lacks `can_apply_discount`. | POS Manager grants permission in POS Role Permission. |
| `CSRFTokenError` on coupon apply | Session expired or tab was idle too long. | Reload the POS page to refresh the session. |
