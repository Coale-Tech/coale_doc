---
title: Coale POS Offer
order: 120
---

A **Coale POS Offer** is a POS-native promotion record that lives entirely in Coale POS. It is evaluated against the live cart contents on the server and returns a reward (discount, fixed rate, free item, or bonus loyalty points) without touching ERPNext's Pricing Rule engine. This is intentional: Pricing Rules are applied first by `pricing_rules.py`; Offers are a second layer that can stack on top.

![Coale POS Offer form showing the DOCS-Weekend Grocery Deal record](../images/coale-pos-offer-01-form.png)

## Field reference

### Identity and behaviour

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Title** | `title` | Data | ✓ | Unique display name; used as the document name (autoname `field:title`). Shown in the POS `OfferSelector` component. |
| **Description** | `description` | Small Text | | Short marketing copy shown below the title in the POS selector. Optional but recommended. |
| **Disable** | `disable` | Check | | When ticked, `_fetch_active_offers` in `offers.py` excludes this offer from evaluation. Default `0`. |

### Type and scope (`offer_type`, `apply_on`)

| Field label | Fieldname | Type | Required | Options / notes |
|---|---|---|---|---|
| **Offer Type** | `offer_type` | Select | ✓ | `Discount Percentage`, `Discount Amount`, `Fixed Rate`, `Free Item`, `Loyalty Points`. Controls which reward fields are shown and which branch of `_compute_reward` fires. |
| **Apply On** | `apply_on` | Select | ✓ | `Transaction` (whole cart), `Item`, `Item Group`, `Brand`. Default `Transaction`. Drives `_filter_relevant_items`; if `Transaction`, every cart line is included in the qualifying total. |
| **Item** | `item_code` | Link → Item | | Visible only when **Apply On = Item**. `depends_on: doc.apply_on=='Item'`. |
| **Item Group** | `item_group` | Link → Item Group | | Visible only when **Apply On = Item Group**. |
| **Brand** | `brand` | Link → Brand | | Visible only when **Apply On = Brand**. |

### Conditions

The conditions gate is checked on the **qualifying items only** (those passing the Apply On filter), not the full cart.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Minimum Quantity** | `min_qty` | Int | Minimum total qty of qualifying items. When set, `_evaluate_offer` returns an "applicable: False" response with the message *"Minimum quantity not met"* if `total_qty < min_qty`. |
| **Maximum Quantity** | `max_qty` | Int | If set, the offer does not apply when `total_qty > max_qty`. |
| **Minimum Amount** | `min_amount` | Currency | Minimum total value (qty × rate) of qualifying items. |
| **Maximum Amount** | `max_amount` | Currency | Maximum total value; offers can be designed to target small basket sizes. |

### Validity

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Valid From** | `valid_from` | Date | First day the offer is active. Offers are skipped by `_fetch_active_offers` when `valid_from > today`. Nullable; a null value means the offer is always-on from creation. |
| **Valid Upto** | `valid_upto` | Date | Last day the offer is active (inclusive). Nullable. |

### Rewards

Only the fields that correspond to the selected **Offer Type** are visible in the form (`depends_on` conditions in the JSON).

| Field label | Fieldname | Type | When visible | Description |
|---|---|---|---|---|
| **Discount Percentage** | `discount_percentage` | Float | `offer_type == 'Discount Percentage'` | Integer or decimal percentage applied to the qualifying total. Reward = `total_amount × pct / 100`. |
| **Discount Amount** | `discount_amount` | Currency | `offer_type == 'Discount Amount'` | Fixed currency deduction. |
| **Rate** | `rate` | Currency | `offer_type == 'Fixed Rate'` | Each qualifying line whose current rate exceeds `rate` is recomputed; savings = `(current_rate − rate) × qty` (lines already below the rate are excluded). |
| **Free Item** | `free_item` | Link → Item | `offer_type == 'Free Item'` | Item added free to the transaction. |
| **Free Qty** | `free_qty` | Float | `offer_type == 'Free Item'` | Default `1`. |
| **Loyalty Program** | `loyalty_program` | Link → Loyalty Program | `offer_type == 'Loyalty Points'` | Program the bonus points are credited to. |
| **Loyalty Points** | `loyalty_points` | Int | `offer_type == 'Loyalty Points'` | Fixed number of extra points awarded when the offer qualifies. |

### Scope

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Company** | `company` | Link → Company | When set, only cart requests for this company see the offer. `_fetch_active_offers` filters with `["in", [company, ""]]` so blank is a wildcard. |
| **POS Profile** | `pos_profile` | Link → POS Profile | Similarly scoped. Blank = all profiles. |

### Behaviour

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| **Auto Apply** | `auto_apply` | Check | 1 | When ticked, the POS frontend applies this offer without cashier action. When un-ticked, the cashier must choose it from the `OfferSelector`. Used in the sort key: `applicable.sort(key=lambda o: (-o["priority"], not o["auto_apply"], o["title"]))`. |
| **Priority** | `priority` | Int | 0 | Higher numbers rank first. Used to break ties among multiple applicable offers. |
| **Usage Limit** | `usage_limit` | Int | | Maximum total uses across all sessions and customers. When set to a non-zero value, `_evaluate_offer` returns "Offer usage limit reached" once `times_used ≥ usage_limit`. Leave at 0 (default) for unlimited use. |
| **Times Used** | `times_used` | Int | 0 | Read-only counter, incremented automatically when a Sales Invoice containing this offer is submitted via `create_pos_invoice`. Never edited manually. |

## Naming, submittability, and permissions

- **Autoname**: `field:title` — the offer name equals its title; renaming the document changes the name.
- **Not submittable** — no draft/submit workflow.
- **Track changes**: yes.

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | ✓ | ✗ |
| POS User | ✓ | ✗ | ✗ | ✗ |

## Controller behaviour

Source: `coale_pos/coale_pos/doctype/coale_pos_offer/coale_pos_offer.py` — minimal; no custom hooks beyond standard Frappe.

Server-side evaluation happens entirely in `coale_pos/api/offers.py`:

1. `get_offers(items, pos_profile, company, customer)` — loads active offers via `_fetch_active_offers`, runs `_evaluate_offer` on each, and returns a sorted list (priority DESC, auto-apply first, then alphabetical by title).
2. `apply_offer_to_cart(offer_name, items, ...)` — applies a single named offer; re-evaluates rather than caching.
3. `_compute_reward` — dispatches to a different code path per offer type (see the Rewards table above).


![Coale POS Offer list view showing all active offers](../images/coale-pos-offer-03-list.png)

## Related pages

- [Offers and Coupons workflow](../workflows/offers-and-coupons.md)
- [Pricing Rules and Price Lists](../workflows/pricing-rules-and-price-lists.md)
- [Loyalty Points](../workflows/loyalty-points.md)
