---
title: Petty Cash Float
order: 10
---

A Petty Cash Float is one petty cash fund: a cost centre, its cash account, the imprest level and the templates for common expenses. Its balance is never stored. It is read from the general ledger.

![Float form](../images/set-up-a-float-01-settings.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Cost Center | `cost_center` | Link (Cost Center) | Yes | Each cost centre runs its own float; its expenses and replenishments post here. Must not be a group. |
| Company | `company` | Link (Company) | Yes | Read-only. |
| Imprest Amount | `imprest_amount` | Currency | No | Fixed amount to maintain in petty cash. Default 5000. |
| Replenishment Trigger | `replenishment_trigger` | Currency | No | Alert when balance falls below this. Default 1000. |
| Petty Cash Account | `petty_cash_account` | Link (Account) | Yes | Cash account whose GL balance is this float's balance. Unique. |
| Bank Account for Replenishment | `bank_account` | Link (Account) | No | Bank account to withdraw from. Must differ from the petty cash account. |
| Default Expense Account | `default_expense_account` | Link (Account) | No | Fallback when a template has no debit account. |
| Expense Templates | `expense_templates` | Table (Petty Cash Expense Template) | No | See [Petty Cash Expense Template](petty-cash-expense-template.md). |
| Require Receipt Reference | `require_receipt_reference` | Check | No | Default on. Expenses need a receipt reference. |
| Allow Cashiers to View Settings | `allow_cashier_settings_view` | Check | No | Default off. If off, only managers can open the Settings tab. |

## Naming and structure

Named by the `cost_center` field (`autoname: field:cost_center`). Not submittable. The template table is a child table. Linked DocTypes: Cost Center, Company, Account.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |
| Accounts Manager | Yes | Yes | Yes | No |
| Petty Cash Custodian | Yes | No | No | No |

## Controller behaviour

- `validate` rules and template seeding are described in [Set up a float](../getting-started/set-up-a-float.md).
- `get_current_balance()` is `get_balance_on` for the petty cash account and company.
- `get_replenishment_amount()` is imprest minus balance, never negative.
- `needs_replenishment()` is true when the balance is below the trigger.

## Related pages

[Roles and permissions](../getting-started/roles-and-permissions.md), [Replenish cash](../workflows/replenish-cash.md), [Upgrade and uninstall](../administration/upgrade-and-uninstall.md).
