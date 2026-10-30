---
title: Global Item Pricing
order: 150
---

**Global Item Pricing** (GIP) is a submittable DocType used by managers and buyers to set or update selling prices for a batch of items in one operation. On submit, the system creates or updates ERPNext `Item Price` records against the configured selling price lists. The document is the audit trail: it records who priced which items on which date, with what margins and tax rate.

The child table `Global Item Pricing Details` holds one row per item (or item+batch combination).

![Global Item Pricing form GIP-2026-00005 with Groceries priced at retail margin 25%](../images/global-item-pricing-02-form.png)

## DocType properties

- **Submittable** (`is_submittable: 1`). On submit, `create_item_prices(gip_name)` runs and writes `Item Price` records.
- **Naming series**: `GIP-.YYYY.-`.
- **Track changes**: yes.
- **Import allowed** (`allow_import: 1`).

## Field reference — parent

### Header

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Price Type** | `price_type` | Select | ✓ | `Buying` or `Selling`. Controls which downstream fields and logic apply. For POS repricing, use `Selling`. |
| **Posting Date** | `posting_date` | Date | ✓ | Today (default, read-only). Recorded for audit. |
| **Apply On** | `apply_on` | Select | | `Brand`, `Item Group`, `Manual`, `Purchase`, `Stock Entry`. Determines how items are populated into the child table. When `Purchase` or `Stock Entry`, a specific receipt/entry is required; otherwise, **Fetch Items** button appears. |
| **Region** | `region` | Link → Territory | Required when **Apply On** is set | Territory this pricing applies to. Mandatory when `apply_on` is set. |
| **Price List** | `price_list` | Link → Price List | When Buying + by brand/group | Buying price list to draw buying prices from (only visible for Buying + brand/item-group modes). |

### Price change settings

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| **Change Type** | `change_type` | Select | `Percentage` | `Percentage` or `Amount`. Affects how the frontend calculates preview prices. |
| **Price Change By** | `price_change_by` | Select | | `Increase` or `Decrease`. Only visible when `price_type == "Selling"`. |
| **Tax Rate** | `tax_rate` | Float | 16 | Percentage VAT/tax used in the price formula `Selling = Buying × (1 + Margin%) × (1 + Tax%)`. Default 16 (Kenya standard VAT rate). |
| **Discount Percentage** | `discount_percentage` | Float | | Only visible when `price_type == "Buying"`. |
| **Minimum Margin** | `minimum_margin` | Float | | Minimum profit margin percentage. Used to compute `minimum_selling_price` in `calculate_selling_prices`. |
| **Retail Margin** | `retail_margin` | Float | | Standard/retail margin percentage. |
| **Maximum Margin** | `maximum_margin` | Float | | Maximum margin (used when `enable_maximum_price` is on in Coale POS Settings). |
| **Round to the Nearest** | `round_to_nearest` | Select | | One of blank, `5`, `10`, `50`, `100`. Applied after margin+tax calculation: `round_to × round(price / round_to)`. |
| **Valid From** | `valid_from` | Date | Today | Start of price validity. Written to `Item Price.valid_from`. |
| **Valid Upto** | `valid_upto` | Date | | End of price validity. Written to `Item Price.valid_upto`. |

### Source document (Purchase / Stock Entry modes)

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Purchase Receipt** | `purchase_receipt` | Link → Purchase Receipt | Visible when `apply_on == "Purchase"`. Items are loaded from its lines; only unpriced items are imported (those not already in a submitted GIP for this PR). |
| **Stock Entry** | `stock_entry` | Link → Stock Entry | Visible when `apply_on == "Stock Entry"`. |
| **Transfer Date** | `transfer_date` | Date | Fetched from `stock_entry.posting_date`. Read-only. |
| **Supplier** | `supplier` | Link → Supplier | Fetched from `purchase_receipt.supplier`. Read-only. |

### Filter fields

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Brand** | `brand` | Link → Brand | Visible when `apply_on == "Brand"`. Required in that mode. |
| **Item Group** | `item_group` | Link → Item Group | Visible when `apply_on == "Item Group"`. Required in that mode. |
| **Brand (select)** | `brand_select` | Select | Alternative brand selector (dynamic options). |
| **Fetch Items** | `fetch_items` | Button | Visible for Brand, Item Group, Manual modes. Triggers a client-side call to `get_items_by_filter` or `get_item_pricing_for_pos` to populate the child table. |
| **Amended From** | `amended_from` | Link → Global Item Pricing | Populated on amendment; read-only, hidden in print. |

