---
title: Pay a supplier
order: 20
---

Settle supplier invoices in cash from the float. The app posts a submitted Payment Entry of type Pay, from the petty cash account to the supplier's payable account.

![Pay Supplier dialog](../images/pay-a-supplier-01-dialog.png)

## Prerequisites

- A float with enough balance.
- Submit access to Payment Entry and read access to Supplier.
- Optional: outstanding Purchase Invoices for the supplier.

## Steps

1. On the **Dashboard**, choose **Pay Supplier**.
2. Pick the **Supplier**. The dialog loads the supplier's payable account and outstanding invoices.
3. Enter the **Payment Amount** and, if needed, the mode of payment (default **Cash**), reference number and remarks.
4. Tick the invoices to settle and choose **Auto-Allocate**, or type an allocation for each. The dialog marks an allocation that is above the invoice's outstanding amount, and the total allocated cannot exceed the payment.
5. Choose **Create Payment Entry**. Selecting an invoice name opens its details (items, taxes and earlier payments).

The **Payments** tab has a second form, **New Payment**, which calls the same server method with the supplier fixed as the party.

## What the system does

`pay_supplier_with_references` rejects an amount of zero or less and a balance below the amount, then creates and submits a Payment Entry with `paid_from` set to the petty cash account, `paid_to` to the supplier's payable account, and the float's cost centre. Each allocation above zero becomes a reference row. If you give no reference number it uses `PC-<posting date>-<supplier>`. With no allocations the entry has no reference rows.

> **Unverified:** how ERPNext treats an unallocated Payment Entry (as an advance) was not tested against a live site for this page.

## Verify

The toast shows the Payment Entry name and supplier. It appears in the **Payments** tab and the invoices' outstanding amounts fall by what you allocated.
