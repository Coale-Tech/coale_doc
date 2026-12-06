---
title: Trip Expense Type
order: 30
---

A Trip Expense Type is a category of trip cost, such as Tolls or Driver Allowance, that carries the ledger account the cost is posted to when a trip is completed.

![Trip Expense Type form](../images/trip-expense-type-01-form.png)

- DocType: `Trip Expense Type` (module Route Management), standard.
- Naming: `field:expense_type_name`.
- Track changes: yes.
- Linked DocTypes: Account, Cost Center.

![Trip Expense Type list](../images/trip-expense-type-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Expense Type | `expense_type_name` | Data | Yes | Unique. |
| Expense Account | `expense_account` | Link |  | Required for posting. The Journal Entry debits this account when a trip using the type is completed. Links to Account. |
| Default Cost Center | `default_cost_center` | Link |  | Stored for reference only. The Journal Entry uses the cost center of the expense row or the trip. Links to Cost Center. |
| Active | `is_active` | Check |  | Clear to retire a type. Default `1`. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## How the types are used

- You choose a type on each expense row of a [Trip](trip.md) and of a [Route](route.md). The row copies the type's **Expense Account**.
- When the trip is completed, the Journal Entry debits that account. If neither the row nor the type has an account, completion stops with `Row {0}: No expense account found for expense type '{1}'. Please set an expense account on the Trip Expense Type.`
- The type named `Fuel` is also used for fuel bought at external stations: its expense account takes that debit. If the type does not exist, completion stops with `Trip Expense Type 'Fuel' is required for external station fuel accounting. Please create a Trip Expense Type named 'Fuel' with an expense account.`
- A trip that has linked Fuel Entries does not accept an expense row of type `Fuel`; fuel is already counted from the entries.
- The type has no validation of its own. Set the expense account on every type before you use it.

## See also

- [Trip](trip.md), [Route](route.md)
- [Trip lifecycle](../workflows/trip-lifecycle.md)
- [Trip to accounting](../developer/trip-to-accounting.md)
