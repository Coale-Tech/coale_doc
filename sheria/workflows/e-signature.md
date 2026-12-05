---
title: E-signature
order: 130
---

This page shows how to get a document signed electronically in Sheria: set up how requests are delivered, create a request for one or more signers, send it, follow its progress, and handle the cases where someone declines or the link expires. The record is described in [Document Signature Request](../reference/document-signature-request.md) and the settings in [Esign Settings](../reference/esign-settings.md).

## Goal

Collect legally recorded signatures on a document, in a fixed order if needed, and keep an audit trail of who viewed and signed it, when, and from which network address.

## Prerequisites

- You hold the Lawyer, Legal Admin or System Manager role.
- **Esign Settings** has a **Default Provider**. Internal needs no credentials; for DocuSign or emSigner follow [E-signature providers](../administration/esign-providers.md).
- For the Internal provider, your site can send email.
- Each signer has an email address. The document is either typed or pasted into **Document Content**, or attached.
- The referenced record, for example a [Contract](../reference/contract.md), exists.

## Steps

### 1. Check the provider settings

1. Open Esign Settings: in Desk go to `/desk/esign-settings`, or in the Sheria web app choose **Esignature > Esign Settings**.
2. Confirm **Default Provider**. Leave the provider fields you do not use empty.

   ![The Esign Settings form in Desk](../images/esign-settings-01-form.png)

   ![Esign Settings in the Sheria web app](../images/e-signature-04-spa-settings.png)

### 2. Create the request

The Sheria web app cannot create a request (its form cannot show the signers table), so create it in Desk, or call the method.

1. In Desk go to `/desk/document-signature-request/new`.
2. Enter a **Title** (signers see it), choose the **Provider**, and set **Reference DocType** and **Reference Name**, for example `Contract` and the contract name.
3. Set **Expires On** so the links stop working after a date.
4. Fill **Document Content** with the text signers will read, or attach a file in **Document Attachment**.
5. In **Signers**, add one row per signer: **Signer Name**, **Signer Email**, and **Sign Order**. Signers with the same order sign in any order; a higher order waits for all lower ones. Leave **Status** at Pending.
6. Save. The request is a **Draft** and nothing has been sent.

   ![A Document Signature Request in Draft](../images/document-signature-request-01-form.png)

From code or a script you can instead call `sheria.esignature.api.create_signature_request(...)`, or, from a contract, `sheria.contracts.api.request_signatures(contract, signers)`, which also writes the request's name into the contract's **Signature Request** field. The Android app's **Send for signature** on a contract opens a Document Signature Request form prefilled with the contract (see [Android](../developer/android.md)).

### 3. Send it

1. Change **Status** from Draft to **Sent** and save. To send from code, or from the Android app's **Send** button, call `sheria.esignature.api.send_for_signature(request_name)`; it sets a Draft request to Sent and then runs the provider.
2. With the Internal provider each signer whose status is Pending receives an email with their own link. With DocuSign or emSigner the provider is called and takes over delivery.
3. If the provider is not configured the send stops with `DocuSign is not configured. Add credentials in Esign Settings.` (or the same for EmSigner), and the request stays as it was.

### 4. The signer signs

The signer opens their link, which leads to the signing page at `https://yoursite.example.com/esign?token=<their token>`. No login is needed; the token is the credential.

![The public signing page](../images/e-signature-03-signing-page.png)

1. The page shows the **Document** and a **Your Signature** card.
2. The signer types their full legal name in **Type your full legal name to sign**, ticks the consent box and clicks **Sign document**.
3. The page confirms `Your signature has been recorded. Thank you.` When the last signer signs it adds `All parties have signed — this request is now complete.`
4. A signer who clicks **Decline** and confirms (`Decline this signing request? This cannot be undone.`) ends the request: the signer's status becomes Declined and the request becomes Voided.

A page that says `The signing link you used is missing a token, invalid, or has expired.` means the token is wrong or the request is no longer available.

### 5. Follow progress

1. Open the request in Desk, or **Esignature > Signature Requests** in the Sheria web app.

   ![The Signature Requests list in the Sheria web app](../images/e-signature-01-spa-list.png)

   ![The request list in Desk](../images/document-signature-request-02-list.png)

2. Read the statuses:

   | Request status | Meaning |
   |---|---|
   | Draft | Not sent. |
   | Sent | Sent; nobody has opened it yet. |
   | Partially Signed | At least one signer has opened or signed. |
   | Completed | Everyone signed. **Completed On** is set. |
   | Voided | Voided by staff, or a signer declined. |
   | Expired | The link was opened after **Expires On**. |

3. Per signer, the **Signers** table in Desk shows Pending, Viewed, Signed or Declined with times and the network address. The web app's detail page for a request shows the header and activity timeline but not the signers table, so read signers in Desk (or the **Signers** tab of the Android app).

### 6. Void or re-check

- To cancel, call `sheria.esignature.api.void_signature_request(request_name, reason)`, or tap **Void** on Android. It works on any request that is not Completed or Voided and records the reason as a comment.
- To refresh a DocuSign or emSigner request, call `sheria.esignature.api.poll_status(request_name)`. emSigner also calls your site back on its own.

## What happens in the background

- Saving the request creates a 32-character token for each signer and validates the email addresses.
- Moving to Sent runs the provider. Internal sends email; DocuSign creates an envelope; emSigner creates an envelope and registers a signed callback address.
- The first time a signer opens their page, `viewed_on` is stamped and the signer is set to Viewed. The first view also moves a Sent request to Partially Signed.
- The signing page is limited to 60 views and 20 signature submissions a minute from one address.
- When all signers have signed, the request becomes Completed and `completed_on` is set. If the referenced DocType has a `signature_status` field, that field is set to Completed. Contract has no such field.
- An expired request is marked Expired when somebody opens its link after the **Expires On** time. No scheduled job expires requests in bulk.

## Verify

- The request status is Completed and every signer row is Signed with **Signed On** and **IP Address** filled.
- The contract's **Signature Request** field names the request.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `At least one signer is required.` | Add a signer row. |
| `Each signer requires signer_name and signer_email.` | Fill both for every signer. |
| `Cannot send a signature request in status 'Completed'.` | Only Draft and Sent requests can be sent. |
| `This signing link has expired. Please contact the sender.` | Create a new request, or set a later **Expires On** and set the status back to Sent. |
| `This signing request has been voided and is no longer active.` | Create a new request. |
| `Earlier signers must sign first.` | A signer with a lower **Sign Order** has not signed yet. |
| `You must confirm the consent disclosure to sign.` | The signer must tick the consent box. |
| `This document has already been signed.` | The signer's link was already used. |
| `Cannot void a request in status 'Completed'.` | A finished request cannot be voided. |