## Field reference — `Global Item Pricing Details` child table

Each row represents one item (or item+batch) being priced.

| Field label | Fieldname | Type | In list view | Description |
|---|---|---|---|---|
| **Item Code** | `item_code` | Link → Item | ✓ | Required. |
| **Item Name** | `item_name` | Data | ✓ | Fetched from `item_code.item_name`. Read-only. |
| **UoM** | `uom` | Link → UOM | ✓ | Fetched from `item_code.stock_uom`. Read-only. |
| **Batch No** | `batch_no` | Link → Batch | ✓ | Optional. When set, the created `Item Price` is batch-specific. |
| **Standard Buying Price** | `standard_buying_price` | Currency | ✓ | Cost price loaded from the Purchase Receipt valuation rate or Price List. Read-only in auto-loaded rows. |
| **Landed Cost** | `landed_cost` | Currency | ✓ | Adjusted cost after landing charges. Read-only. |
| **Minimum Selling Price** | `minimum_selling_price` | Currency | ✓ | Computed by `calculate_selling_prices` (minimum margin path). Editable. |
| **Retail Selling Price** | `retail_selling_price` | Currency | ✓ | Computed retail price. This value is what gets written to the Retail Selling price list on submit. |
| **Maximum Selling Price** | `maximum_selling_price` | Currency | ✓ | Computed maximum price. Written to Maximum Selling price list if `enable_maximum_price` is on. |
| **Minimum Rate** | `gip_minimum_rate` | Float | ✓ | The minimum margin percentage applied to this row (stored for reference). |
| **Retail Rate** | `gip_retail_rate` | Float | ✓ | Retail margin percentage for this row. |
| **Maximum Rate** | `gip_maximum_rate` | Float | ✓ | Maximum margin percentage for this row. |
| **Current Minimum** | `current_minimum_price` | Currency | ✓ | Current `Item Price` from Minimum Selling price list. Read-only, `no_copy`. |
| **Current Retail** | `current_retail_price` | Currency | ✓ | Current retail price. Read-only, `no_copy`. |
| **Current Maximum** | `current_maximum_price` | Currency | ✓ | Current maximum price. Read-only, `no_copy`. |
| **Brand** | `brand` | Read Only | ✓ | Fetched from `item_code.brand`. |

## Price formula

```
Selling Price = Buying × (1 + Margin/100) × (1 + TaxRate/100)
```

After computing, rounded if `round_to_nearest` is set:

```
Rounded = round_to × round(Selling / round_to)
```

Source: `coale_pos/api/pricing.py:calculate_selling_prices`.

## What happens on submit

`create_item_prices(gip_name)` iterates every row in `global_item_pricing_details` and, for each of the three price types (minimum, retail, maximum):

1. Looks up the price list from Coale POS Settings (`minimum_price_list`, `retail_price_list`, `maximum_price_list`).
2. Checks if an `Item Price` already exists for `(item_code, price_list, batch_no, valid_from)`.
3. If yes: updates `price_list_rate` with `frappe.db.set_value`.
4. If no: inserts a new `Item Price` record.

The function commits at the end. Returns the count of newly created (not updated) rows.

## How the POS resolves prices

`get_latest_selling_price(item_code, price_list, transaction_date)` in `pricing.py` uses:

```sql
SELECT price_list_rate FROM `tabItem Price`
WHERE item_code = %s AND price_list = %s AND selling = 1
  AND (valid_from IS NULL OR valid_from <= %s)
  AND (valid_upto IS NULL OR valid_upto >= %s)
ORDER BY valid_from DESC, creation DESC
LIMIT 1
```

The `ORDER BY valid_from DESC, creation DESC` ensures the most recently created valid row wins — so repricing by submitting a new GIP takes effect immediately, even if the old Item Price row is still present.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ | ✓ |
| POS Manager | ✓ | ✓ | ✓ | ✓ | ✓ |

## Related pages

- [Global Item Pricing workflow](../workflows/global-item-pricing.md)
- [Pricing Rules and Price Lists](../workflows/pricing-rules-and-price-lists.md)
- [Coale POS Settings](coale-pos-settings.md) — `enable_global_pricing`, `minimum_price_list`, `retail_price_list`, `maximum_price_list`
