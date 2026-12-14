---
title: Roles and permissions
order: 30
---

Access is governed by three roles and by ordinary ERPNext permissions on the vouchers the app creates.

## Roles

| Role | Petty Cash page | Petty Cash Float | Notes |
|---|---|---|---|
| System Manager | Yes | Read, write, create, delete | Everything |
| Accounts Manager | Yes | Read, write, create | Can replenish, change settings and create floats |
| Petty Cash Custodian | Yes | Read | Sees the Settings tab only when **Allow Cashiers to View Settings** is on for the float |

`Petty Cash Custodian` is created on install (desk access on, not a custom role).

## What a custodian also needs

Vouchers are posted with the user's own permissions, not elevated ones. A custodian therefore needs ERPNext access to create and submit the vouchers they use. The repository guide gives **Accounts User** as the companion role. The code checks:

| Action | Permission checked |
|---|---|
| Record Expense | submit on Journal Entry (the document is inserted and submitted as the user) |
| Pay Supplier | submit on Payment Entry; read on Supplier |
| Journal Entry tab | submit on Journal Entry |
| New replenishment request | create on Journal Entry |
| Replenish Cash | write on the Petty Cash Float (checked on the document, so Cost Center user permissions apply), and submit on Journal Entry |
| Transactions, Journal Entries, Payments lists | read on GL Entry, Journal Entry, Payment Entry respectively |


## Limit a custodian to one float

Add a **User Permission** for the user on **Cost Center** with the float's cost centre. The float picker then lists only floats the user may read.

## Verify

Log in as the custodian. You should see the Petty Cash tile and the float in the header, and no Settings tab unless you enabled it.
