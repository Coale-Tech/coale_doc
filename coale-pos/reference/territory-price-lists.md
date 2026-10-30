---
title: Territory Price Lists
order: 70
---

`Territory Price Lists` is a child table DocType added by Coale POS to the ERPNext **Territory** DocType. It holds a list of price lists that apply to customers in a given territory. When the cashier selects a customer at checkout, the system walks the customer's territory hierarchy and applies the first matching price list it finds.

This mechanism allows a business to offer different shelf prices in different regions — for example, a Nairobi retail price vs. a Mombasa regional distributor price — without creating separate POS Profiles.

![Territory form showing custom Price List child table](../images/territory-price-lists-01-territory-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Is child table | Yes (`istable: 1`) |
| Single | No |
| Editable grid | Yes |
| Grid page length | 50 |

## Fields

| Label | Fieldname | Type | Description |
|---|---|---|---|
| Price List | `price_list` | Link → Price List | A price list to apply to customers in this territory. Add one row per applicable price list. |

## Where it lives

The child table is surfaced on the `Territory` DocType via two custom fields added in `coale_pos/fixtures/custom_field.json`:

| Label | Fieldname | Type | Insert after | Description |
|---|---|---|---|---|
| (Section Break) | `custom_territory_price_lists` | Section Break | `is_group` | Groups the territory pricing fields. |
| Price List | `custom_price_list` | Table → Territory Price Lists | `custom_territory_price_lists` | The child table rows. |
| (Column Break) | `custom_column_break_yuh5b` | Column Break | `custom_price_list` | — |
| Parent Warehouse | `custom_parent_warehouse` | Link → Warehouse | `custom_column_break_yuh5b` | Optional warehouse associated with this territory. Used by stock alert queries. |

## How to configure

1. In Desk, open **Setup → Territory** or search for "Territory".
2. Open the territory record (e.g. "Nairobi").
3. Scroll to the **Price List** child table section.
4. Click **Add Row** and select the price list that applies to customers in this territory.
5. Add multiple rows if more than one price list should be considered.
6. Save.

Repeat for parent territories if you want to set a fallback price list at a higher level (e.g. "Kenya" → Standard Selling).

## How the cashier UI uses it

When a cashier selects a customer, `apply_pricing_rules_to_cart` in `pricing_rules.py` resolves `customer.territory` and passes it to ERPNext's `get_pricing_rules` in the args dict. ERPNext uses this to filter Pricing Rules that have `applicable_for = "Territory"`. **This is not the same as the `territory_price_lists` child table feature.**

The `custom_price_list` child table (the rows added to each Territory) is **not currently read** by any server-side pricing function. No `get_territory_price_list` function exists in `coale_pos.api.pricing`. A customer's territory does not override the active price list — price list resolution follows: `Customer.default_price_list` → `Customer Group.default_price_list` → POS Profile `selling_price_list`.

## Relationship to POS Profile price list

The `territory_price_lists` child table is defined in the DocType and is editable in Desk, but it is not yet integrated into the price list resolution logic. The POS Profile's `selling_price_list` remains the effective default; territory rows in this child table have no effect on checkout pricing in the current version.

## Permissions

`Territory Price Lists` is a child table and inherits permissions from `Territory`. Any user who can read Territory can read the price list rows.

## Related pages

- [POS Store](./pos-store.md)
- [Global Item Pricing](./global-item-pricing.md)
- [POS Profiles and Stores](../getting-started/pos-profiles-and-stores.md)
