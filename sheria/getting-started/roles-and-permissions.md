---
title: Roles and permissions
order: 40
---

Sheria creates four roles on install: **Legal Admin**, **Lawyer**, **Legal Assistant** and **Client**. DocTypes also grant access to the Frappe **System Manager** role. On top of the role matrix, Sheria narrows what each person sees with row-level rules that follow the Legal Case.

## The roles

| Role | Intended user | Summary |
|---|---|---|
| System Manager | Site administrator | Full access to every Sheria DocType, including delete. Sees every case. |
| Legal Admin | Managing partner, practice manager | Full access to matters, hearings, fees, trust accounting and settings. Sees every case. Approves attendance fee notes. |
| Lawyer | Advocate | Works matters assigned to them: edit cases, create hearings, fees, investigations and consultations. Read-only on master data. Cannot delete cases. |
| Legal Assistant | Clerk, paralegal | Works IP registrations and has every other module hidden except Legal Practice (see Invitations below). |
| Client | A person at a client organisation | Read-only access to their own Customer's matters. Can create feedback. |

## DocType permission matrix

R = read, W = write, C = create, S = submit, D = delete. An empty cell means the role has no DocPerm row on that DocType. Child tables inherit from their parent and are not listed.

| DocType | System Manager | Legal Admin | Lawyer | Legal Assistant | Client | Other roles |
|---|---|---|---|---|---|---|
| Attendance Fee Note | RWCD | RWCD | RWC |  |  |  |
| Attendance Fee Rate | RWCD | RWCD | R |  |  |  |
| Case Hearing | RWCD | RWCD | RWC |  |  |  |
| Case Type | RWCD | RWCD | R |  |  |  |
| Client Feedback | RWCD | RWCD |  |  | RC |  |
| Consultation | RWCD | RWCD | RWC |  |  |  |
| Court | RWCD | RWCD | R |  |  |  |
| Court Type | RWCD | RWCD | R |  |  |  |
| IP Registration | RWCD | RWCD | RWC | RWC |  |  |
| Investigation | RWCD | RWCD | RWC |  |  |  |
| Judge | RWCD | RWCD | R |  |  |  |
| Legal Case | RWCD | RWCD | RW |  | R |  |
| Legal Document Template | RWCD | RWCD |  |  |  |  |
| Legal Fee | RWCD | RWCD | RWC |  |  |  |
| Legal Resource | RWCD | RWCD | R |  | R |  |
| Legal Service | RWCD | RWCD | R |  |  |  |
| Ollama Model | RWCD | RWCD |  |  |  |  |
| Practice Area | RWCD | RWCD | R |  |  |  |
| Service Category | RWCD | RWCD | R |  |  |  |
| Service Request | RWCD | RWCD | RW |  | R |  |
| Sheria Dashboard | RWCD | RWCD | R |  |  |  |
| Sheria Fields Layout | RWCD | RWCD | R |  |  |  |
| Sheria Invitation | RWCD | RWCD | R | R |  |  |
| Sheria Note | RWCD | RWCD | RWCD |  |  |  |
| Sheria Settings | RWCD | RW |  |  |  |  |
| Sheria Task | RWCD | RWCD | RWCD |  |  |  |
| Sheria View Settings | RWCD | RWCD |  |  |  |  |
| Specialization | RWCD | RWCD | R |  |  |  |
| Trust Account Ledger | R | R |  |  |  |  |
| Trust Account Transaction | RWCSD | RWCSD | R |  |  |  |

Sheria also ships Custom DocPerm records so that Legal Admin and Lawyer can open a few ERPNext DocTypes they need. They are listed in [Custom fields](../reference/custom-fields.md).

## Row-level rules on Legal Case

The Legal Case DocType registers a permission query condition and a `has_permission` hook. They apply to the list view, reports, links and the API.

| Who | What they see |
|---|---|
| System Manager, Legal Admin | Every case. |
| Lawyer | Only cases whose **Assigned Lawyer** is the Employee linked to their user (`Employee.user_id`). A Lawyer cannot delete, cancel, amend or share a case. |
| Client | Only cases whose **Client** is their own Customer, read-only. The link is resolved from the user through Contact and its Dynamic Link to a Customer. |

## Records that follow the case

| DocType | Rule |
|---|---|
| Case Hearing, Legal Fee, Investigation | Visible if the linked Legal Case is visible. |
| IP Registration | Follows the linked case when there is one. A registration without a case is visible to everyone who has the DocPerm. |
| Service Request, Consultation, Client Feedback | A Client sees only the records of their own Customer. Staff roles follow the DocType matrix. |
| Attendance Fee Note | A Legal Admin sees every note; a Lawyer sees only notes for their own Employee. |
| Trust Account Transaction and Trust Account Ledger | Role permissions only (no row filter). Legal Admin and System Manager work with them; a Lawyer can read transactions; a Client has no permission on either DocType. |

Reports use the same hooks, so a Lawyer running the [Case Status Report](../reports/case-status-report.md) sees only their cases.

## Invitations and the Legal Assistant role

A Legal Admin can invite new staff with a [Sheria Invitation](../reference/sheria-invitation.md). The invitation names one of four roles: System Manager, Legal Admin, Lawyer or Legal Assistant. The roles inherit downward, so inviting a Legal Admin also gives the Lawyer and Legal Assistant roles. A Legal Assistant has every Desk module blocked except **Legal Practice**.

## Granting access to a lawyer

1. Create or open the **Employee**, tick **Is Lawyer**, and set **User ID** to the lawyer's user.
2. On the **User** form add the **Lawyer** role.
3. Assign cases to that Employee in the **Assigned Lawyer** field of the Legal Case. The lawyer sees them immediately.

## Related pages

- [Sheria Invitation](../reference/sheria-invitation.md)
- [Legal Case](../reference/legal-case.md)
- [Troubleshooting](../administration/troubleshooting.md)
