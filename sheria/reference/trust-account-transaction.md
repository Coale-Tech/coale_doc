---
title: Trust Account Transaction
order: 150
---

A **Trust Account Transaction** is a submittable document that records money moving in or out of a client's trust balance. The workflow, rules and error messages are in [Trust accounting](../workflows/trust-accounting.md).

![Submitted Trust Account Transaction](../images/trust-accounting-02-deposit-submitted.png)

## Behaviour

| Event | What Sheria does |
|---|---|
| Validate | Amount must be greater than zero; the client must not be disabled; a Withdrawal or Payment cannot exceed the available balance. |
| Submit | Locks the Customer row, recomputes **Balance Before** and **Balance After**, stamps **Approved By** and **Approval Date**, updates the Customer's **Trust Balance** and writes a [Trust Account Ledger](trust-account-ledger.md) row. |
| Cancel | Reverses the balance and writes a `<Type> (Reversal)` ledger row. A cancellation that would leave a negative balance is refused. |

Types: Deposit, Withdrawal, Payment, Adjustment. Deposit and Adjustment add; Withdrawal and Payment subtract.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Client | `client` | Link | Yes | Links to `Customer`. |
| Transaction Date | `transaction_date` | Date |  | Default: `Today`. |
| Transaction Type | `transaction_type` | Select | Yes | Options: `Deposit`, `Withdrawal`, `Payment`, `Adjustment`. |
| Amount | `amount` | Currency | Yes |  |
| Description | `description` | Small Text |  |  |
| Reference No. | `reference` | Data |  |  |
| Balance Before | `balance_before` | Currency |  | Read-only. |
| Balance After | `balance_after` | Currency |  | Read-only. |
| Approved By | `approved_by` | Link |  | Links to `User`. Read-only. |
| Approval Date | `approval_date` | Datetime |  | Read-only. |
| Amended From | `amended_from` | Link |  | Links to `Trust Account Transaction`. Read-only. |

## Naming and type

- DocType: `Trust Account Transaction` (module Client Services), submittable.
- Naming: `TAT-.YYYY.-.######`, for example `TAT-2026-000003`.
- Linked DocTypes: `Customer`, `User`, `Trust Account Transaction`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes |
| Legal Admin | Yes | Yes | Yes | Yes | Yes |
| Lawyer | Yes |  |  |  |  |
