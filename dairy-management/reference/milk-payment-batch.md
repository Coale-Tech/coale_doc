---
title: Milk Payment Batch
order: 130
---

A disbursement list built from a posted settlement: one line per supplier with the net amount, payment method and the mobile money number or bank account to pay.

**Module:** Settlements and Compliance. **Kind:** standard.

![Milk Payment Batch list](../images/milk-payment-batch-01-list.png)

![Milk Payment Batch with payment lines](../images/milk-payment-batch-02-form.png)

## Naming

Naming series (`naming_series` field, hidden), default ``.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | MPB-.YYYY.-.##### | Hidden. |
| **Settlement** | `settlement` | Link | v |  | -> Milk Settlement | List view. |
| **Company** | `company` | Link | v |  | -> Company | Read-only. Fetched from `settlement.company`. |
| **Payment Date** | `payment_date` | Date | v | Today |  | List view. |
| **Payment Method** | `payment_method` | Select |  |  | M-Pesa, Bank Transfer, Cheque, Mixed |  |
| **Status** | `status` | Select |  | Draft | Draft, Processing, Completed, Partially Failed, Cancelled | Read-only. List view. |

### Payment Lines

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Payment Lines** | `payment_lines` | Table |  |  | -> Milk Payment Line |  |

### Totals

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Suppliers** | `total_suppliers` | Int |  |  |  | Read-only. |
| **Total Amount** | `total_amount` | Currency |  |  |  | Read-only. |
| **Successful Payments** | `successful_payments` | Int |  |  |  | Read-only. |
| **Failed Payments** | `failed_payments` | Int |  |  |  | Read-only. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |

## Child table: Milk Payment Line

Rows of the `payment_lines` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile | List view. |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. List view. |
| **Amount** | `amount` | Currency | v |  |  | List view. |
| **Payment Method** | `payment_method` | Select |  |  | M-Pesa, Bank Transfer, Cheque | List view. |
| **Mobile Money No** | `mobile_money_no` | Data |  |  |  |  |
| **Bank Account** | `bank_account` | Link |  |  | -> Bank Account |  |
| **Transaction Reference** | `transaction_reference` | Data |  |  |  | Read-only. |
| **Status** | `status` | Select |  | Pending | Pending, Sent, Confirmed, Failed | Read-only. List view. |
| **Payment Entry** | `payment_entry` | Link |  |  | -> Payment Entry | Read-only. |
| **Failure Reason** | `failure_reason` | Data |  |  |  | Read-only. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Settlement Officer | v | v | v |  |  |  |  |  |  |  |
| Accounts Manager | v | v |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Milk Settlement](milk-settlement.md): via `settlement`
- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Milk Supplier Profile](milk-supplier-profile.md): via `supplier_profile`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`
- `Bank Account` (stock Frappe/ERPNext DocType): via `bank_account`
- `Payment Entry` (stock Frappe/ERPNext DocType): via `payment_entry`

## Behaviour

- The `Settlement` link only offers submitted settlements with status Posted.
- The **Populate from Settlement** button appears on a saved batch that has a settlement and no lines. It copies each settlement line's net amount into a payment line, sets the method to M-Pesa when the supplier profile has a Mobile Money No and Bank Transfer otherwise, and copies the number or bank account.
- `validate()` recalculates the totals: supplier count, total amount, `Successful Payments` (lines with status Confirmed) and `Failed Payments` (lines with status Failed).
- The batch is a payment schedule and export list. It does not call M-Pesa or a bank; you pay with your own channel or an ERPNext Payment Entry.

## Validation messages

| Message | When |
|---|---|
| Please select a Settlement first. | Populate pressed with no settlement |

## Related pages

- [Payment batches](../workflows/payment-batches.md)
