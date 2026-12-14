---
title: Extending the app
order: 20
---

## Add an expense type

Add a row to a float's template table, with a debit account. To control the voucher type and naming series, link a Journal Entry Template. No code is needed.

## Call it from another app

Use the [API reference](../administration/api-reference.md). Use POST for the methods that post vouchers and send the float's name as `petty_cash_float`.

## Reuse the statement

```jinja
{% set st = frappe.call("petty_cash.petty_cash.report.customer_statement.customer_statement.get_statement", customer="CUST-0001", company="Acme") %}
```

The Jinja method `get_statement` is registered in `hooks.py`, so print formats can use it directly.

## Constraints

Do not install the app next to your own `Petty Cash Float` DocType. Pick another DocType name or remove the old one, or the install stops.

> **Unverified:** the Jinja call form above follows the `hooks.py` registration, and was not rendered on a site for this page.
