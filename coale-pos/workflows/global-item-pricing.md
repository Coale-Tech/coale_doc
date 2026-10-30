---
title: Global Item Pricing
order: 160
---

**Global Item Pricing** (GIP) lets buyers and managers set or update selling prices for many items in a single operation — typically after receiving a purchase or when adjusting margins for a brand or item group. On submit, the system creates or updates ERPNext **Item Price** records against three configurable selling price lists (Minimum, Retail, Maximum). The POS then uses the Retail price list at the counter.

This feature requires `enable_global_pricing = 1` in [Coale POS Settings](../getting-started/pos-profiles-and-stores.md).

## How prices resolve in the POS

When the cashier adds an item to the cart, the POS calls `get_latest_selling_price(item_code, price_list, transaction_date)` in `coale_pos/api/pricing.py`:

```sql
SELECT price_list_rate FROM `tabItem Price`
WHERE item_code = %(item_code)s AND price_list = %(price_list)s AND selling = 1
  AND (valid_from IS NULL OR valid_from <= %(transaction_date)s)
  AND (valid_upto IS NULL OR valid_upto >= %(transaction_date)s)
ORDER BY valid_from DESC, creation DESC
LIMIT 1
```

The `ORDER BY valid_from DESC, creation DESC` tie-break is critical: if an item has multiple valid `Item Price` rows for the same price list, the most recently created or most recently dated valid row wins. Submitting a new GIP always creates rows with today as `valid_from`, so the new prices take effect immediately even if old rows remain.

## Setting up price lists (one-time)

Before creating GIP records, configure Coale POS Settings → **Pricing** section:

1. Set `enable_global_pricing = 1`.
2. Run `get_pricing_settings()` (or click **Save** in Settings): this auto-creates three `Price List` records — **Minimum Selling**, **Retail Selling**, and **Maximum Selling** (the last only if `enable_maximum_price = 1`) — and links them to `minimum_price_list`, `retail_price_list`, `maximum_price_list` in Settings.
3. Set `default_tax_rate` (default 16 for Kenya VAT), `default_minimum_margin`, `default_retail_margin`, and optionally `round_to_nearest`.

## Creating a GIP record from a Purchase Receipt

This is the recommended flow: you receive stock, then price it before selling.

### 1. Open a new GIP

Navigate to **Coale POS > Global Item Pricing > New** or click the repricing shortcut in the POS pricing panel.

### 2. Set the mode

| Field | Value |
|---|---|
| Price Type | Selling |
| Apply On | Purchase |
| Region | Kenya (or the appropriate Territory) |
| Purchase Receipt | Select the submitted PR |

The **Supplier** field fills in automatically from the PR.

### 3. Fetch items

The items that have not yet been priced from this PR are loaded automatically into the `global_item_pricing_details` child table. **Standard Buying Price** is populated from `Purchase Receipt Item.valuation_rate` (or `rate` as fallback).

For each row, the frontend computes preview selling prices using:

```
Minimum Selling = round(Buying × (1 + min_margin/100) × (1 + tax/100))
Retail Selling  = round(Buying × (1 + retail_margin/100) × (1 + tax/100))
Maximum Selling = round(Buying × (1 + max_margin/100) × (1 + tax/100))
```

The rounding step applies `round_to_nearest` if set: `price = round_to × round(price / round_to)`.

### 4. Review and adjust

Inspect each row in the child table. Selling prices are editable. Adjust individual rows where needed (for example, a promotional item that should sell below the standard retail margin).

![Global Item Pricing form GIP-2026-00005 showing DOCS items priced at retail margin 25%](../images/global-item-pricing-02-form.png)

The sandbox GIP `GIP-2026-00005` prices two grocery items:

| Item | Buying | Min Selling (10%) | Retail (25%) | Max (40%) |
|---|---|---|---|---|
| DOCS-SUGAR-1KG | KES 150 | KES 171 | KES 190 | KES 228 |
| DOCS-FLOUR-2KG | KES 165 | KES 189 | KES 210 | KES 252 |

Tax rate 16%. Rounded to nearest 1 (no rounding set). Formula check for Sugar retail:
`150 × 1.25 × 1.16 = 217.50` → but the stored value is 190, suggesting these were set directly as `retail_selling_price` without tax (or tax-inclusive buying price). Verify your buying price convention with the tax settings.

> **Note:** The formula `Selling = Buying × (1 + margin) × (1 + tax)` in `calculate_selling_prices` treats `buying_price` as the **ex-tax** cost. If your PR items include tax in their `valuation_rate`, the effective margin will be lower than set.

### 5. Submit

Click **Submit**. This triggers `create_item_prices(gip_name)`:

1. For each row × each price type:
   - Checks for an existing `Item Price` with `(item_code, price_list, batch_no, valid_from)`.
   - If found: updates `price_list_rate` with `frappe.db.set_value`.
   - If not: inserts a new `Item Price` with `valid_from` and `valid_upto` from the GIP header.
2. Commits to the database.
3. Returns the count of newly inserted (not updated) Item Price rows.

The POS immediately reflects the new prices on the next item lookup.

## Creating a GIP for a Brand or Item Group

Use this when you want to reprice all items in a brand or group at once.

1. Set **Apply On** to `Brand` or `Item Group`.
2. Set **Region** and the brand / item group.
3. Set margin fields in the header; click **Fetch Items** to populate the child table from `get_items_by_filter`.
4. Review and submit.

## Creating a GIP manually

Set **Apply On** to `Manual`. The child table is blank; you add rows individually by entering item codes. This is useful for one-off repricing of a handful of items.

## Viewing current pricing

In the POS **Pricing Panel** (requires `show_pricing_panel = 1` in Coale POS Settings), the manager can search items and see their latest submitted GIP prices side by side with the current Item Price. This calls `get_item_pricing_for_pos(item_code, search, item_group)` in `pricing.py`.

![Global Item Pricing list view](../images/global-item-pricing-01-list.png)

## Territory price lists

The **Territory Price Lists** child DocType (`territory_price_lists`) on POS Store allows different price lists to be served to customers from different territories. When `apply_pricing_rules_to_cart` resolves the price list for a transaction, it checks the customer's territory against the POS Store's territory-price-list mappings and overrides the POS Profile's default selling price list accordingly.

> **Unverified:** The exact resolution order between `Customer.default_price_list`, `Customer Group.default_price_list`, POS Profile price list, and Territory Price Lists has multiple overrides in `pricing_rules.py:apply_pricing_rules_to_cart`. The code checks in order: customer default price list → customer group default price list → POS profile price list. Territory-specific price lists from `territory_price_lists` are documented in the DocType but the lookup integration with `apply_pricing_rules_to_cart` was not verified by reading the frontend pricing store.

## Amending a submitted GIP

Submitted GIP records can be amended (Amendment creates a new document with **Amended From** set). The amendment creates a new set of Item Price records. Cancel the original first if you need to roll back prices.

## Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Purchase Receipt is required` | `apply_on = "Purchase"` but no PR selected. | Select the Purchase Receipt in the form. |
| `Brand is required` | `apply_on = "Brand"` but Brand not set. | Set the Brand field. |
| `price_list (minimum/retail)` missing | Coale POS Settings price list fields are blank. | Run `get_pricing_settings()` or click Save in Settings. |
| `Global Item Pricing N saved as draft.` | You saved without submitting. | Open the record and click Submit to publish prices. |
| `Permission denied` (create/submit) | User lacks `Global Item Pricing` create/submit. | Must have POS Manager or System Manager role. |
