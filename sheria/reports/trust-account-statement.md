---
title: Trust Account Statement
order: 30
---

The **Trust Account Statement** lists every trust movement for one client with a running balance. It is the document to give a client or an auditor. It reads the [Trust Account Ledger](../reference/trust-account-ledger.md), so it includes reversals.

![Trust Account Statement for one client](../images/trust-account-statement-01-report.png)

## Filters

| Filter | Notes |
|---|---|
| Client | **Required.** A Customer. |
| From Date, To Date | Optional limits on the transaction date. |

## Columns

| Column | Meaning |
|---|---|
| Date | Transaction date. |
| Transaction | The [Trust Account Transaction](../reference/trust-account-transaction.md) ID. |
| Type | Deposit, Withdrawal, Payment, Adjustment, or the same with `(Reversal)`. |
| Description | The description entered on the transaction. |
| Amount | The transaction amount. |
| Change | The effect on the balance: positive for money in, negative for money out. |
| Balance | The balance after this row. |

Rows are in date order (then creation order) and the report returns up to 500 rows. Only System Manager and Legal Admin can read the ledger and therefore the statement. You can also get the same data from the API method `get_client_trust_statement(client, date_from, date_to)`; see the [API reference](../administration/api-reference.md#trust-accounting).

## Related pages

- [Trust accounting](../workflows/trust-accounting.md)
