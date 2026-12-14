---
title: Petty Cash Expense Template
order: 20
---

An expense template is a row in a float's table that says where an expense is posted. It is a child table with no form of its own and no permissions of its own.

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Template Name | `template_name` | Data | Yes | Shown in the Record Expense dialog. |
| Journal Entry Template | `journal_entry_template` | Link (Journal Entry Template) | No | Voucher type and naming series for the posted Journal Entry. |
| Expense Category | `expense_category` | Select | No | Transport, Office Supplies, Cleaning Supplies, Maintenance, Food & Beverage, Utilities or Miscellaneous. |
| Description | `description` | Small Text | No | Shown under the field in the dialog. |
| Debit Account (Expense) | `debit_account` | Link (Account) | No | The expense account to debit. |
| Credit Account (Petty Cash) | `credit_account` | Link (Account) | No | The petty cash account to credit (overrides settings default). |

## Behaviour

When you record an expense, the debit account is the template's, or the float's default expense account when the template has none. See [Record an expense](../workflows/record-an-expense.md).

> **Unverified:** `credit_account` is defined on the template, but this page does not claim it changes the credited account. The expense code read for this page credits the float's petty cash account.

## Related pages

[Petty Cash Float](petty-cash-float.md).
