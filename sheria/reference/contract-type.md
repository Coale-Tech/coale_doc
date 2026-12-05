---
title: Contract Type
order: 30
---

A Contract Type is a short label for a kind of agreement, such as Lease Agreement or Retainer Agreement. It is the classification a [Contract](contract.md) carries and helps staff filter the contract list.

![The Contract Type form](../images/contract-type-01-form.png)

![The Contract Type list in Desk](../images/contract-type-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contract Type Name | `contract_type_name` | Data | Yes | Unique name; it is also the record name. Required. Unique. |
| Description | `description` | Small Text |  | What the type covers. |

## Naming and type

- DocType: `Contract Type` (module Contracts).
- Naming: by field `contract_type_name`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Controller behaviour

The DocType has no controller logic and no custom script. Create types in Desk; the Sheria web app only offers them in the contract's **Contract Type** field.

The advisory AI review of a contract looks for a list of standard clauses on the contract type (`standard_clauses_table`). This DocType does not define that table, so the review reads an empty list and treats the standard-clause comparison as "None on record".

## Related pages

- [Contract](contract.md)
- [Contract Clause](contract-clause.md)
- [Contracts](../workflows/contracts.md)
