---
title: Gift Cards
order: 130
---

Gift Cards are stored-value instruments that can be sold at the counter, given as rewards, and redeemed as a partial or full payment method. Each card has a unique `XXXX-XXXX-XXXX` code and an auditable transaction history. The issuing and redemption flow is handled by `coale_pos/api/gift_card.py`, with the frontend `GiftCardInput` component in the payment dialog.

## Prerequisites

- **POS Role Permission `can_manage_gift_cards`** is required to issue and top-up cards.
- **POS Role Permission `can_redeem_gift_card`** is required to check a balance or redeem.
- Both roles must be configured in Coale POS → POS Role Permission.

See [Roles and Permissions](../getting-started/roles-and-permissions.md).

## Issuing a gift card

### 1. Open the gift card management panel

Gift cards are issued from Desk or through a dedicated POS manager action. In Desk, navigate to **Coale POS > Gift Card > New**.

Alternatively, from the POS cashier UI, call the whitelisted API directly or use the manager panel (if surfaced by the POS Profile).

### 2. Fill in the details

| Field | Typical value | Notes |
|---|---|---|
| Amount | e.g., KES 2,000 | Must be > 0. |
| Customer (optional) | Wanjiku General Store | If set, records who bought the card. |
| Recipient Name | Wanjiku Test | Free text; used on the receipt. |
| Recipient Email | — | Optional; not auto-sent. |
| Expiry Months | 12 | Computed as `add_months(today, N)`. Default 12. |

### 3. What the server does

`create_gift_card(amount, customer, recipient_name, recipient_email, expiry_months)`:

1. Validates `can_manage_gift_cards`.
2. Calls `_generate_gift_card_code()` — generates random 12-char alphanumeric and checks `frappe.db.exists("Gift Card", {"code": code})` in a loop until unique.
3. Creates the `Gift Card` document with `initial_balance = current_balance = amount`.
4. Appends a `Purchase` row to the `transactions` child table.
5. Sets `expiry_date = add_months(nowdate(), expiry_months)`.
6. Returns the code, name, balance, and expiry date.

![Gift Card GC-2026-00001 with KES 2,000 initial balance for Wanjiku Test](../images/gift-cards-01-gift-card-form.png)

The sandbox gift card `GC-2026-00001` was issued with:

| | Value |
|---|---|
| Code | DOCS-GFTC-ABCD |
| Initial balance | KES 2,000.00 |
| Current balance | KES 2,000.00 |
| Recipient | Wanjiku Test |
| Expiry | 2027-10-30 |
| Status | Active |

> The code shown in the example (`DOCS-GFTC-ABCD`) was created directly by supplying a known code for documentation; production codes are randomly generated in `XXXX-XXXX-XXXX` format.

## Checking the balance at checkout

When a customer presents a gift card at the counter, the cashier enters the code in the **Payment** dialog. The `GiftCardInput` component auto-formats input as `XXXX-XXXX-XXXX` and calls `coale_pos.api.gift_card.check_balance` after clicking **Look Up**.

The API:

1. Validates `can_redeem_gift_card`.
2. Looks up the card by `code`.
3. Checks `expiry_date`; marks the card `Expired` if past today.
4. Rejects non-`Active` cards with a status message.
5. Returns `{ success: true, gift_card: { code, balance, expiry_date, status, ... } }`.

The component then sets `appliedAmount = min(card.balance, amountDue)` and emits the `apply` event to the payment dialog, pre-filling the gift card payment amount.

## Redeeming a gift card

The cashier proceeds with the payment dialog. When the invoice is confirmed, the checkout flow calls `coale_pos.api.gift_card.redeem(code, amount, invoice_name)`:

1. Re-reads `current_balance` with `for_update=True` (database row lock) to prevent two concurrent redemptions from double-spending the same balance.
2. Rejects if `amount > current_balance`.
3. Calculates `new_balance = current_balance − amount`.
4. Sets `status = "Fully Redeemed"` when `new_balance == 0`.
5. Appends a `Redemption` row to `transactions` with `balance_after = new_balance`.
6. Saves the document.

## Partial redemption

When the gift card balance is less than the total due, `appliedAmount = card.balance`. The payment dialog shows the remaining balance as a second payment method to be collected via another tender (cash, M-PESA, etc.).

### Worked example

| | |
|---|---|
| Cart total | KES 1,500.00 |
| Gift card balance | KES 2,000.00 |
| Amount to redeem | KES 1,500.00 |
| Remaining balance after | KES 500.00 |

The card's `current_balance` is decremented to KES 500.00; status remains `Active`.

## Topping up a gift card

Managers with `can_manage_gift_cards` can add value to an existing card via `top_up(code, amount)`:

1. The card must exist and not be `Inactive`.
2. `current_balance += amount`.
3. If the card was `Fully Redeemed`, status resets to `Active`.
4. A `Top-Up` row is appended to `transactions`.

In Desk: open the Gift Card record, or call the API directly.

## Expiry handling

The `check_balance` API sets status to `Expired` the first time a balance check is done after `expiry_date`. After that, `redeem` also checks expiry and rejects the redemption. Expired cards cannot be redeemed; they can be extended by updating `expiry_date` in Desk (requires System Manager or POS Manager with write access).

## Audit and history

Open the Gift Card in Desk to view the full **Transaction History** child table. Each row shows:

- `transaction_type` (Purchase / Redemption / Top-Up / Refund)
- `amount` (absolute value)
- `balance_after`
- `invoice` (linked Sales Invoice, for redemptions)
- `transaction_date` and `user`

See [Gift Card Transaction](../reference/gift-card-transaction.md) for field-level documentation.

## Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Gift card not found` | Code doesn't match any record. | Check capitalisation (codes are stored uppercase). |
| `Gift card has expired` | Past `expiry_date`. | Extend the expiry date in Desk or issue a new card. |
| `Gift card is Fully Redeemed` | Balance is zero. | Top-up the card or issue a new one. |
| `Insufficient balance. Available: N` | Requested redemption > current balance. | Reduce the redemption amount; collect the remainder as cash. |
| `Permission denied` (create) | User lacks `can_manage_gift_cards`. | POS Manager grants the permission in POS Role Permission. |
