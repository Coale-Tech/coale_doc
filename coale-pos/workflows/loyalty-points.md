---
title: Loyalty Points
order: 150
---

Coale POS integrates with ERPNext's native **Loyalty Program** module. Points are earned on every sale, stored in ERPNext's `Loyalty Point Entry` records, and can be redeemed in the POS payment dialog. The `LoyaltyPanel` component in the cart sidebar shows the customer's balance and lets the cashier initiate redemption. The server logic lives in `coale_pos/api/loyalty.py`.

## How loyalty points work

ERPNext Loyalty Programs use two factors:

- **Collection factor** (`collection_factor`): how many currency units equal one point. For example, a `collection_factor` of 100 means the customer earns 1 point for every KES 100 spent.
- **Conversion factor** (`conversion_factor`): the monetary value of one point when redeeming. For example, `conversion_factor` of 1.0 means 1 point = KES 1.00.

Coale POS reads these factors via `erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details_with_points`, which includes tier information if the program uses tiers.

## Prerequisites

- The customer must be linked to a Loyalty Program: **Customer.loyalty_program** must be set.
- The Loyalty Program must be active (within `from_date` / `to_date` if set).
- The cashier must be online; loyalty points balance is fetched from the server.

## Checking the loyalty balance

When a customer is selected in the POS, the `LoyaltyPanel` automatically calls `coale_pos.api.loyalty.get_customer_loyalty_details(customer, company)`:

1. Gates on `Customer` read permission.
2. Reads `Customer.loyalty_program`.
3. Calls `get_loyalty_program_details_with_points(customer, loyalty_program, expiry_date=today(), ...)` from ERPNext.
4. Returns `{ has_loyalty_program, loyalty_program, points_balance, conversion_factor, points_value, tier_name, collection_factor, total_spent, expense_account, cost_center }`.

The panel displays:

- Current points balance
- Monetary value of the balance (`points_balance × conversion_factor`)
- Tier name (if the program has tiers)
- Points that will be earned on the current sale (preview, computed by `calculate_loyalty_points_earned`)

## Earning points

Points are earned when the invoice is submitted by ERPNext's standard loyalty program hook. Coale POS previews the expected earnings in the `LoyaltyPanel` via `calculate_loyalty_points_earned(customer, grand_total, company)`:

```
points_to_earn = int(grand_total / collection_factor)
```

Example: grand total KES 594.00, `collection_factor` = 100 → **5 points** will be earned.

Points are created as `Loyalty Point Entry` records by ERPNext on invoice submission, not by Coale POS directly.

## Redeeming points

### Step 1: Initiate redemption in the LoyaltyPanel

In the cart sidebar, click **Loyalty** or expand the `LoyaltyPanel`. If the customer has a loyalty program and points, the panel shows a **Redeem** section with a numeric input for the number of points to redeem.

### Step 2: Validate the redemption

As the cashier types a points value, the component calls `validate_loyalty_redemption(customer, points_to_redeem, grand_total, company)`:

1. Gates on `Customer` read permission.
2. Gets `points_balance` and `conversion_factor` from `get_customer_loyalty_details`.
3. Checks `points_to_redeem ≤ points_balance`.
4. Checks `redemption_value = points_to_redeem × conversion_factor ≤ grand_total` (redemption cannot exceed the cart total).
5. Returns `{ valid, redemption_value, message, points_balance_after, expense_account, cost_center }`.

If valid, the component displays the redemption value and lets the cashier confirm.

### Step 3: Apply to invoice

The redemption value is passed to the POS checkout as a payment line of type `Loyalty Points`. ERPNext's `Sales Invoice` handles the `loyalty_points` field to create the `Loyalty Point Entry` deduction.

### Worked example

| | |
|---|---|
| Customer | Wanjiku General Store |
| Loyalty Program | CoaleTech Rewards |
| Collection factor | 100 (1 point per KES 100 spent) |
| Conversion factor | 1.0 (1 point = KES 1.00) |
| Current balance | 150 points = KES 150.00 |
| Cart total | KES 594.00 |

Cashier enters **100** in the redemption input:

- `redemption_value = 100 × 1.0 = KES 100.00`
- KES 100.00 ≤ KES 594.00 ✓
- 100 ≤ 150 ✓
- `points_balance_after = 150 − 100 = 50 points`

The customer pays KES 494.00 in cash; the invoice records 100 loyalty points redeemed.

On the same sale, the customer earns `int(594 / 100) = 5` new points, so the net effect is `50 + 5 = 55 points` remaining after the transaction.

## Enrolling a customer in a Loyalty Program

From the `LoyaltyPanel`, if the customer has no loyalty program, the panel shows an **Enroll** button (only when the cashier has `can_manage_customers`).

Clicking it opens a dialog that calls `get_loyalty_programs(company)` to list valid programs, then calls `enroll_customer_in_loyalty_program(customer, loyalty_program)`:

1. Gates on `Customer` write permission and `can_manage_customers`.
2. Checks `frappe.db.exists("Loyalty Program", loyalty_program)`.
3. If the customer is already enrolled in another program, returns an error (cannot switch from the POS — do this in the Customer record in Desk).
4. Sets `Customer.loyalty_program = loyalty_program` via `frappe.db.set_value`.

## Viewing point history

`get_loyalty_point_entries(customer, loyalty_program, include_expired=False)` returns the customer's full `Loyalty Point Entry` log:

- Positive `loyalty_points` = earned.
- Negative `loyalty_points` = redeemed.
- Filtered to non-expired entries by default (`expiry_date >= today`).
- Returns `total_earned`, `total_redeemed`, and `current_balance` as computed sums.

The `LoyaltyPanel` can expand a **Point History** section showing the recent entries.

## Offers that grant bonus loyalty points

A [Coale POS Offer](../reference/coale-pos-offer.md) with `offer_type = "Loyalty Points"` awards extra points when it qualifies. The reward payload includes `loyalty_program` and `loyalty_points` (a fixed integer). These are additive to the points earned from the sale amount.

## Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Customer not enrolled in loyalty program` | `Customer.loyalty_program` is blank. | Enroll via the LoyaltyPanel or set in Desk. |
| `Customer is already enrolled in {program}` | Trying to enroll in a second program. | Change the loyalty program in the Customer record in Desk. |
| `Loyalty program has no redemption value configured` | `conversion_factor = 0`. | Set conversion factor in the Loyalty Program record. |
| `Insufficient loyalty points. Available: N` | `points_to_redeem > points_balance`. | Reduce the redemption amount. |
| `Redemption value exceeds total` | `points × conversion_factor > grand_total`. | Use fewer points (max = `int(grand_total / conversion_factor)`). |
| `Could not fetch loyalty details` | ERPNext's `get_loyalty_program_details_with_points` returned empty. | Verify the Loyalty Program is active and the customer is enrolled. |
