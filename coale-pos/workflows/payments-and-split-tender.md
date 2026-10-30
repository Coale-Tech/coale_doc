---
title: Payments and Split Tender
order: 50
---

The `PaymentDialog` handles all tender collection after the cashier clicks **Checkout**. It supports single and split payments, change calculation, store credit, gift cards, overpayment credit, tips, and contactless/QR payments.

![Payment dialog open showing amount due and Cash payment method](../images/payments-01-dialog-open.png)

## Prerequisites

- Cart must have at least one item.
- A POS Session must be open.
- Payment methods must be configured on the POS Profile (Desk → POS Profile → **Payment Methods** table).

---

## Dialog layout

The dialog (`data-pos="payment-dialog"`, size `5xl`) has two columns:

**Left column (5/12)**:
- Amount Due banner (with progress bar when partially paid)
- Payment Methods list
- More Options (collapsible)
- Payment Notes textarea
- Order Details (collapsible)

**Right column (7/12)**:
- `NumberPad.vue` — numeric pad with 0–9, decimal, and Enter
- Reference display showing currently selected method and input

---

## Amount Due banner

The banner shows:
- The mode label badge (e.g. `Return`, `Exchange`) when applicable.
- Order name if the payment is for a finalised order.
- **Amount Due** (grand total) in large 3xl text.
- A progress bar filling left-to-right as payments are entered.
- **Paid** and **Remaining** (or **Change Due** when overpaid) amounts.
- An offline warning banner if the device is not connected.

---

## Single payment

![Cash payment method selected with number pad](../images/payments-02-cash-selected.png)

1. In the **Payment Methods** list, click the method row (e.g. **Cash**). The row highlights and the number pad activates.
2. The number pad is pre-filled with the full remaining amount.
3. Edit the amount with the number pad or type directly.
4. If the method requires a reference number (e.g. **Cheque**), a **Reference / Transaction ID** input appears below the method row.
5. Click **Complete Payment** when the remaining amount reaches zero (or below — see Change).

---

## Split tender

To pay with more than one method:

1. Select the first method and enter a partial amount.
2. Click a second method row. The first method retains its entered amount.
3. Enter the balance on the second method.
4. The progress bar updates and the **Remaining** counter counts down to zero.

Remove an applied method by clicking the **×** on its row (visible after an amount is entered). Up to the full list of configured payment methods can be active simultaneously.

---

## Change

When cash tendered exceeds the amount due, the dialog shows:

```
Remaining   →   Change Due   KES 50.00
```

The change amount is passed to `ReceiptSendDialog` on completion and displayed in the amber **Change** banner.

---

## More Options

Click **More Options** to expand the options section with tabs:

![More options panel showing tabs for Tip, Store Credit, Gift Card, etc.](../images/payments-03-more-options.png)

### Tip

Preset buttons: 5%, 10%, 15%, 20%, and **Custom**. Selecting a preset calculates the tip on the current total and adds it to the amount due. A **Clear** button removes the tip.

Custom tip: type any amount in the free-form input.

### Store Credit

Displays the customer's available store credit (via `StoreCreditInput.vue`). Enter an amount up to the lesser of the credit balance and the remaining amount due. The credit is deducted from the amount the customer must pay in cash.

See [Store and Customer Credit](store-and-customer-credit.md) for how credit is issued.

### Gift Card

Enter a gift card code (via `GiftCardInput.vue`). The backend validates the card and returns its balance via `coale_pos.api.gift_card.validate_gift_card`. Enter the amount to redeem (up to the card balance or the remaining amount, whichever is lower).

See [Gift Cards](gift-cards.md).

### Overpayment Credit

If the customer has a prior overpayment credit (`OverpaymentCredit.vue`), enter an amount to apply it. This is distinct from store credit; it comes from previous transactions where the customer paid more than the invoice total.

### Contactless

![Contactless payment tabs (QR, NFC)](../images/payments-04-contactless.png)

The `ContactlessPayment.vue` component presents three sub-tabs:

**QR Code**:
1. Click **Generate QR Payment**.
2. The component calls `coale_pos.api.contactless_payment.generate_qr_payment` with the remaining amount and the outstanding invoice reference (if any).
3. The server stores the payment reference in the Frappe cache for 10 minutes.
4. A payment reference code is shown (the full QR image is not rendered in the current sandbox; only the reference text is visible).
5. The component polls `verify_qr_payment` every few seconds. When confirmed, a green ✓ **Payment Received!** state appears.
6. On timeout the QR expires; click **Generate New QR** to retry.

