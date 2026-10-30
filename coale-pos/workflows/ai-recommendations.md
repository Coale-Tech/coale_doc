---
title: AI Recommendations
order: 300
---

Coale POS includes a product-recommendation engine that suggests additional items to add to the cart based on what is already there and who the customer is. The engine has three layers: SQL-based analytics, an in-process collaborative-filter model, and an optional call to the OpenRouter AI API.

## Current status

The recommendation feature is implemented and available in the current build. It is disabled by default. When enabled, the `RecommendationPanel` component appears at the bottom of the cart and updates whenever the cart changes.

> **Unverified:** The OpenRouter AI layer requires an internet connection and a valid OpenRouter API key. No live call to an external AI service was tested during documentation. The SQL-only path has been verified by reading the source.

## Enabling recommendations

1. Go to **Desk → Coale POS Settings**.
2. In the **AI & ML Settings** section:

| Field | Default | Description |
|---|---|---|
| `enable_ai_recommendations` | Off | Master switch. When on, the `RecommendationPanel` is shown in the POS cart. |
| `openrouter_api_key` | — | Optional. API key from [openrouter.ai](https://openrouter.ai). If empty, the engine runs in SQL-only mode. |
| `ai_model` | `meta-llama/llama-3.1-8b-instruct:free` | OpenRouter model to use. Options: `meta-llama/llama-3.1-8b-instruct:free`, `google/gemma-2-9b-it:free`, `mistralai/mistral-7b-instruct:free`. |
| `enable_ml_models` | Off | Enables the SQL collaborative-filter model (`ml_engine.py`). Does **not** require OpenRouter. |

3. Save.

## The RecommendationPanel

`frontend/src/components/pos/RecommendationPanel.vue` watches `posStore.cartItems.length`. When the cart changes it waits 500 ms (debounce) and calls `coale_pos.api.ai_recommendations.get_recommendations`:

```javascript
call('coale_pos.api.ai_recommendations.get_recommendations', {
    cart_items: JSON.stringify(cartData),
    customer: posStore.customer?.name || null,
    limit: 5
})
```

The panel is hidden when there are no items in the cart or when recommendations cannot be loaded.

## The three recommendation layers

### Layer 1 — SQL analytics (`ai_recommendations.py`)

These run on every call regardless of other settings:

| Function | What it queries | Look-back |
|---|---|---|
| `get_frequently_bought_together(item_codes, days, limit)` | Other items that appear in the same submitted POS invoices as the cart items. Counts co-occurrences, returns the most frequent. | 90 days |
| `get_customer_favorites(customer, exclude_items, days, limit)` | Items this specific customer ordered most frequently. | 180 days |
| `get_trending_items(days, limit)` | Top-selling items by invoice count across all customers. | 7 days |
| `get_customer_category_affinity(customer, days)` | Item groups (categories) this customer buys most, used to weight other queries. | 180 days |

Results from all queries are combined, deduplicated (items already in the cart are excluded), and ranked.

### Layer 2 — SQL collaborative filter (`ml_engine.py`, optional)

Called by `get_ml_recommendations` when `enable_ml_models = 1`.

`predict_recommendations(customer, n)` implements item-based collaborative filtering in pure SQL:

1. Finds items this customer has purchased.
2. Finds other customers who bought at least two of the same items ("similar customers").
3. Returns items those similar customers purchased that this customer has not yet bought, ranked by popularity among the similar-customer group.

`get_customer_segment(customer)` applies RFM (Recency, Frequency, Monetary) segmentation:

- **Champions** — bought recently, frequently, and spent the most.
- **Loyal Customers** — frequent buyers.
- **At Risk** — once-frequent buyers who have not purchased recently.
- **Lost** — have not purchased in a long time.
- **New Customers** — first purchase only.

The segment is returned alongside recommendations and can be used to customise the pitch.

No external ML libraries are required; all computation is SQL executed by Frappe's database layer.

### Layer 3 — OpenRouter AI enhancement (`ai_recommendations.py`, optional)

Called by `get_ai_enhanced_recommendations` when an `openrouter_api_key` is configured.

1. The SQL and ML layers produce a candidate list.
2. `call_openrouter(prompt, model)` sends the cart items, customer category affinity, and candidate list to the configured OpenRouter model.
3. The model re-ranks the candidates or adds new ones based on its language understanding.
4. Results are cached with a short TTL to reduce API costs.

If the OpenRouter call fails (network error, quota exceeded, or key missing), the function falls back silently to the SQL-only results. The `RecommendationPanel` shows an AI-powered badge (`aiPowered = true`) only when the response contains at least one recommendation whose `source` is not `co_bought` or `trending`.

## The `get_recommendations` API

```python
@frappe.whitelist()
def get_recommendations(cart_items=None, customer=None, limit=5):
```

Returns:
```json
{
    "success": true,
    "recommendations": [
        {
            "item_code": "DOCS-MILK-1L",
            "item_name": "Whole Milk 1L",
            "source": "co_bought",
            "score": 0.85,
            "price": 120.0
        }
    ],
    "cached": false
}
```

Each recommendation includes a `source` field:

| Source | Meaning |
|---|---|
| `co_bought` | Frequently bought together (SQL layer 1) |
| `customer_favorite` | Customer's purchase history |
| `trending` | Trending this week |
| `ml_collab` | Collaborative filter (layer 2) |
| `ai_enhanced` | Re-ranked or added by OpenRouter (layer 3) |

## Sales insights

`get_sales_insights(days)` returns a summary of recent sales for display on a dashboard or manager screen. Returns `{"success": true, "summary": "...", "ai_powered": bool}`.

- When an `openrouter_api_key` is configured and the call succeeds, `ai_powered` is `true` and the `summary` is a natural-language paragraph generated by the LLM.
- When no key is set, the key is invalid, or the call fails, `ai_powered` is `false` and the `summary` is a formatted statistical string derived from the SQL queries (orders, revenue, top sellers, peak hours).

## Known limitations

1. The recommendation panel is always rendered in the cart area if `enable_ai_recommendations = 1` in Settings. If the cashier's POS Profile does not have products with sales history, the SQL queries return empty results and the panel is hidden.
2. The OpenRouter integration adds latency to checkout. If your internet connection is poor, disable OpenRouter and rely on the SQL engine only.
3. The ML collaborative filter requires at least two customers who share two or more purchased items to produce any output. On a new site with few invoices it returns nothing.
