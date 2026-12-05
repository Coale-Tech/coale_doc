---
title: External Counsel Invoice
order: 30
---

An External Counsel Invoice is a bill from an outside firm against an [External Counsel Engagement](external-counsel-engagement.md). Approving or paying it counts towards the engagement's spent figure; submitted and rejected invoices do not.

![An External Counsel Invoice in Desk](../images/external-counsel-invoice-01-form.png)

![The External Counsel Invoice list in Desk](../images/external-counsel-invoice-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Engagement | `engagement` | Link | Yes | The engagement being billed. Required. |
| Status | `status` | Select | Yes | Submitted, Approved, Rejected or Paid. Only Approved and Paid count towards **Spent To Date** on the engagement. Options: `Submitted`, `Approved`, `Rejected`, `Paid`. Default: `Submitted`. |
| Invoice Number | `invoice_number` | Data |  | The firm's own invoice reference. |
| Invoice Date | `invoice_date` | Date |  | Date on the firm's invoice. |
| Amount | `amount` | Currency | Yes | Invoice total. Required and must be greater than zero. |
| Notes | `notes` | Small Text |  | Notes on the invoice. |

## Naming and type

- DocType: `External Counsel Invoice` (module Client Portal).
- Naming: series `ECI-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Controller behaviour

- **On validate:** the engagement must exist (`External Counsel Engagement {0} does not exist`) and the amount must be positive (`Invoice amount must be greater than zero`).
- **On update and on delete:** the engagement's **Spent To Date** is recomputed.

**Whitelisted methods** (module `sheria.client_portal.external_counsel_api`)

| Method | What it does | Errors |
|---|---|---|
| `submit_external_counsel_invoice(engagement, invoice_number, amount, invoice_date, notes)` | Creates an invoice with status Submitted. Needs write permission on the engagement. | `Engagement is required`, `Invoice amount must be a number`, `Invoice amount must be greater than zero` |
| `approve_external_counsel_invoice(name)` | Sets the status to Approved. Allowed from Submitted or Rejected. Needs write permission on the engagement. | `Invoice {0} cannot be approved from status {1}` |

## Related pages

- [External Counsel Engagement](external-counsel-engagement.md)
- [External Counsel](external-counsel.md)
- [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md)
