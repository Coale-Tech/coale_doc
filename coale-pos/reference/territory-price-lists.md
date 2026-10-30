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

When a cashier selects a customer, `coale_pos.api.pricing.get_territory_price_list` (called from the pos.js store) queries the `custom_price_list` child table for the customer's territory and its ancestors (walking up the territory tree). The first price list found is applied to the invoice.

> **Unverified:** The exact traversal algorithm (depth-first vs. most-specific-first) was not traced at the time of writing. If territory-based pricing behaves unexpectedly for nested territories, inspect `coale_pos.api.pricing` for the traversal logic.

## Relationship to POS Profile price list

The territory price list overrides the POS Profile's **Selling Price List** for customers whose territory has a price list configured. If no territory price list is found, the profile's price list is used.

## Permissions

`Territory Price Lists` is a child table and inherits permissions from `Territory`. Any user who can read Territory can read the price list rows.

## Related pages

- [POS Store](./pos-store.md)
- [Global Item Pricing](./global-item-pricing.md)
- [POS Profiles and Stores](../getting-started/pos-profiles-and-stores.md)
