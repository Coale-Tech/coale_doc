---
title: Error messages
order: 90
---

Messages you may see in the desk or from the API, with the cause and the fix. Messages with `{0}` show a value in their place.

## Cases and hearings

| Message | Cause | What to do |
|---|---|---|
| Hearing date cannot be in the past | A **new** hearing was saved with a past date. Existing hearings can keep their date, and imports are exempt. | Choose today or a later date. To record a hearing that already took place, set the date correctly and mark it completed afterwards. |
| No lawyer assigned to this case | **Send Reminder** was used on a hearing whose case has no Assigned Lawyer. | Assign a lawyer on the case. |
| Assigned lawyer has no linked user account | The Employee has no **User**. | Link a user on the Employee record. |
| Not permitted | You do not have access to that case or its documents. | Ask a Legal Admin to assign you to the case. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Closed On cannot be before Opened On | Dates on an Investigation are the wrong way round. | Correct the dates. |
| Website URL must start with http:// or https:// | Court **Website** has no scheme. | Add `https://`. |

## Attendance fee notes

| Message | Cause | What to do |
|---|---|---|
| A fee note can only be filed for a hearing that has taken place. | The hearing is not Completed and its date is still in the future. | Record the hearing outcome, or wait until the hearing date. |
| `{0}` already has a fee note for this hearing (`{1}`). | The lawyer already has a note for that hearing. | Open the existing note. |
| You can only file fee notes for yourself. | A lawyer chose another lawyer's name. | Choose your own name, or ask a Legal Admin. |
| Status changes only through Submit, Approve or Reject. | The Status field was edited directly. | Use the buttons. |
| This fee note is `{0}` and can no longer be edited. | The note is no longer Draft or Rejected. | A Submitted note can be rejected by a Legal Admin, which lets the lawyer edit and re-submit it. |
| Write the attendance report before submitting. | The report field is empty. | Fill it in. |
| Only Draft or Rejected notes can be submitted. / Only Submitted notes can be approved. / Only Submitted notes can be rejected. | The button was used in the wrong state. | Refresh the form. |
| Give the lawyer a reason for the rejection. | Reject was clicked without a reason. | Enter the reason. |
| Set a fee amount (or an Attendance Fee Rate for this hearing type) before approving. | No amount and no rate for the hearing type. | Enter an amount or add an [Attendance Fee Rate](../reference/attendance-fee-rate.md). |
| Only a Legal Admin can do this. | Approve or Reject by a non-admin. | Ask a Legal Admin. |

## Trust accounting

| Message | Cause | What to do |
|---|---|---|
| Amount must be greater than zero | Amount is zero or negative. | Enter a positive amount. |
| Customer `{0}` is disabled | The client is disabled. | Enable the customer or choose another. |
| Insufficient trust balance. Available: `{0}`, Requested: `{1}` | A Withdrawal or Payment would take the balance below zero. | Reduce the amount or record a Deposit first. |
| Cancelling this deposit would leave a negative trust balance (available `{0}`, reversing `{1}`). Reverse the dependent withdrawals first. | A deposit that later withdrawals depend on was cancelled. | Cancel the later withdrawals first. |

## Billing and invoicing

| Message | Cause | What to do |
|---|---|---|
| No company is configured. Set a company in Sheria Settings to bill clients. | Sheria Settings has no **Company**. | Set it on the General tab. |
| Set a client on the case before creating a Sales Order. | The case has no client. | Choose a client. |
| Case `{0}` already has Sales Order `{1}`. | A case can have one fee-agreement Sales Order. | Open the existing order. |
| Enter the agreed fee amount. | The Agreed Fee was blank or zero. | Enter it. |
| No billable lines to invoice | Nothing unbilled to put on the invoice. | Check the time and fee entries. |
| No unbilled legal fees found for this case | Every fee already has an invoice. | None needed. |
| Timesheet `{0}` is not submitted and cannot be invoiced | A draft timesheet was selected. | Submit the timesheet first. |
| Legal Case `{0}` has no client and cannot be invoiced | The case has no client. | Choose a client. |
| Timesheet rows belong to `{0}`, not `{1}` | Rows from a different case were selected. | Select only rows for one case and client. |
| No billable unbilled entries found | The timesheet rows are not billable, or already invoiced. | Tick *Is Billable* or choose other rows. |
| Payment amount must be greater than zero | `apply_client_payment` was called with zero. | Use a positive amount. |
| Amount `{0}` exceeds invoice outstanding balance `{1}` | The payment is bigger than the invoice balance. | Lower the amount. |
| Invoice `{0}` does not belong to `{1}` / Sales Invoice `{0}` not found | Wrong invoice reference. | Check the invoice and client. |
| Trust payments cannot be applied to a Sales Invoice reference. Record a Receive payment against the invoice, or a Trust withdrawal without a reference. | A *Trust* payment was combined with a reference. | Follow the message. |
| A positive consultation fee is required to create an invoice / A positive service fee is required to create an invoice | The fee is empty. | Set the fee. |
| This consultation is already invoiced (`{0}`) / This service request is already invoiced (`{0}`) | An invoice already exists. | Open it. |
| Invoice can only be created for Approved, In Progress, or Completed requests | The Service Request is not far enough along. | Approve it first. |

## Clients, leads and invitations

| Message | Cause | What to do |
|---|---|---|
| KRA PIN must match format: A/P followed by 9 digits and a letter (e.g., A123456789B) | A Lead or Opportunity has a malformed KRA PIN. | Correct it. |
| KRA PIN `{0}` is already used by `{1}` | Another record has the same PIN. | Use the existing record. |
| Name is required for Individual clients / Company/Organization name is required for Company clients | Client Type needs the matching name. | Fill it in. |
| Invalid or expired key | An invitation link was used after three days, twice, or was mistyped. | Send a new [invitation](../reference/sheria-invitation.md). |
| Cannot invite for this role | Only a System Manager can invite someone as System Manager. | Ask one. |

## Documents

| Message | Cause | What to do |
|---|---|---|
| Template uses undefined merge fields: … | Placeholders in the template are not in the Merge Fields table. | Add them, or accept that they will print blank. |
| Uploaded file not found / This file is already attached to another document and cannot be moved / This file is already attached to a different case | A Drive upload could not be attached. | Upload the file again from the case. |
| Not permitted to add documents to this case | You do not have write access to the case. | Ask a Legal Admin. |

For messages from AI, WhatsApp, e-signature and cloud sync, see the setup pages for each area, and [Troubleshooting](troubleshooting.md).
