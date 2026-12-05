---
title: Bursary Award
order: 210
---

A **Bursary Award** records that a [Bursary Sponsor](bursary-sponsor.md) has agreed to pay up to a stated amount towards one student's fees within a validity window. It moves through a native Frappe Workflow (Bursar prepares, Head Teacher approves) and is then applied against fee invoices in steps called allocations. Each allocation creates a draft ERPNext **Payment Entry**; the Bursar submits it. The award never posts to the ledger itself. The process is described in [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md) and tracked with the [Bursary Allocation](../reports/bursary-allocation.md) report.

![Bursary Award form in state Allocated with one allocation row](../images/bursary-award-01-form.png)

![Bursary Award list with workflow state indicators](../images/bursary-award-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sponsor | `sponsor` | Link → Bursary Sponsor | Yes | Who funds the award. Locked once the award leaves Draft. |
| Student | `student` | Link → Student | Yes | The beneficiary. Locked once the award leaves Draft. |
| Amount | `amount` | Currency | Yes | The ceiling the sponsor will pay. Positive, at most two decimal places. Locked once the award leaves Draft. |
| Basis | `basis` | Small Text | Yes | Why the award was made (for example the committee's reason). Locked once the award leaves Draft. |
| Valid From | `valid_from` | Date | Yes | Default: today. First day on which the award can be allocated. Locked once the award leaves Draft. |
| Valid To | `valid_to` | Date | Yes | Last day on which the award can be allocated. Must not be earlier than **Valid From**. Locked once the award leaves Draft. |
| Pledge | `pledge` | Link → Fee Pledge |  | Optional [Fee Pledge](fee-pledge.md) this award counts towards. Must belong to the same student. Allocations then carry the pledge and raise its Met Amount. Locked once the award leaves Draft. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Read-only. Default `Draft`. Moved only by the workflow actions and by **Allocate Bursary**. Shown in the list. |
| Allocated Amount | `allocated_amount` | Currency |  | Read-only. Total of the allocation rows whose Payment Entry is not cancelled (draft and submitted both count). |
| Allocations | `allocations` | Table → Bursary Allocation |  | Read-only. One row per allocation, written only by **Allocate Bursary**. |

### Bursary Allocation (child table)

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Target Type | `reference_doctype` | Select | `Sales Invoice` or `Fees`. Read-only. |
| Target | `reference_name` | Dynamic Link | The invoice or Fees document the allocation pays. Read-only. |
| Amount | `amount` | Currency | The amount reserved. Read-only. |
| Payment Entry | `payment_entry` | Link → Payment Entry | The draft (later submitted) Payment Entry created for this allocation. Read-only. |
| Allocated On | `allocated_on` | Datetime | When **Allocate Bursary** was run. Read-only. |

## Workflow

The fixture `finance_workflows/bursary_award.json` installs the active workflow **Kenya Bursary Award** (state field `workflow_state`, no email alerts, self-approval allowed on every transition). The states are not submittable document states: all five have document status 0.

| State | Who can edit the document |
|---|---|
| Draft | Bursar |
| Pending Approval | Head Teacher |
| Approved | Bursar |
| Rejected | Head Teacher |
| Allocated | Bursar |

| From | Action | To | Role |
|---|---|---|---|
| Draft | Submit for Approval | Pending Approval | Bursar |
| Pending Approval | Approve Award | Approved | Head Teacher |
| Pending Approval | Reject Award | Rejected | Head Teacher |
| Approved | Allocate | Allocated | Bursar |

`Rejected` is final: there is no transition out of it. The workflow's **Allocate** action is not the way to allocate: moving to `Allocated` by the menu is refused (see below). Use the **Allocate Bursary** button, which moves the award to `Allocated` itself on its first allocation. Further allocations can be made while the award is `Allocated`.

## Naming and linked DocTypes

- Name: `EDK-BA-#####`. Not submittable; track changes is on. Bursary Allocation is a child table.
- Links to: Bursary Sponsor, Student, Fee Pledge. Referenced from Payment Entry through the read-only **Bursary Award** custom field (see [Custom fields](custom-fields.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Bursar | Yes | Yes | Yes |  | report, export, print |
| Head Teacher | Yes | Yes |  |  | report, export, print |
| Guardian | Yes |  |  |  | report, export, print |

As for [Fee Pledge](fee-pledge.md), the same permission hooks apply: System Manager, Bursar, Head Teacher, Accounts Manager and Accounts User see every award, other users (including a Guardian) see only awards of their own linked students and may not change them. Approve and reject need the Head Teacher role in addition to the workflow's role check: `frappe.only_for(["Head Teacher"])` runs when the state changes to `Approved` or `Rejected`. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**On save** (`BursaryAward.validate`):

1. `Enter a valid amount` or `Amount must be positive with at most two decimal places` for a bad **Amount**.
2. `Validity end cannot precede start`.
3. `Pledge belongs to another student` when the pledge's student differs.
4. A new award must start in Draft with no allocations: `Awards must start in Draft without allocations`.
5. Once the award is out of Draft, changing sponsor, student, amount, basis, validity dates or pledge gives `Submitted award details are protected`.
6. Editing the allocation rows by hand gives `Use Allocate to change award allocations`.
7. Setting the state to `Allocated` through the workflow menu gives `Use the Allocate Bursary button to choose a target and create a draft Payment Entry`.
8. **Allocated Amount** is recomputed from the rows; if it exceeds **Amount**: `Allocation exceeds the award amount`.

**Deleting.** Only an unallocated Draft award can be deleted: `Only unallocated Draft awards can be deleted`.

**Allocate Bursary** (button on awards in state `Approved` or `Allocated`, Bursar only; server method `frappe_education_kenya.bursary.allocate`). The dialog asks for:

| Dialog field | Meaning |
|---|---|
| Target Type | `Sales Invoice` (default) or `Fees`. |
| Fees or Sales Invoice | A submitted document with an outstanding balance. |
| Amount | The part of the award to apply. |

Checks, in order: the user is a Bursar with write access; the award is `Approved` or `Allocated` (`Only approved awards can be allocated`); today is within the validity dates (`Award is outside its validity dates`); the amount is valid; if an uncancelled allocation for the same target exists with the same amount the call returns it (`Existing draft allocation`), with a different amount it is rejected (`A different allocation already exists for this invoice`); the new total must not exceed the award (`Allocation exceeds the award amount`). Then the target is checked: a Sales Invoice must belong to the student's linked Customer (`Invoice does not belong to this student's Customer`), Fees to the student (`Fees belongs to another student`); company and currency must match Education Settings (`Target company or currency differs from school settings`); it must be submitted, not a return, with outstanding balance (`Select a submitted target with an outstanding balance`); the amount may not exceed the outstanding (`Amount exceeds the outstanding balance`). The Payment Entry uses **Default Payment Account** and **Default Mode of Payment** from the Finance tab of [Education Settings](../getting-started/education-settings.md), which must all be configured (`Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab)`). A Sales Invoice with discounts or payment-term splits is refused (`Use the standard Payment Entry form for invoices with discounts or payment-term allocations`).

On success the system inserts a **draft** Payment Entry (Receive, party = the student's Customer for a Sales Invoice or the Student for Fees, **Bursary Award** and **Fee Pledge** filled in), appends the allocation row, sets the state to `Allocated`, refreshes the pledge, and returns `Draft Payment Entry created; Bursar submission is required`. The browser then opens the Payment Entry. The party is the student's Customer, not the sponsor's Customer: the sponsor's money is applied to the student's invoice.

**Submitting the Payment Entry.** Only a Bursar can submit it. Before submit the hooks check that the entry still matches its reservation (`Payment amount differs from the award reservation`, `Payment references differ from the award reservation`, `Payment pledge differs from its award`, `Payment party differs from its award student`). On submit the award's **Allocated Amount** and the pledge's **Met Amount** are refreshed. Cancelling the Payment Entry frees that part of the award for a new allocation.

## Related pages

- [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md)
- [Bursary Sponsor](bursary-sponsor.md), [Fee Pledge](fee-pledge.md)
- [Bursary Allocation report](../reports/bursary-allocation.md)
- [Fees and billing](../workflows/fees-and-billing.md) for the invoices an award is applied to
