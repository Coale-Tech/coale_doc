---
title: eTIMS Purchase Order Tracking
order: 100
---

# eTIMS Purchase Order Tracking

## Purpose

**eTIMS Purchase Order Tracking** keeps a local audit trail from a Purchase Order to its invoice and payment. It never talks to KRA. Records are created only through the API described in [Purchase orders](../workflows/purchase-orders.md); no button or hook creates them.

Desk URL: `/desk/etims-purchase-order-tracking`

![Tracking record for a sandbox draft Purchase Order](../images/etims-purchase-order-tracking-01-form.png)

Every time you open a tracking form, Desk shows this error:

![Server Error when opening any tracking record](../images/etims-purchase-order-tracking-02-server-error.png)

The DocType's `links` (connections) declare `link_fieldname` values (`purchase_order`, `invoice`, `payment_entry`, `supplier`) that are this DocType's own fields, not fields on the target DocTypes. When Desk counts connections it queries, for example, `Purchase Order.purchase_order` and fails with `Unknown column 'purchase_order' in 'WHERE'`. Close the dialog to use the form.

## Fields

All data fields are read-only.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Purchase Order | `purchase_order` | Link (Purchase Order) | Yes | Title field. In list view and filter. |
| Supplier | `supplier` | Link (Supplier) | Yes | In list view and filter. |
| Transaction Date | `transaction_date` | Date | Yes | In list view and filter. |
| Expected Delivery Date | `delivery_date` | Date | No | PO `schedule_date`, or the transaction date if that is empty. |
| Total Amount | `total_amount` | Currency | No | PO `grand_total`. Must be > 0. In list view. |
| Currency | `currency` | Link (Currency) | No | Default `KES`. |
| Items Summary | `items_summary` | Small Text | No | For example "1 item(s): Consulting". |
| Invoice Status | `status_section` | Section Break | — | Layout. |
| Status | `status` | Select | No | `Pending Invoice` (default), `Invoiced`, `Verified`, `Paid`. In list view and filter. |
| Purchase Invoice | `invoice` | Link (Purchase Invoice) | No | In filter. |
| Invoice Date | `invoice_date` | Date | No | |
| Invoice Amount | `invoice_amount` | Currency | No | Must be > 0 when set. |
| Invoice Verified | `invoice_verified` | Check | No | Default 0. In list view and filter. |
| Verification Date | `verification_date` | Datetime | No | |
| Payment Status | `payment_section` | Section Break | — | Shown when `status == 'Paid'`. |
| Payment Entry | `payment_entry` | Link (Payment Entry) | No | In filter. |
| Payment Date | `payment_date` | Datetime | No | |
| eTIMS Verification Details | `qr_code_section` | Section Break | — | Shown when `invoice_verified == 1`. |
| QR Code | `qr_code` | Small Text | No | No code sets it. |
| KRA Invoice Number | `kra_invoice_number` | Data | No | No code sets it. |
| Audit Information | `audit_section` | Section Break | — | Layout. |
| Reconciled By | `reconciled_by` | Link (User) | No | See the controller note below. |
| Reconciled On | `reconciled_on` | Datetime | No | See the controller note below. |

## Naming and structure

- `autoname()` sets `PO-TRACK-{purchase_order}`, for example `PO-TRACK-PUR-ORD-2026-00001`.
- Sorted by `transaction_date` descending. Track changes is on. Not submittable.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | All |
| Purchase User | Yes | No | Yes | No | Email, Export, Print, Report, Share |
| Accounts User | Yes | No | No | No | Email, Export, Print, Report, Share |
| eTIMS Administrator | Yes | Yes | Yes | No | Email, Export, Print, Report |

## Controller behaviour

- `validate`: `status` must be one of the four options ("Status must be one of: ..."). `total_amount` and `invoice_amount`, when set, must be greater than zero ("Total Amount must be greater than zero" / "Invoice Amount must be greater than zero").
- `before_save`: if `items_summary` is empty, it builds one from the first three PO items.
- `on_update`: sets `reconciled_by` / `reconciled_on` on the in-memory document after the save has already been written, so they are **never persisted**. Verified: the sandbox record has both empty.
- `api.py` exposes `get_tracking_summary(purchase_order)` (read permission) and `reconcile_invoice(invoice_name)` (write permission; delegates to `reconcile_purchase_with_invoice`).
- `controllers.py` is an unused stub. `lists.py` provides a portal `get_list_context` (title, sidebar, search, Refresh toolbar).

## Related

- [Purchase orders](../workflows/purchase-orders.md)
- [Invoice checker](../workflows/invoice-checker.md)
- [Payment validation](../workflows/payment-validation.md)
