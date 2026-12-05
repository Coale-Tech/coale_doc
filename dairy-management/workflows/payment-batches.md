---
title: Payment batches
order: 90
---

A [Milk Payment Batch](../reference/milk-payment-batch.md) turns a posted settlement into a disbursement list: for each supplier, the net amount, the payment method and the mobile money number or bank account to pay. Use it as the schedule you work from or export to your payment channel.

The batch does not send money. The app does not call M-Pesa or a bank; you pay from your own channel or with an ERPNext Payment Entry, and then link that entry on the settlement.

## Prerequisites

- A [Milk Settlement](settlement-engine.md) that is submitted with status **Posted**.
- Mobile money numbers or bank accounts on the [supplier profiles](supplier-and-farmer-setup.md).

## 1. Create the batch

Open `/desk/milk-payment-batch` and choose **Add Milk Payment Batch**.

![Milk Payment Batch list](../images/milk-payment-batch-01-list.png)

1. Choose the **Settlement**. The link offers only submitted settlements with status Posted.
2. Set the **Payment Date** and, if you wish, the **Payment Method** of the batch (M-Pesa, Bank Transfer, Cheque or Mixed).
3. Save the batch.
4. Press **Populate from Settlement**. The button appears once the batch is saved, has a settlement and has no lines.

Each settlement line becomes a payment line with:

| Column | Value |
|---|---|
| Supplier Profile, Supplier | From the settlement line |
| Amount | The line's net amount |
| Payment Method | **M-Pesa** if the profile has a Mobile Money No, otherwise **Bank Transfer** |
| Mobile Money No, Bank Account | Copied from the profile |
| Status | Pending |

![Milk Payment Batch with payment lines](../images/milk-payment-batch-02-form.png)

## 2. Totals

On every save the header shows the supplier count, the **Total Amount** (sum of the lines) and the counts of lines whose status is Confirmed (**Successful Payments**) and Failed (**Failed Payments**). The sample batch `MPB-2026-00001` for settlement `MST-2026-0001` has six lines and a total of Sh 108,175.77: five by M-Pesa and one (Achieng Odhiambo, who has a bank account but no mobile number) by bank transfer.

## 3. After paying

Pay the suppliers from your channel, then create and submit an ERPNext Payment Entry and link it on the settlement to mark it **Paid** (see [Settlement engine](settlement-engine.md)). The line and batch **Status** fields are read-only in the form.

## Common errors

| Message | Fix |
|---|---|
| Please select a Settlement first. | Choose a settlement before pressing **Populate from Settlement**. |
