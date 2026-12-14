---
title: Run several floats
order: 60
---

Run a separate fund per branch, department or project by creating one float for each cost centre.

## Rules

- One float per cost centre. The float is named after it.
- Each float has its own cash account, enforced as unique on the field.
- Every account on a float must belong to its company. Every voucher is posted in that company.
- Expenses can be charged to a different non-group cost centre of the same company, while the cash still leaves the chosen float.

## Steps

1. Create a cash account for the new float.
2. On the Settings tab choose **New Float**, or open `/desk/petty-cash-float/new`.
3. Complete the fields as in [Set up a float](../getting-started/set-up-a-float.md).
4. Give each custodian a User Permission on their Cost Center (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

## Verify

Switch floats with the picker in the page header. Balance, templates and transactions change with it.
