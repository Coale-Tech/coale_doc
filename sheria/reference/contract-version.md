---
title: Contract Version
order: 40
---

A Contract Version is an automatic snapshot of a [Contract](contract.md), taken every time the contract is saved. It lets you see what changed and when, and it carries a machine-readable copy of the whole contract.

![A Contract Version in Desk](../images/contract-version-01-form.png)

The list filtered to one contract:

![Contract Versions for one contract](../images/contract-version-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contract | `contract` | Link | Yes | The contract this snapshot belongs to. Required. |
| Version Number | `version_number` | Int | Yes | Running number within the contract, starting at 1. Required. |
| Created By | `created_by` | Link |  | The user who saved the contract. |
| Snapshot JSON | `snapshot_json` | Code |  | JSON copy of the contract fields and child rows at save time. |
| Diff Summary | `diff_summary` | Small Text |  | Text summary of what changed from the previous version. |
| Naming Series | `naming_series` | Data |  | Hidden. `CV-.YYYY.-.#####`. |

## Naming and type

- DocType: `Contract Version` (module Contracts).
- Naming: series `CV-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

The Sheria web app shows versions on the contract's **Versions** tab (and Android shows them on its **Versions** tab). The DocType itself is Desk only.

## Controller behaviour

- Rows are created by the Contract controller on each save, using internal permissions, so users do not create them by hand.
- Adding a version asks for the advisory AI review of the contract again (`enqueue_contract_review`). That does nothing when **AI Review** is off in [Sheria Settings](sheria-settings.md).
- The summary text takes one of these forms: `Initial version.`, `No field-level changes detected.`, or `field: old -> new` entries separated by `; `, with `rows a -> b` when a table gained or lost rows.

## Related pages

- [Contract](contract.md)
- [Contracts](../workflows/contracts.md)
