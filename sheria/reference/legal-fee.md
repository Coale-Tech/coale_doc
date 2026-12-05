---
title: Legal Fee
order: 30
---

A **Legal Fee** records one or more fee items charged on a case. Sheria turns unbilled fees into a Sales Invoice. See [Billing and invoicing](../workflows/billing-and-invoicing.md).

![Legal Fee form](../images/legal-fee-02-form.png)

## Behaviour

- On save each item's **Amount** is set to *Qty × Rate* and the fee's **Total Amount** is the sum of the items.
- **Create > Generate Invoice** on the case invoices every fee whose *Invoice Reference* is empty and writes the invoice number back.
- When that invoice is paid in full, **Paid** is ticked; cancelling the payment clears it.
- Fee types: Court Filing, Consultation, Representation, Document Preparation, Registration, Other.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Case | `case` | Link | Yes | Links to `Legal Case`. |
| Date | `date` | Date |  | Default: `Today`. |
| Invoice Reference | `invoice_reference` | Link |  | Links to `Sales Invoice`. Read-only. |
| Paid | `paid` | Check |  | Default: `0`. Read-only. |
| Items | `items` | Table | Yes | Links to `Legal Fee Item`. |
| Total Amount | `total_amount` | Currency |  | Read-only. |

## Naming and type

- DocType: `Legal Fee` (module Legal Practice), standard.
- Naming: `LF-.YYYY.-.#####`.
- Linked DocTypes: `Legal Case`, `Sales Invoice`, `Legal Fee Item`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Child table: Legal Fee Item

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fee Type | `fee_type` | Select | Yes | Options: `Court Filing`, `Consultation`, `Representation`, `Document Preparation`, `Registration`, `Other`. |
| Description | `description` | Small Text |  |  |
| Qty | `qty` | Float |  | Default: `1`. |
| Rate | `rate` | Currency | Yes |  |
| Amount | `amount` | Currency |  | Read-only. |

## See also

[Legal Case](legal-case.md), [Case Billing Summary](../reports/case-billing-summary.md)
