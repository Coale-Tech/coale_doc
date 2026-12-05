---
title: API reference
order: 30
---

Three whitelisted methods are used by the app. Call them over REST with a logged-in session or an API key and secret (`Authorization: token <key>:<secret>`).

## get_milk_collection

`dairy_management.api.get_milk_collection(name)`

Returns the complete Milk Collection (header and lines) as a dictionary.

| Argument | Type | Description |
|---|---|---|
| `name` | string | Milk Collection name, for example `MCL-2026-0001` |

The call checks read permission on the document and raises a permission error when the caller cannot read it.

```bash
curl -s -H "Authorization: token <key>:<secret>" \
  "https://<site>/api/method/dairy_management.api.get_milk_collection?name=MCL-2026-0001"
```

The response has the usual `message` key holding the document: header fields such as `collection_center`, `total_quantity_litres`, `total_amount`, `status` and `stock_entry`, and the `lines` array with each line's `supplier_profile`, `quantity_litres`, `quality_grade`, `rate` and `amount`.

## get_milk_settlement_preview

`dairy_management.api.get_milk_settlement_preview(company, settlement_from, settlement_to, collection_center=None, milk_route=None, pricing_plan=None)`

Returns the supplier rows a settlement with the same filters would include, without creating anything. It is the call behind the **Preview Collections** button.

| Argument | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | Company |
| `settlement_from`, `settlement_to` | date | Yes | Inclusive collection date range |
| `collection_center` | string | No | Restrict to one center |
| `milk_route` | string | No | Restrict to one route |
| `pricing_plan` | string | No | Restrict to lines priced with this plan |

Requires read permission on Milk Settlement; otherwise it raises "Not permitted".

Response: `{"data": [...], "total": N}` where each row has `supplier_profile`, `supplier`, `supplier_name`, `pricing_plan` (set when the supplier's lines in range use one plan), `collection_count`, `quantity_litres` and `gross_amount`. Only submitted collections and accepted (non-rejected) lines are included.

```bash
curl -s -H "Authorization: token <key>:<secret>" \
  "https://<site>/api/method/dairy_management.api.get_milk_settlement_preview?company=CoaleTech&settlement_from=2026-11-01&settlement_to=2026-11-15"
```

## populate_from_settlement

A whitelisted method on the **Milk Payment Batch** document, called with `frm.call("populate_from_settlement")` from the form. It needs the batch's `settlement` to be set ("Please select a Settlement first." otherwise), replaces `payment_lines` with one line per settlement line and recalculates the totals. The document is not saved by the call; save the batch afterwards. See [Payment batches](../workflows/payment-batches.md).

## Standard REST

All DocTypes are also available through the standard `/api/resource/<DocType>` endpoints, subject to the permissions in [Roles and permissions](../getting-started/roles-and-permissions.md).
