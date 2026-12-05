---
title: Petty Cash Settings
order: 230
---

Petty Cash Settings is a single record that configures petty cash for a company: the company, the petty cash account, the fixed (imprest) amount to keep on hand, the balance at which a top-up is due, the bank account that funds top-ups, the default expense account and the list of expense templates cashiers pick from. The petty cash page of the web app at `/Hotel/petty-cash` reads it for the dashboard, the Record Expense dialog and the Replenish Cash dialog, and edits it from its **Settings** tab. See [Petty cash](../workflows/petty-cash.md).

![Petty Cash Settings form with company, imprest amount, replenishment trigger, accounts and expense templates](../images/petty-cash-settings-01-form.png)

The same settings in the web app:

![Settings tab of the petty cash page](../images/petty-cash-04-settings.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **General Settings** *(section break)* | | | | |
| Company | `company` | Link | Yes | Company that owns the petty cash. The accounts below must belong to it. Link to **Company**. |
| Imprest Amount | `imprest_amount` | Currency | No | The fixed amount to maintain in petty cash (KES). Default `5000`. A top-up brings the balance back to this amount. |
| Replenishment Trigger | `replenishment_trigger` | Currency | No | Alert when balance falls below this amount. Default `5000`. |
| Petty Cash Account | `petty_cash_account` | Link | Yes | The cash account for petty cash (for example Petty Cash - Company). Expenses are credited to it and top-ups are debited to it. Link to **Account**. |
| Bank Account for Replenishment | `bank_account` | Link | No | The bank account to withdraw from for replenishment. Link to **Account**. |
| Default Expense Account | `default_expense_account` | Link | No | Default expense account if the template does not specify one. Link to **Account**. |
| **Expense Templates** *(section break)* | | | | |
| Expense Templates | `expense_templates` | Table | No | Pre-configured expense types for cashiers to select. Child table **Petty Cash Expense Template** (below). |
| **POS Integration** *(section break)* | | | | |
| Link Transactions to POS Session | `link_to_pos_session` | Check | No | Link petty cash transactions to the active POS session for audit trail. Default `1`. |
| Require Receipt Reference | `require_receipt_reference` | Check | No | Require receipt number for all expenses. Default `1`. |
| **Permissions** *(section break)* | | | | |
| Allow Cashiers to View Settings | `allow_cashier_settings_view` | Check | No | If unchecked, only Accounts Manager can access Settings tab. Default `0`. |

### Petty Cash Expense Template (child table)

One row per expense type. Rows are stored in the parent record's `expense_templates` table (no naming of their own); the web **Settings** tab adds, edits and deletes them.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Template Name | `template_name` | Data | Yes | Name shown in the **Expense Type** list when recording an expense. |
| Journal Entry Template | `journal_entry_template` | Link | No | When set, the accounts of this **Journal Entry Template** are used for the expense. Link to **Journal Entry Template**. |
| Expense Category | `expense_category` | Select | No | Options: blank, `Transport`, `Office Supplies`, `Cleaning Supplies`, `Maintenance`, `Food & Beverage`, `Utilities`, `Miscellaneous`. |
| Description | `description` | Small Text | No | Free text. |
| **Default Accounts** *(section break)* | | | | |
| Debit Account (Expense) | `debit_account` | Link | No | The expense account to debit. Link to **Account**. |
| Credit Account (Petty Cash) | `credit_account` | Link | No | The petty cash account to credit (overrides settings default). Link to **Account**. |

## Naming, structure and links

Module `hoteli`. Single DocType (one record, no list). Track changes is on (version history). Links to: **Company**, **Account**, **Journal Entry Template**. The child table **Petty Cash Expense Template** is a table DocType with module `hoteli`, default sort `modified` DESC and no permissions of its own.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Accounts Manager | Yes | Yes | Yes |  | Yes | Yes | Yes |
| Accounts User | Yes |  |  |  |  |  |  |

In the web app, System Manager and Accounts Manager can save the settings. Restaurant Cashier and Accounts User can open the **Settings** tab only when **Allow Cashiers to View Settings** is ticked. Saving settings without a manager role returns `Not permitted to modify petty cash settings`.

## Controller behaviour

`petty_cash_settings.py` checks the accounts on save (`validate`). Each account must belong to the selected company:

- `Petty Cash Account must belong to {0}`
- `Bank Account must belong to {0}`
- `Default Expense Account must belong to {0}`

(`{0}` is the company name.) The class also provides three calculations used by the web app:

- **Current balance** is the sum of debits minus the sum of credits of the non-cancelled General Ledger entries on the petty cash account.
- **Needs replenishment** is true when the current balance is below **Replenishment Trigger**.
- **Replenishment amount** is **Imprest Amount** minus the current balance, never below 0.

Until the company and petty cash account are saved, the petty cash page shows `Petty Cash account not configured` and managers see a **Configure Settings** button that opens the **Settings** tab. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Petty cash](../workflows/petty-cash.md), [Petty Cash Replenishment Request](petty-cash-replenishment-request.md).
- [Supplier Statement Report](../reports/supplier-statement-report.md), [Hotel Settings](hotel-settings.md).
