---
title: Troubleshooting
order: 20
---

| Symptom | Cause and fix |
|---|---|
| Install fails with a duplicate DocType, page or report | The site already defines `Petty Cash Float`, `Petty Cash Expense Template`, the `petty-cash` page, or a `Customer Statement` report or print format. Remove or rename the existing one first. |
| No Petty Cash tile | The user has none of System Manager, Accounts Manager, Petty Cash Custodian. |
| Page says access denied on Settings | The user is a custodian and **Allow Cashiers to View Settings** is off. |
| "Insufficient petty cash balance. Current balance: N" | The GL balance is below the amount. Replenish, or check for vouchers posted to the account outside the app. |
| "Petty Cash Account and Replenishment Bank Account must be different accounts." | Use a cash account and a bank account. |
| "Cost Center X is a group; pick a non-group cost centre." | Choose a leaf cost centre. |
| "<field> <account> does not belong to company ..." | An account on the float is from another company. |
| "A petty cash entry must include account X" | A custom Journal Entry omitted the float's petty cash account. |
| "Bank account not configured for this petty cash float" | Set **Bank Account for Replenishment** before requesting. |
| "No replenishment needed. Petty cash is at or above imprest level." | The balance already meets the imprest amount. |
| "Select a petty cash float" | No float was chosen or passed. |
| Balance differs from expectation | The balance is the live GL balance of the account, so it includes any posting made to that account from elsewhere. |
| Customer Statement buckets look short | Ageing buckets are overdue amounts by due date; amounts not yet due appear under **Not due**. |
| Add Multiple does nothing | Run `bench build --app petty_cash` and clear the browser cache. |
