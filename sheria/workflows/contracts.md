---
title: Contracts
order: 110
---

This page walks a contract through its life in Sheria: setting up the library of contract types and clauses, drafting the contract, getting it approved, keeping its version history, running the optional AI review, and sending it for signature. The record itself is described in [Contract](../reference/contract.md).

## Goal

Create a contract for a client, have the named approvers approve it in the right order, and end with a signed document and a full history of what changed.

## Prerequisites

- You hold the [Lawyer](../getting-started/roles-and-permissions.md), Legal Admin or System Manager role. A Lawyer works on contracts where **Owner Lawyer** is their own user.
- The client exists as a **Customer**.
- Each approver is a **User** with access to Sheria.
- For the AI review: **AI Review** is on in [Sheria Settings](../reference/sheria-settings.md) and an AI provider is configured (see [AI providers and models](../administration/ai-providers-and-models.md)).
- For signatures: see [E-signature](e-signature.md).

## Steps

### 1. Set up contract types and clauses (once)

1. Open Desk and type `Contract Type` in the search bar, or go to `/desk/contract-type`. Click **Add Contract Type**, enter a **Contract Type Name** such as `Lease Agreement`, and save.

   ![The Contract Type list with the types used in this guide](../images/contract-type-02-list.png)

2. Open `/desk/contract-clause` the same way. Enter a **Title**, a **Category**, a **Risk Level**, tick **Is Active** and write the **Standard Text**. Save.

   ![The Contract Clause list](../images/contract-clause-02-list.png)

Types and clauses are only created in Desk. See [Contract Type](../reference/contract-type.md) and [Contract Clause](../reference/contract-clause.md).

### 2. Create the contract

1. In the Sheria web app at `https://yoursite.example.com/sheria`, choose **Contracts** in the sidebar, then **New**. Fill in **Title**, **Contract Type**, **Counterparty**, **Owner Lawyer**, the value and the dates. Save.

   ![The Contracts list in the Sheria web app](../images/contracts-01-spa-list.png)

2. The web app's contract form has no tables. To add milestones, clauses and approvers, open the same contract in Desk at `/desk/contract/<name>` and fill the three tables, then save.

   ![The Contract form in Desk with milestones, clauses and approvers](../images/contract-01-form.png)

   - **Milestones**: name, due date, amount.
   - **Clauses**: pick a clause from the library. Fill **Custom Text (Override)** only if this contract needs different wording.
   - **Approvers**: pick each approver and give a **Sequence** (1, 2, 3...). Tick **Parallel Approval** on the contract if any approver may act at any time.

3. Open the contract in the web app. The **Overview** tab shows the contract; the other tabs show the tables you filled.

   ![The contract Overview tab](../images/contracts-02-overview.png)

   ![The Milestones tab](../images/contracts-03-milestones.png)

   ![The Clauses tab with the clause text that applies](../images/contracts-04-clauses.png)

   ![The Approvals tab](../images/contracts-05-approvals.png)

   On the **Clauses** tab each clause shows its final text: your override if you wrote one, else the library text.

To start from a template instead, call `sheria.contracts.api.create_contract_from_template(template, counterparty, contract_type)` from a script or the API; it creates a Draft from a **Legal Document Template**. Its inputs and errors are in [Contract](../reference/contract.md).

### 3. Submit for approval

1. On the contract detail page click **Submit for Approval**. The button appears only while the status is Draft.
2. If the contract has no approvers, the app answers `Cannot submit for approval: no approvers configured`. Add approvers in Desk and try again.

The contract moves to **Pending Approval**. Approver rows that were already decided before are reset so everyone decides again.

### 4. Approve or reject

1. Each approver opens the contract and clicks **Approve** or **Reject**. The buttons show while the status is Pending Approval. On Android the same actions are **Approve** and **Reject** in the bottom bar.
2. In sequential mode (**Parallel Approval** off) only the approver with the lowest **Sequence** among the Pending rows can act. In parallel mode any approver with a Pending row can act.
3. A rejection puts the contract back in **Under Review** and stores the comment on the approver's row. Edit the contract, then submit it again.
4. When every approver row is Approved the contract becomes **Approved**.

An approver who acts out of turn sees `You are not the next approver for this contract (mode: sequential)`. Anyone else sees `Contract is not pending approval (current status: ...)` when the status is not Pending Approval.

After approval, set the status to **Active** by hand when the contract takes effect, and to **Renewed**, **Expired** or **Terminated** as events happen.

### 5. Review the version history

1. Open the **Versions** tab. Every save, including the first, adds a version with a number and a summary of what changed.

   ![The Versions tab](../images/contracts-06-versions.png)

2. For the stored snapshot, open the version in Desk at `/desk/contract-version`, filtered on the contract.

   ![Contract Versions for one contract in Desk](../images/contract-version-02-list.png)

### 6. Run the AI review (optional)

1. Open the **AI Review** tab and click **Run AI Review**. The status changes to Pending and a background job reads the contract.

   ![The AI Review tab](../images/contracts-07-ai-review.png)

2. When the job finishes the tab shows a summary, key terms and obligations, risk flags, missing or non-standard clauses and suggested redlines. Nothing is applied to the contract; the review is advice for the lawyer.
3. A review also starts after a contract is inserted and after each new version, when **AI Review** is enabled.
4. If AI Review is off the app answers `AI Review is disabled in Sheria Settings`. A failed review leaves **AI Review Status** at Failed.

The review sends the contract text to the configured AI provider. Check the provider and your client confidentiality terms before you enable it.

### 7. Send for signature

Request signatures when the contract is approved. Follow [E-signature](e-signature.md). The request is linked to the contract and its name is written in the contract's **Signature Request** field.

## What happens in the background

- Saving validates the dates, flags overdue milestones, and adds a version row.
- Approval decisions are written by `record_approval_decision`, which refuses to act unless the status is Pending Approval.
- The AI job writes only the read-only `ai_*` fields.
- Permissions are applied on every list and open: see [Contract](../reference/contract.md#permissions).

## Verify

- The contract status reads Approved and each approver row is Approved with a decision time.
- The **Versions** tab shows one entry per save.
- The contract's **Signature Request** field holds a request name once one was created.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `End Date cannot be before Start Date` | Correct the dates on the contract. |
| `Cannot submit for approval: no approvers configured` | Add at least one row to **Approvers** in Desk. |
| `You are not the next approver for this contract (mode: sequential)` | An approver with a lower **Sequence** is still pending, or you are not on the list. In a hurry, tick **Parallel Approval**. |
| `Contract is not pending approval (current status: Draft)` | Submit the contract for approval first. |
| `Template not found: ...` | The template name passed to `create_contract_from_template` does not exist. |
| `AI Review is disabled in Sheria Settings` | Enable AI Review in [Sheria Settings](../reference/sheria-settings.md). |
| You cannot see a contract | A Lawyer sees only contracts where **Owner Lawyer** is their user. Ask a Legal Admin to change the owner or open it. |
