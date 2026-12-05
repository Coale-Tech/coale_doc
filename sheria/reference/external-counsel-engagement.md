---
title: External Counsel Engagement
order: 20
---

An External Counsel Engagement records one instruction of an outside firm: the matter it covers, its scope, its budget, how much has been approved so far and its dates. Invoices from the firm are attached to the engagement and drive the spent figure.

![An External Counsel Engagement in Desk](../images/external-counsel-engagement-01-form.png)

![The External Counsel Engagement list in Desk](../images/external-counsel-engagement-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| External Counsel | `external_counsel` | Link | Yes | The firm, an [External Counsel](external-counsel.md). Required. |
| Status | `status` | Select | Yes | Draft, Active, Completed or Terminated. Set by hand. Options: `Draft`, `Active`, `Completed`, `Terminated`. Default: `Draft`. |
| Legal Case | `legal_case` | Link |  | The [Legal Case](legal-case.md) the firm works on. Either this or **Contract** is required. |
| Contract | `contract` | Link |  | The [Contract](contract.md) the firm works on. Either this or **Legal Case** is required. |
| Scope of Work | `scope` | Text Editor |  | Description of the work instructed. |
| Budget | `budget` | Currency |  | Agreed budget. |
| Spent To Date | `spent_to_date` | Currency |  | Total of the firm's invoices whose status is Approved or Paid. Calculated; Read-only. |
| Start Date | `start_date` | Date |  | Start of the engagement. |
| End Date | `end_date` | Date |  | Planned end of the engagement. |

## Naming and type

- DocType: `External Counsel Engagement` (module Client Portal).
- Naming: series `ECE-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Controller behaviour

- **On validate:** the engagement must be linked to a case or a contract, otherwise: `External Counsel Engagement must be linked to either a Legal Case or a Contract — at least one is required`.
- **On validate:** **Spent To Date** is recomputed as the sum of the engagement's invoices with status Approved or Paid.
- `get_engagement_spend_summary(engagement)` (module `sheria.client_portal.external_counsel_api`) returns the budget, spent amount, remaining amount and the invoices.
- A portal user who represents the firm sees the engagement only when a live [External Counsel Portal Grant](external-counsel-portal-grant.md) covers it.

## Related pages

- [External Counsel Invoice](external-counsel-invoice.md)
- [External Counsel Portal Grant](external-counsel-portal-grant.md)
- [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md)