**NFC** (tap-to-pay):
1. Click the NFC button to activate the Web NFC API.
2. Tap the payment card/device.
3. Status updates from `pending` → `processing` → `success`.

> **Unverified:** NFC tap-to-pay requires the Web NFC API which is supported in Chrome on Android only as of 2025. It was not tested on the sandbox device.

**Payment method selection**: once a contactless payment is confirmed, the component emits `payment-complete` with the transaction amount, and the parent dialog records it against the selected payment method (defaults to a `QR Code` or `NFC` mode of payment that must exist in the POS Profile).

### Tax / KRA

- **Customer Tax PIN**: freeform input for the customer's KRA PIN (PIN number). Saved to the invoice for B2B e-invoicing.
- **Sign Invoice with KRA** checkbox: overrides the POS Profile's `custom_enable_etims_signing` flag for this individual transaction. Use this when a walk-in customer produces a PIN that triggers B2B eTIMS requirements. See [eTIMS Signing at Checkout](etims-signing-at-checkout.md).

---

## Payment notes

A two-row textarea at the bottom of the left column allows the cashier to attach a free-text note to the payment. The note is stored on the Sales Invoice.

---

## Order Details (collapsible)

Expand to see a read-only summary of the cart items: names, quantities, rates, and subtotals. Useful for verifying the order before completing payment.

---

## Completing payment

Click **Complete Payment** when the progress bar is full (remaining ≤ 0). The button is disabled otherwise.

What happens next:
1. `posStore.checkout()` is called, which calls `coale_pos.api.pos.submit_pos_invoice` (or the offline path).
2. If eTIMS signing is enabled on the POS Profile and `etims_wait_before_print` is on, the system waits up to `etims_print_wait_seconds` (default 6 s) for KRA signing before printing. See [eTIMS Signing at Checkout](etims-signing-at-checkout.md).
3. The payment dialog closes and `ReceiptSendDialog` opens. See [Receipts and Printing](receipts-and-printing.md).

---

## Return and exchange modes

In return mode the dialog shows **Refund Amount** instead of **Amount Due**. The amount is negative (a payment out). The cashier selects the refund method (typically **Cash**) and confirms.

In exchange mode:
- If new items cost more than the returned items (positive difference), the customer pays the difference.
- If equal, the dialog shows **Even exchange — no payment needed** and the complete button fires immediately.
- If returned items exceed new items, the surplus is issued as store credit.

See [Returns and Exchanges](returns-and-exchanges.md).

---

## Outstanding invoice payment

When the cashier opens a held/outstanding invoice from `PendingOrdersList` and clicks **Complete Payment**, the dialog opens with the outstanding amount pre-filled and the order name shown. The same payment flow applies.

---

## Background behaviour

- `paymentAmounts` is a reactive object keyed by `mode_of_payment` storing the tendered amount per method.
- `totalPaidAmount` sums all `paymentAmounts` plus `storeCreditAmount`, `giftCardAmount`, and `overpaymentAmount`.
- `remainingAmount = amountDue − totalPaidAmount`.
- `canWriteOff` shows a **Write off** link when the remaining amount is below the POS Profile's write-off threshold.
- `loadingPaymentMethods` state shows a spinner while methods are fetched; `paymentMethods` comes from `posStore.paymentMethods`.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "No payment methods configured" | POS Profile has no Payment Methods rows | Add methods in Desk → POS Profile → Payment Methods |
| **Complete Payment** remains disabled | Total paid < amount due | Enter an amount ≥ remaining balance |
| QR payment shows only reference text, no image | `html5-qrcode` QR renderer not loaded | The QR library may need an additional canvas dependency; check the browser console |
| "Offline Mode" banner in dialog | Device is offline | Payment will save locally and sync on reconnect; see [Offline Mode and Sync](offline-mode-and-sync.md) |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [Receipts and Printing](receipts-and-printing.md)
- [Store and Customer Credit](store-and-customer-credit.md)
- [Gift Cards](gift-cards.md)
- [Returns and Exchanges](returns-and-exchanges.md)
- [eTIMS Signing at Checkout](etims-signing-at-checkout.md)
