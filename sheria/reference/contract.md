---
title: Contract
order: 10
---

A Contract is a legal agreement the firm manages for a client: who the parties are, its value and dates, the clauses it contains, its milestones, who must approve it, and every saved version. Staff work on contracts in the Sheria web app; the Desk form is the full record. This page describes the record. For the end-to-end process read [Contracts](../workflows/contracts.md).

![The Contract form in Desk with its fields, milestones, clauses and approvers](../images/contract-01-form.png)

The Desk list view for Contract:

![The Contract list in Desk](../images/contract-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Short name shown in lists, the SPA and the signature request title. |
| Status | `status` | Select |  | Lifecycle state. `submit_for_approval` moves a Draft to Pending Approval; the approval decision moves it to Approved, or back to Under Review on a rejection. The other states are set by hand. Options: `Draft`, `Under Review`, `Pending Approval`, `Approved`, `Active`, `Renewed`, `Expired`, `Terminated`. Default: `Draft`. |
| Contract Type | `contract_type` | Link |  | Classification, from [Contract Type](contract-type.md). |
| Counterparty | `counterparty` | Link |  | The client or other party, a **Customer**. Client portal users see only contracts where this is their own Customer. |
| Owner Lawyer | `owner_lawyer` | Link |  | The responsible lawyer, a **User** (not an Employee). A Lawyer who is not an administrator sees only contracts where this field is their user. |
| Practice Area | `practice_area` | Link |  | Optional practice area, a **Practice Area** record. |
| Linked Case | `linked_case` | Link |  | Optional [Legal Case](legal-case.md) the contract relates to. |
| Template | `template` | Link |  | Optional **Legal Document Template** the contract was created from. `create_contract_from_template` fills it. |
| Contract Value | `contract_value` | Currency |  | Total value in the contract currency. |
| Currency | `currency` | Link |  | Defaults to `KES`. Default: `KES`. |
| Start Date | `start_date` | Date |  | Effective date. |
| End Date | `end_date` | Date |  | Expiry date. Saving fails if it is before the start date. |
| Auto Renew | `auto_renew` | Check |  | Records that the contract renews automatically. It is informational; no scheduled job reads it. Default: `0`. |
| Renewal Notice (days) | `renewal_notice_days` | Int |  | Notice period in days before the end date. Informational. |
| Description | `description` | Text Editor |  | Free-text summary. When a contract is created from a template this holds the template body. |
| Milestones | `milestones_table` | Table |  | Dated deliverables or payments; see Child table: Contract Milestone below. |
| Clauses | `clauses_table` | Table |  | Clauses drawn from the clause library; see Child table: Contract Clause Row below. |
| Parallel Approval (any approver may act) | `parallel_approval` | Check |  | Off (default): approvers act one at a time in `sequence` order. On: any approver whose row is Pending may act. Default: `0`. |
| Approvers | `approvers_table` | Table |  | People who must approve; see Child table: Contract Approver below. |
| Signature Request | `signature_request` | Data |  | Name of the [Document Signature Request](document-signature-request.md) created by `request_signatures`. Read-only; the Android app hides its **Send for signature** button once this is set. Read-only. |
| Naming Series | `naming_series` | Data |  | Format: CON-.YYYY.-.#####. Hidden. |
| AI Review Status | `ai_review_status` | Select |  | Progress of the advisory AI review. Read-only; set by the review job. Options: `Not Reviewed`, `Pending`, `Reviewing`, `Reviewed`, `Failed`. Default: `Not Reviewed`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Model label recorded by the review. Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | When the review finished. Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Plain-language summary produced by the review. Read-only. |
| AI Key Terms & Obligations | `ai_key_terms` | Text Editor |  | Key terms and obligations produced by the review. Read-only. |
| AI Risk Flags | `ai_risk_flags` | Small Text |  | Risks the review flagged. Read-only. |
| AI Missing / Non-standard Clauses | `ai_missing_clauses` | Small Text |  | Missing or non-standard clauses the review flagged. Read-only. |
| AI Redline Suggestions | `ai_redline_suggestions` | Text Editor |  | Suggested wording changes. Read-only. They are never applied automatically. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Raw model output kept for audit. Read-only. |

### Child table: Contract Approver

One row per person who must approve the contract.

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Approver | `approver` | Link | Yes | The **User** who must decide. Required. |
| Sequence | `sequence` | Int |  | Order of approval in sequential mode (lowest first). Ignored in parallel mode. Default: `1`. |
| Status | `status` | Select |  | Pending until the approver decides, then Approved or Rejected. Set by `record_approval_decision`. Options: `Pending`, `Approved`, `Rejected`. Default: `Pending`. |
| Comment | `comment` | Small Text |  | The approver's comment; written on a rejection and cleared when the contract is submitted for approval again. |
| Decided On | `decided_on` | Datetime |  | When the approver decided; cleared when the contract is submitted for approval again. |

### Child table: Contract Clause Row

One row per clause placed in the contract.

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Clause | `clause` | Link | Yes | The [Contract Clause](contract-clause.md) from the library. Required. |
| Custom Text (Override) | `custom_text` | Text Editor |  | Optional replacement wording for this contract only. When it is filled it replaces the standard text. |
| Order | `order` | Int |  | Position of the clause in the contract. Default: `0`. |

### Child table: Contract Milestone

One row per dated deliverable or payment.

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Milestone | `milestone_name` | Data | Yes | What is due. Required. |
| Due Date | `due_date` | Date |  | Date the milestone is due. |
| Status | `status` | Select |  | Pending, Completed or Overdue. Saving the contract sets a Pending milestone with a past due date to Overdue. Options: `Pending`, `Completed`, `Overdue`. Default: `Pending`. |
| Amount | `amount` | Currency |  | Amount tied to the milestone. |
| Reminder Sent | `reminder_sent` | Check |  | Flag for reminders. Default: `0`. |

## Naming and type

- DocType: `Contract` (module Contracts), a standard DocType.
- Naming: series `CON-.YYYY.-.#####`, for example `CON-2026-00001`.
- Track changes is on, so Desk also shows a change timeline on the form.
- Child tables: `Contract Approver`, `Contract Clause Row` and `Contract Milestone`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |
| Client | Yes |  |  |  |  |

The role table is only the first gate. Two hooks narrow it:

| Who | What they can see and do |
|---|---|
| System Manager, Legal Admin | Every contract. |
| Lawyer | Contracts where **Owner Lawyer** is their own user. A Lawyer cannot delete, cancel, amend or share a contract. |
| Named approver | May read and write the contract they are listed on. |
| Client (portal user) | Contracts where **Counterparty** is their own Customer, through a linked Contact. Read only. |
| Anyone else | No contracts. |

See [Roles and permissions](../getting-started/roles-and-permissions.md) for the role definitions.

## Controller behaviour

**On validate**

- If both dates are set and the end date is before the start date, saving stops with `End Date cannot be before Start Date`.
- Every milestone whose status is Pending and whose due date is in the past is changed to Overdue.

**On every save, including the first**

The controller adds a row to [Contract Version](contract-version.md): `version_number` is the highest existing number for the contract plus one, `snapshot_json` holds the full record, and `diff_summary` states what changed (`Initial version.` for the first, `field: old -> new` joined with `; `, `rows a -> b` when a child table changed length, or `No field-level changes detected.`).

**On insert**

The controller asks for an advisory AI review (`sheria.ai.contract_reviewer.enqueue_contract_review`). Nothing happens when **AI Review** is off in [Sheria Settings](sheria-settings.md). When it is on, a background job reads the contract and fills the `ai_*` fields; it never changes the contract's real fields.

**Whitelisted methods** (module `sheria.contracts.api`)

| Method | What it does | Errors |
|---|---|---|
| `submit_for_approval(contract)` | Needs write permission. Sets status Pending Approval and clears the comment and decision time on Pending approver rows. | `Cannot submit for approval: no approvers configured` |
| `record_approval_decision(contract, approve, comment)` | Records the caller's decision. A rejection sets the contract to Under Review and stores the comment. When every row is Approved the contract becomes Approved. | `Contract is not pending approval (current status: {0})`, `No approvers configured`, `You are not the next approver for this contract (mode: parallel\|sequential)` |
| `create_contract_from_template(template, counterparty, contract_type)` | Creates a Draft whose title is the template name and whose description is the template body. | `Not permitted to create contracts`, `Template not found: {0}` |
| `request_signatures(contract, signers)` | Creates a [Document Signature Request](document-signature-request.md) for the contract and stores its name in `signature_request`. `signers` is a JSON list. | `At least one signer is required` |
| `get_contract_versions(contract, limit=50)` | Version history, newest first. | |
| `get_contract_clauses(contract)` | Clause rows with `final_text` (custom text, else standard text) and `is_override`. | |

## Related pages

- [Contracts](../workflows/contracts.md) for approval, signature and review steps
- [Contract Type](contract-type.md), [Contract Clause](contract-clause.md), [Contract Version](contract-version.md)
- [Document Signature Request](document-signature-request.md) and [E-signature](../workflows/e-signature.md)
- [External Counsel Engagement](external-counsel-engagement.md), which can link to a contract
- [Legal Opinion](legal-opinion.md), which can cross-reference a contract
