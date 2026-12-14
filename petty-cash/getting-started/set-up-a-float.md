---
title: Set up a float
order: 20
---

A float is the fund a custodian spends from. Create one per cost centre before anyone can record a transaction.

![Float settings](../images/set-up-a-float-01-settings.png)

## Prerequisites

- A non-group **Cash** account for the float, for example `Petty Cash - Main - ABBR` under `Cash In Hand`. One account per float.
- A non-group cost centre for the float.
- Optional: a bank account in the same company, for replenishment.
- Role System Manager or Accounts Manager (the roles that can create a [Petty Cash Float](../reference/petty-cash-float.md)).

## Steps

1. Open **Petty Cash** and go to the **Settings** tab, or open `/desk/petty-cash-float/new`.
2. Choose the **Cost Center**. The company is filled from it and is read-only.
3. Set **Imprest Amount** (default 5000) and **Replenishment Trigger** (default 1000).
4. Choose **Petty Cash Account**, **Bank Account for Replenishment** and **Default Expense Account**.
5. Review the **Expense Templates** table. Leave it empty to have six defaults added on save.
6. Tick **Require Receipt Reference** (on by default) if every expense must carry a receipt number.
7. Tick **Allow Cashiers to View Settings** only if custodians should see the Settings tab.
8. Save. The float is named after its cost centre.
9. For another cost centre, use **New Float** on the Settings tab. See [Run several floats](../workflows/multiple-floats.md).

## What the system does

On save, `validate` checks that:

- the petty cash account and the bank account are different;
- the cost centre is not a group;
- the petty cash, bank and default expense accounts belong to the float's company.

If the company is set and the template table is empty, it adds six templates: Fuel & Transport, Airtime & Data, Office Supplies, Cleaning & Consumables, Repairs & Maintenance and Miscellaneous. Each takes a standard-chart expense account with your company abbreviation appended. If that account does not exist in your chart, the template's debit account is left blank and the float's default expense account is used. If no default expense account is set and `Miscellaneous Expenses - <abbr>` exists, it becomes the default.

## Verify

Open the Petty Cash page, pick the float in the header, and check the dashboard shows the balance of the petty cash account and the imprest amount. A new account has a balance of zero, so use [Replenish cash](../workflows/replenish-cash.md) to fund it.
