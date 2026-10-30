---
title: Manual Discounts
order: 40
---

A manual discount reduces the cart subtotal by a percentage or a flat amount. It is applied to the order as a whole, not to individual items. Item-level discounts are set directly on each `CartItem`.

![Manual discount expanded with 15% entered and preview shown](../images/manual-discounts-02-percent.png)

## Prerequisites

- The cart must contain at least one item.
- The user must have the `can_apply_manual_discount` permission in their [POS Role Permission](../reference/pos-role-permission.md) record (or be a System Manager).

> **Unverified:** The exact permission key for manual discounts is not declared in `ManualDiscountInput.vue` itself — the component calls `posStore.applyManualDiscount` which validates on the store level. Check `coale_pos.api.permission` and the `pos.js` store if you need to restrict this.

---

## Applying a discount

1. In the cart footer, click **Discount**. The link-row panel expands to show `ManualDiscountInput.vue`.
2. Click the dashed-border **Apply manual discount** button to expand the input row.

![Discount input expanded](../images/manual-discounts-01-expanded.png)

3. Choose the discount type using the segmented control on the left:
   - **%** — percentage of the current subtotal.
   - **Amount** — flat currency amount.

4. Enter a value in the number input:

| Type | Validation rule | Error message |
|------|-----------------|---------------|
| Percentage | 0 < value ≤ 100 | "Percentage cannot exceed 100%" |
| Amount | 0 < value ≤ subtotal | "Discount cannot exceed subtotal" |

5. The **preview line** immediately below the input shows the calculated discount amount in the cart currency (e.g. `Discount amount: KES 89.09`). This updates as you type.

6. Click **Apply** (or press Enter in the input). The discount is written to `posStore.manualDiscount` and reflected in the cart totals.

![Discount applied badge showing 15% (KES 89.09)](../images/manual-discounts-03-applied.png)

---

## Applied discount badge

After applying, the `ManualDiscountInput` collapses to a blue badge that shows:

```
✓  15% discount  (KES 89.09)   ×
```

Click the **×** on the badge to remove the discount. This emits `remove` and calls `posStore.removeManualDiscount()`, resetting the cart total to its undiscounted value.

---

## Interaction with other discounts

| Discount type | Stacking behaviour |
|--------------|-------------------|
| Manual discount | One active at a time; applying a second replaces the first |
| Item-level discount | Applied per line item before the subtotal; the manual discount is then applied to the already-discounted subtotal |
| Coupon / offer | See [Offers and Coupons](offers-and-coupons.md); these may apply before or after the manual discount depending on configuration |

The cart total displayed is:

```
Total = (Subtotal − item-level discounts − manual discount) + Tax
```

---

## Limits and approval gates

By default, `ManualDiscountInput` enforces only its own validation rules (≤ 100% / ≤ subtotal). If your organisation requires manager approval for discounts above a threshold, configure the `max_discount_percent` field in [Coale POS Settings](../reference/coale-pos-settings.md) and set up an [Approval](approvals.md) rule for the `manual_discount` action.

> **Unverified:** The exact POS Settings field name and the approval-trigger code path for discount thresholds were not verified in the sandbox. Check `coale_pos.api.approvals.py` for the `can_apply_manual_discount` guard if you plan to enforce this.

---

## Background behaviour

The `apply` event emitted by `ManualDiscountInput.vue` carries `{ type: 'percentage' | 'amount', value: number }`. `CartPanel.vue` handles it via `handleManualDiscount(discount)`, which calls `posStore.applyManualDiscount(discount)`. The store recalculates `posStore.grandTotal` reactively.

`removeDiscount()` emits `remove` which calls `posStore.removeManualDiscount()`.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Please enter a discount value" | Value is empty or zero | Enter a positive number |
| "Percentage cannot exceed 100%" | Value > 100 | Reduce to ≤ 100 |
| "Discount cannot exceed subtotal" | Flat amount > cart subtotal | Enter an amount ≤ the subtotal |
| Apply button disabled | `discountValue` is 0 or `isApplying` is true | Wait for the current apply to finish or enter a non-zero value |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [Payments and Split Tender](payments-and-split-tender.md)
- [Offers and Coupons](offers-and-coupons.md)
- [Approvals](approvals.md)
- [POS Role Permission](../reference/pos-role-permission.md)
