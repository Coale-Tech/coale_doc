---
title: Purchase orders
order: 70
---

# Purchase orders

## Goal

Track a Purchase Order locally from order, to invoice, to payment for audit purposes. Purchase Orders are **not** sent to KRA. This feature exists only as server API functions in `custom_methods/purchase_order.py`. No hook, form script or button calls them, and the Purchase Order form has no eTIMS button. You run them from code, the System Console, or an API client.

## Prerequisites

- A Purchase Order (a draft is enough).
- Create permission on [eTIMS Purchase Order Tracking](../reference/etims-purchase-order-tracking.md) to create tracking records, and write permission to update them.

## Steps

1. **Create the tracking record.** Call `kenya_etims_compliance.custom_methods.purchase_order.send_purchase_order_to_etims` with `purchase_order_name`. For example, from the System Console:

   ```python
   from kenya_etims_compliance.custom_methods.purchase_order import send_purchase_order_to_etims
   send_purchase_order_to_etims("PUR-ORD-2026-00001")
   ```

   Result on the documentation site (a draft PO for `DOCS-Purchases-Supplier`, 2 × Consulting at 500):

   ```
   {'success': True, 'tracking_id': 'PO-TRACK-PUR-ORD-2026-00001', 'message': 'Purchase Order tracking created'}
   ```

   A second call returns `success: True` with "Purchase Order already tracked". On `DoesNotExistError` / `ValidationError` it logs "PO Tracking Error" and returns `success: False` with "Failed to track Purchase Order: ...".

2. **Review the record** at `/desk/etims-purchase-order-tracking`.

   ![Tracking list](../images/purchase-orders-01-tracking-list.png)

   Opening the record shows a Server Error dialog caused by the DocType's broken connection links (see the [reference page](../reference/etims-purchase-order-tracking.md)). Close it to see the form.

   ![Tracking form](../images/etims-purchase-order-tracking-01-form.png)

3. **Link the invoice.** `reconcile_purchase_with_invoice(invoice_name)` (also available as `doctype...etims_purchase_order_tracking.api.reconcile_invoice`) is meant to copy invoice number, date, amount and verification status onto the record and set the status to `Invoiced` or `Verified`.
4. **Mark it paid.** `update_po_payment_status(invoice_name, payment_entry)` is meant to set `payment_entry`, `payment_date` and status `Paid`.

**Steps 3 and 4 do not work.** Both functions read `invoice.purchase_order`, a field that does not exist on Purchase Invoice header (the PO link lives on the item rows). Verified: both raise `AttributeError: 'PurchaseInvoice' object has no attribute 'purchase_order'`. As a result, no tracking record ever moves past `Pending Invoice`.

## Query functions

All require read permission on eTIMS Purchase Order Tracking.

| Function | Arguments | Returns |
|---|---|---|
| `get_po_tracking_summary` | `purchase_order` | `{tracked, status, invoice, verified, paid, tracking_id}`, or `{tracked: False, status: "Not Tracked"}` |
| `get_all_unreconciled_pos` | — | `{unreconciled_pos, count, total_amount}` for status `Pending Invoice` / `Invoiced` |
| `get_supplier_po_status` | `supplier` | `{supplier, total_pos, pending_invoices, invoiced_not_verified, verified, paid}` |
| `api.get_tracking_summary` | `purchase_order` | `{tracking_id, status, invoice, verified, paid}` or `None` |

## Background behaviour

None. There is no scheduled job, no document hook and no KRA call.

## How to verify

Open the record and confirm the name `PO-TRACK-<PO name>`, the supplier and amount, and the status `Pending Invoice`.

## Common errors

| Message | Cause |
|---|---|
| Server Error: `Unknown column 'purchase_order' in 'WHERE'` | Shown when you open any tracking form. Caused by the DocType's connection links. Harmless; close it. |
| `AttributeError: 'PurchaseInvoice' object has no attribute 'purchase_order'` | Steps 3 and 4. This is an app bug. |
| "Permission Denied: you do not have create permission for eTIMS Purchase Order Tracking." | Your role lacks create/write/read as required. |
| "Total Amount must be greater than zero" | The PO grand total is 0. |
