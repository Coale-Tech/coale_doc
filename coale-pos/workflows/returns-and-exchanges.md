---
title: Returns and Exchanges
order: 80
---

Coale POS supports two return flows: a **Refund** (credit note only) and an **Exchange** (credit note + new sales invoice). Both flows require the cashier to enter a return reason. The `can_process_return` permission controls access.

![Return mode active — cart panel with return mode indicator](../images/returns-01-mode-active.png)

## Prerequisites

- User must have the `can_process_return` POS Role Permission.
- The source invoice must be a submitted Sales Invoice (`docstatus = 1`) linked to the same POS Profile.

---

## Entering return mode

**Option A — from the header:**
1. Click the **Rotate-CCW (↩)** icon in the header. The icon is only visible when `can_process_return` is granted.
2. The header title changes to **Return POS** and a red **Return Mode** badge appears.
3. The cart panel shows an orange return panel at the top.

**Option B — from Past Orders:**
1. Open **Past Orders** (history icon in the header).
2. Find the submitted invoice.
3. Click **Return** (or **Return Remaining** for a partially returned invoice).
4. Confirm the dialog: "Process return for order `<name>`?"
5. The POS loads the invoice items into the return cart automatically.

---

## Return cart

![Cart panel in return mode with return/exchange toggle](../images/returns-02-return-cart.png)

The orange panel in the cart shows:
- **Return Mode** label and the source invoice reference (e.g. `ACC-SINV-2026-00031`).
- A **Refund / Exchange** toggle (visible after a source invoice is linked).
- A **Return Reason** text field.

### Return reason

The return reason field is required. The **Checkout** / **Process Return** button stays disabled until the field is non-empty. Internally `posStore.returnReason` is checked: `!posStore.returnReason?.trim()` blocks checkout.

Default reasons (loaded from `coale_pos.api.past_orders.get_return_reasons`): Defective/Damaged, Wrong Item, Changed Mind, Other. If the API call fails the frontend defaults to these four.

> **Known issue:** The `ReturnReasonDialog.vue` component file still exists in the codebase but is no longer mounted in `Retail.vue` (a comment says "ReturnReasonDialog removed — return reason is now inline in CartPanel"). The inline text field in the cart replaced the modal.

---

## Refund flow

1. Select source invoice (via **Past Orders → Return** or by scanning the original receipt barcode).
2. The return items appear in the cart with negative quantities.
3. The **Refund / Exchange** toggle defaults to **Refund**.
4. Enter the return reason.
5. Click **Process Return** → opens the `PaymentDialog` in refund mode (shows **Refund Amount**).
6. Select the refund method (e.g. Cash) and confirm.

Backend: the checkout flow calls `coale_pos.api.pos.submit_pos_invoice` with `is_return = 1` and `return_against = <source_invoice_name>`. ERPNext creates a **Credit Note** (a return Sales Invoice with negative quantities and `is_return = 1`).

The credit note can optionally issue **Store Credit** to the customer instead of a cash refund (set this in the payment dialog via **Store Credit** tab). See [Store and Customer Credit](store-and-customer-credit.md).

---

## Exchange flow

An exchange replaces returned items with new items in a single transaction.

1. Enter return mode and link the source invoice.
2. In the **Refund / Exchange** toggle, click **Exchange**.
3. The cart splits into two sections:
   - **Return items** (from the source invoice, highlighted in orange).
   - **New items** (the replacement items added by scanning/searching).
4. Add the new items by scanning or clicking from the product list.
5. The cart footer shows an **Exchange Summary**:
   - `Return credit (N items)` — value of returned items.
   - `New items (N items)` — value of replacement items.
   - **Customer pays** or **Store credit** — the settlement difference.
6. Enter the return reason.
7. Click **Process Exchange** → opens the payment dialog in exchange mode.

### Exchange settlement (`exchange.py`)

The backend function `coale_pos.api.exchange.process_exchange` creates two documents:

1. **Credit Note** (`_create_credit_note`): a return Sales Invoice for the returned items, submitted immediately.
2. **New Sales Invoice** (`_create_new_sale_invoice`): a regular Sales Invoice for the new items.

Settlement:

| Scenario | Outcome |
|----------|---------|
| New total > credit | Customer pays the difference; user payments cover the gap |
| New total = credit | Even swap; a nominal `Cash` payment covers the invoice internally |
| New total < credit | Surplus issued as store credit via `coale_pos.api.store_credit.issue_store_credit` |

The function returns `{ success, credit_note_name, sales_invoice_name, settlement }`.

Permission: `can_process_return` is checked at the start of `process_exchange`. The caller must also have `POS Access` to the profile.

---

## Policy checks

`coale_pos.api.past_orders.check_return_policy(source_invoice)` is called when opening the return dialog from Past Orders. If the invoice is outside the return window (e.g. more than 30 days old), a policy warning appears in the orange panel:

```
⚠ This return may be outside the return window.
```

The warning does not block the return — it is advisory only.

---

## Background behaviour

- `posStore.isReturn` (`true`/`false`) and `posStore.isExchange` drive the UI state.
- `posStore.returnAgainst` holds the source invoice name.
- `posStore.returnItems` holds the items being returned (negative qty).
- `posStore.newSaleItems` holds the new items in exchange mode.
- `posStore.returnTotal` and `posStore.newSaleTotal` are computed sums.
- `posStore.exchangeDifference = newSaleTotal − returnTotal` (positive = customer pays).
- Toggling return mode off (`exitReturnMode()`) clears all return state and resets to a normal cart.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| Return Mode button not visible | User lacks `can_process_return` | Grant permission in [POS Role Permission](../reference/pos-role-permission.md) |
| "Original invoice reference is required" | Exchange submitted without a source invoice | Link a source invoice first |
| "No return items provided" | Attempting an exchange without selecting any return items | Add items from the source invoice to the return section |
| "No new items provided. Use return flow instead." | Exchange submitted with return items but no new items | Switch to **Refund** mode or add new items |
| Credit note created but new invoice fails | Unresolvable warehouse or item configuration | Check bench logs for `Coale POS Exchange` errors; the credit note may need manual cancellation |

---

## Related pages

- [Past Orders](past-orders.md)
- [Store and Customer Credit](store-and-customer-credit.md)
- [Payments and Split Tender](payments-and-split-tender.md)
- [POS Role Permission](../reference/pos-role-permission.md)
