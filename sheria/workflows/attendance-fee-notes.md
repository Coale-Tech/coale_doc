---
title: Attendance fee notes
order: 30
---

An **Attendance Fee Note** is how an advocate claims the fee for attending a hearing and files the attendance report. A Legal Admin approves it, and approval creates a draft **Purchase Invoice** to the advocate as a supplier, so Accounts can pay it. Field detail is in [Attendance Fee Note](../reference/attendance-fee-note.md) and [Attendance Fee Rate](../reference/attendance-fee-rate.md).

## The flow

| Step | Who | What happens | Status |
|---|---|---|---|
| 1 | Legal Admin | Sets the fee per hearing type in [Attendance Fee Rate](../reference/attendance-fee-rate.md). | |
| 2 | Lawyer | After the hearing, opens it and chooses **Actions > File Fee Note & Report**, writes the report and saves. | Draft |
| 3 | Lawyer | Presses **Submit for Approval**. | Submitted |
| 4a | Legal Admin | Presses **Approve**. A draft Purchase Invoice is created and the report is appended to the hearing notes. | Approved |
| 4b | Legal Admin | Presses **Reject** and enters a reason. The note returns to the lawyer, who can edit and resubmit. | Rejected |
| 5 | Accounts | Reviews, submits and pays the Purchase Invoice. When it is paid the note becomes Paid. If the payment is cancelled, the note goes back to Approved. | Paid |

## 1. Set the rates

![Attendance Fee Rate list](../images/attendance-fee-notes-05-rates.png)

One record per hearing type (Mention, Full Hearing, Ruling, Directions, Settlement Conference) with a **Fee per Attendance**. Lawyers can read the rates; only Legal Admin and System Manager change them.

## 2. File a note

A note can be filed only for a hearing that has taken place: the hearing must be Completed, or its date must be today or earlier. Otherwise saving stops with `A fee note can only be filed for a hearing that has taken place.`

![Draft fee note](../images/attendance-fee-notes-02-draft.png)

| Field | Notes |
|---|---|
| Case Hearing | Required. The case, court, hearing date and hearing type are copied from it. |
| Lawyer | Required. Filled with the Employee linked to your user. A lawyer can file only for themself: `You can only file fee notes for yourself.` |
| Fee Amount | Set from the Attendance Fee Rate for the hearing type. A lawyer cannot change it; a Legal Admin can before approval. |
| Attendance Report | What happened, the outcome and next steps. Required before submitting. Attach the court order or cause list with Attachments. |

Each lawyer can have one note per hearing: `{0} already has a fee note for this hearing ({1}).`

While a note is Draft or Rejected the lawyer can edit it. After submission it is locked for the lawyer: `This fee note is {0} and can no longer be edited.` Status cannot be edited directly: `Status changes only through Submit, Approve or Reject.`

## 3. Submit for approval

Press **Submit for Approval** on a Draft or Rejected note. If the report is empty: `Write the attendance report before submitting.`

![Submitted fee note with Approve and Reject](../images/attendance-fee-notes-03-submitted.png)

## 4. Approve or reject

Only a Legal Admin or System Manager can approve or reject (`Only a Legal Admin can do this.`).

**Approve** (Submitted notes only) does the following:

1. Stops with `Set a fee amount (or an Attendance Fee Rate for this hearing type) before approving.` if the fee is zero.
2. Finds or creates a **Supplier** whose name equals the lawyer's Employee name (supplier group *Services*, type Individual). The same person is never duplicated.
3. Creates a draft **Purchase Invoice** for the Sheria Settings company with one line `Court attendance: <hearing type> (<court case number>)` at the fee amount. It is left as a draft for Accounts to review, submit and pay.
4. Appends the report to the hearing's notes as `--- Report by <lawyer> (<note>) ---`.
5. Sets the note to Approved and stores the Supplier and Purchase Invoice links. Use **View > Purchase Invoice** to open it.

**Reject** needs a reason (`Give the lawyer a reason for the rejection.`) and works on Submitted notes only (`Only Submitted notes can be rejected.`). The reason shows on the note.

![Approved fee note](../images/attendance-fee-notes-04-approved.png)

## 5. Payment

When the Purchase Invoice is paid through a Payment Entry, the note becomes **Paid**. Cancelling that payment returns it to **Approved**.

## Who sees what

A Legal Admin or System Manager sees all notes. A Lawyer sees only their own. The list below shows the three states side by side.

![Attendance Fee Note list](../images/attendance-fee-notes-01-list.png)

## Related pages

- [Hearings and reminders](hearings-and-reminders.md)
- [Billing and invoicing](billing-and-invoicing.md)
- [Error messages](../administration/error-messages.md)
