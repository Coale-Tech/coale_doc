---
title: Gift Card Transaction
order: 140
---

**Gift Card Transaction** is a child-table DocType that records every balance-affecting event on a [Gift Card](gift-card.md). Each row is appended by the `gift_card.py` API and is never edited or deleted after creation, making the table an append-only audit ledger.

## DocType properties

- **Is Table** (`istable: 1`): can only exist as a child of `Gift Card`.
- **Not submittable**.
- **Track changes**: no.
- **Permissions**: inherited from the parent `Gift Card`.
- **Naming**: Random.

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Transaction Type** | `transaction_type` | Select | ✓ | One of `Purchase`, `Redemption`, `Top-Up`, `Refund`. Set by the API call that creates the row. |
| **Amount** | `amount` | Currency | ✓ | Absolute value of the transaction (always positive). For a `Redemption`, this is the amount deducted. |
| **Balance After** | `balance_after` | Currency | | `current_balance` immediately after this transaction was applied. Computed by the API and stored for audit purposes. **Read-only** in the form. |
| **Invoice** | `invoice` | Link → Sales Invoice | | Populated by `redeem()` when `invoice_name` is passed. Links the redemption to the originating sales transaction. |
| **Date** | `transaction_date` | Datetime | | Timestamp of the transaction. Default `Today` (actually `now_datetime()` in the API). |
| **User** | `user` | Link → User | | `frappe.session.user` at the time of the API call. **Read-only**. |

## Transaction type lifecycle

| Type | Created by | Effect on `current_balance` |
|---|---|---|
| Purchase | `create_gift_card()` | Sets balance to `initial_balance` (no change after this row). |
| Redemption | `redeem()` | Decreases `current_balance` by `amount`. |
| Top-Up | `top_up()` | Increases `current_balance` by `amount`. |
| Refund | Not yet implemented in the API. Reserved for future use. | — |

## Example: reading the ledger

A card issued for KES 2,000 and partially redeemed produces the following rows:

| # | Type | Amount | Balance After | Date |
|---|---|---|---|---|
| 1 | Purchase | 2,000.00 | 2,000.00 | 2026-10-30 10:00 |
| 2 | Redemption | 750.00 | 1,250.00 | 2026-10-30 14:30 |
| 3 | Redemption | 1,250.00 | 0.00 | 2026-11-05 09:15 |

The final `Redemption` triggers `status = "Fully Redeemed"` on the parent `Gift Card`.

## Related pages

- [Gift Card](gift-card.md)
- [Gift Cards workflow](../workflows/gift-cards.md)
