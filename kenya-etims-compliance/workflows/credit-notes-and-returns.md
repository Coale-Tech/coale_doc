---
title: Credit Notes and Returns
order: 20
---

# Credit Notes and Returns

A credit note (return invoice) in ERPNext is a Sales Invoice with **Is Return (Credit Note)** ticked and a **Return Against** link pointing at the original invoice. The eTIMS app maps this to a KRA reverse-invoice submission with a mandatory reason code. This page covers the full flow from creating the credit note in ERPNext through KRA acceptance.

## Goal

Issue a KRA-compliant credit note that references the original fiscal invoice and carries the mandatory refund reason code.

## Prerequisites

- The original Sales Invoice must already be submitted and registered in eTIMS (`custom_update_sales_to_etims = 1`).
- The **eTIMS Credit Note Reason** fixture must be loaded (installed automatically). Nine reasons ship with the app — see the [eTIMS Credit Note Reason](../reference/etims-credit-note-reason.md) reference.
- The user must have the **eTIMS Sales Clerk** role (or equivalent write access to Sales Invoice).

## Step-by-step procedure

### 1. Create the return invoice

Open the original Sales Invoice and click **Create > Return / Credit Note**. ERPNext opens a new Sales Invoice pre-filled with:

- **Is Return (Credit Note)**: checked
- **Return Against**: set to the original invoice name
- Negative quantities for all items
- `custom_receipt_type_code` auto-set to `R` (Credit Note after Sale) by the form script (`updateSalesType`)

### 2. Set the credit note reason

Scroll to the **eTIMS Information** section. The **Credit Note Reason Code** field is visible only when `is_return = 1`. Select the reason that applies:

| Code | Description | Applies to |
|---|---|---|
| `01` | Missing Quantity | Sales and Purchase |
| `02` | Damaged Goods | Sales and Purchase |
| `03` | Overcharge | Sales and Purchase |
| `04` | Wrong Information | Sales and Purchase |
| `05` | Raw Material Shortage | Purchase only |
| `06` | Change of Mind | Sales only |
| `07` | Product Recall | Sales and Purchase |
| `08` | Late Delivery | Sales and Purchase |
| `09` | Other | Sales and Purchase |

The form also auto-sets:
- **Sales Type Code** to `N` (Normal) for a credit note (unchanged from normal invoice).
- **Invoice Status Code** to `05` (Credit Note Generated) when the credit note has been accepted by KRA.

### 3. Tick Update Invoice In TIMS

Ensure **Update Invoice In TIMS** is ticked. The app copies this from the original invoice when you create a return, but verify it is checked before submitting.

### 4. Submit the credit note

Click **Submit**. The `before_submit` hook calls `trnsSalesSaveWrReq`, which in turn calls `build_sales_payload`. For a return invoice, `build_sales_payload` calls `sales_return_information` to determine the refund type:

| Condition | `return_status` | KRA payload changes |
|---|---|---|
| `diff_amount > 0` (partial return) | `partial` | Adds `rfdDt` (refund date) and `rfdRsnCd` (reason code) |
| `diff_amount == 0` (full return) | `full` | Adds `cnclReqDt`, `cnclDt`, `rfdDt`, and `rfdRsnCd` |
| `diff_amount < 0` (overage) | `null` | Raises: *"Invalid, return amount is greater than original amount!"* |

The `orgInvcNo` field in the KRA payload is set from `custom_original_invoice_number` on the return Sales Invoice, which ERPNext copies from the original invoice's `custom_invoice_number` at return creation time.

> **Note:** If `custom_original_invoice_number` is `0` or blank, the KRA will reject the submission. Verify the original invoice was registered in eTIMS before creating the return.

### 5. Receipt label for credit notes

The receipt label is set by `get_receipt_label`:

| Mode | Label |
|---|---|
| Normal credit note | `NC` (Normal Credit) |
| Copy of a credit note | `CC` (Copy Credit) |
| Training mode credit note | `TC` (Training Credit) |
| Draft credit note (proforma) | `PS` (Proforma Sale — always for drafts) |

This label appears in the printed receipt as part of the Control Unit Invoice No: for example `NC-CU001/42`.

### 6. Background processing

Credit note queue processing is identical to normal invoices (see [Invoice Queue and Retry](invoice-queue-and-retry.md)). After KRA accepts the submission:

- Fiscal fields are written to the credit note Sales Invoice.
- An **eTIMS Sales Receipt** is created and linked to the credit note.
- A QR code PNG is generated and attached.

![Credit note return invoice form](../images/credit-notes-01-return-form.png)

*Submitted credit note invoice. The **Return Against** field links the original, and the eTIMS Information section shows Receipt Type Code = R.*

## Partial vs full return

ERPNext allows partial returns (returning fewer items than were originally invoiced). The app handles these automatically:

- **Full return** (`grand_total` of return equals `grand_total` of original): KRA payload includes both the cancellation date fields and the refund fields.
- **Partial return** (`grand_total` of return is less than `grand_total` of original): KRA payload includes only the refund date and reason.
- **Overage** (return amount exceeds original): blocked at `before_submit` with a validation error.

## Common errors

| Symptom | Likely cause | Fix |
|---|---|---|
| `Invalid, return amount is greater than original amount!` | Return qty/amount exceeds original | Reduce the return quantity or rate. |
| KRA rejects with *"Original invoice not found"* | `custom_original_invoice_number` is 0 | Ensure the original invoice has `custom_invoice_number` set (must be registered in eTIMS first). |
| Credit Note Reason Code field not visible | `is_return` is not checked | Use **Create > Return / Credit Note** from the original invoice, not a fresh new invoice. |
| Receipt label shows `NS` instead of `NC` | Form script not running | Reload the form or check browser console for JS errors. |

## Related pages

- [Sales Invoice Sync](sales-invoice-sync.md)
- [Invoice Queue and Retry](invoice-queue-and-retry.md)
- [eTIMS Credit Note Reason](../reference/etims-credit-note-reason.md)
- [Sales Invoice Custom Fields](../reference/sales-invoice-custom-fields.md)
