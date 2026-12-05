---
title: Trust accounting
order: 40
---

Client money held by the firm is tracked per client, outside the firm's own receivables. Each movement is a **Trust Account Transaction**. Submitting it updates the client's **Trust Balance** and writes a **Trust Account Ledger** row, which feeds the [Trust Account Statement](../reports/trust-account-statement.md). Field detail is in [Trust Account Transaction](../reference/trust-account-transaction.md) and [Trust Account Ledger](../reference/trust-account-ledger.md).

## How the pieces fit

| Piece | Role |
|---|---|
| Trust Account Transaction (`TAT-.YYYY.-.######`) | The submittable document that records one deposit, withdrawal, payment or adjustment. |
| Trust Account Ledger (`TAL-.YYYY.-.######`) | A read-only row written automatically for every submit and every cancel. |
| Customer **Trust Balance** | A read-only custom field on the Customer holding the current balance. |

Trust movements are separate from ERPNext accounting entries: submitting a transaction does not post a General Ledger entry or create a Payment Entry.

## Transaction types

| Type | Effect on the trust balance |
|---|---|
| Deposit | Adds the amount. |
| Withdrawal | Subtracts the amount. Cannot exceed the balance. |
| Payment | Subtracts the amount (money paid out of the trust account on the client's behalf). Cannot exceed the balance. |
| Adjustment | Adds the amount, like a deposit. Use it to correct an earlier entry. |

## 1. Record a deposit

Go to **Legal Practice > Trust Account Transaction > New**.

![Draft deposit](../images/trust-accounting-01-draft-deposit.png)

| Field | Notes |
|---|---|
| Client | Required. A Customer. A disabled customer is rejected: `Customer {client} is disabled`. |
| Transaction Date | Defaults to today. |
| Transaction Type | Required. |
| Amount | Required, greater than zero: `Amount must be greater than zero`. |
| Description, Reference No. | Free text, for example the bank slip number. |

On save Sheria works out the provisional balance. A Withdrawal or Payment larger than the balance stops with `Insufficient trust balance. Available: {x}, Requested: {y}`.

## 2. Submit

**Submit** is allowed for Legal Admin and System Manager. On submit Sheria locks the Customer row, re-reads the balance (so two people submitting at once cannot overdraw it), and then:

1. Fills **Balance Before** and **Balance After**.
2. Sets **Approved By** and **Approval Date**.
3. Updates the Customer's **Trust Balance**.
4. Writes a Trust Account Ledger row.

![Submitted deposit](../images/trust-accounting-02-deposit-submitted.png)

## 3. Cancel

Cancelling a submitted transaction reverses the balance and writes a ledger row with the type `<Type> (Reversal)`. Cancelling a deposit that would leave the balance negative stops with `Cancelling this deposit would leave a negative trust balance (available {0}, reversing {1}). Reverse the dependent withdrawals first.` Cancel the later withdrawals or payments first, then the deposit.

## 4. See the balance and history

On the **Customer** form a **Trust Balance** indicator is shown, and **View > Trust Transactions** opens that client's transaction list.

![Trust Account Transaction list](../images/trust-accounting-03-transaction-list.png)

The ledger is a running record, with one row per submit or cancel:

![Trust Account Ledger list](../images/trust-accounting-04-ledger-list.png)

For a statement to give the client, use the [Trust Account Statement](../reports/trust-account-statement.md) report.

## 5. Paying an invoice from trust

Use a **Payment** (or Withdrawal) transaction to record the money leaving the trust account, and record the receipt against the invoice in ERPNext as usual. Sheria's API refuses to do both in one call, to avoid counting the money twice: `Trust payments cannot be applied to a Sales Invoice reference. Record a Receive payment against the invoice, or a Trust withdrawal without a reference.` See [API reference](../administration/api-reference.md#trust-accounting).

## Rules in one list

- Amount greater than zero.
- Client not disabled.
- Withdrawals and payments never exceed the balance.
- The balance is recomputed under a database lock on submit.
- Reversals are shown as separate ledger rows; history is never edited.
- Trust Account Ledger rows are read-only; only System Manager and Legal Admin can read them.

## Related pages

- [Billing and invoicing](billing-and-invoicing.md)
- [Trust Account Statement](../reports/trust-account-statement.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
