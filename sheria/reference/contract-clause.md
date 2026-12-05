---
title: Contract Clause
order: 20
---

A Contract Clause is a reusable piece of standard wording kept in the clause library, with a category and a risk level. Contracts pick clauses from the library through their clauses table, and may override the wording for one contract.

![The Contract Clause form](../images/contract-clause-01-form.png)

![The Contract Clause list in Desk](../images/contract-clause-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Unique name of the clause; it is also the record name. Required. Unique. |
| Category | `category` | Select |  | Groups the clause: Indemnity, Liability, Confidentiality, Termination, Payment, Governing Law or Other. Options: `Indemnity`, `Liability`, `Confidentiality`, `Termination`, `Payment`, `Governing Law`, `Other`. |
| Risk Level | `risk_level` | Select |  | How risky the standard wording is for the firm's client: Low (default), Medium or High. It is for reference; nothing is blocked by it. Options: `Low`, `Medium`, `High`. Default: `Low`. |
| Is Active | `is_active` | Check |  | Marks the clause as available. Defaults to off, so tick it when the wording is approved. The link field on a contract does not filter on it. Default: `0`. |
| Standard Text | `standard_text` | Text Editor |  | The standard wording. A contract shows this text unless its clause row has custom text. |

## Naming and type

- DocType: `Contract Clause` (module Contracts).
- Naming: by field `title`, so the clause name is its title and titles cannot repeat.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Controller behaviour

The DocType has no controller logic. Desk has no custom script for it, and the Sheria web app has no page for it; clauses are created in Desk and picked in the contract's **Clauses** table.

## Related pages

- [Contract](contract.md), whose **Clauses** table links here
- [Contract Type](contract-type.md)
- [Contracts](../workflows/contracts.md)
