---
title: Document Signature Request
order: 20
---

A Document Signature Request asks one or more people to sign a document. It stores the document text or attachment, the signers and their order, the provider that delivers it, and the audit trail: when each person viewed and signed, from which address, and what they typed. Requests usually start from a [Contract](contract.md), but any record can be the reference.

![A Document Signature Request in Desk](../images/document-signature-request-01-form.png)

![The Document Signature Request list in Desk](../images/document-signature-request-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Name shown to signers in the email and on the signing page. Required. |
| Status | `status` | Select |  | Draft until sent. Setting it to Sent in Desk sends the request. The signing page moves Sent to Partially Signed when a signer opens the link, and to Completed once everyone has signed. Voided is set by a void or a decline. Expired is stored the first time someone opens the link after **Expires On**. Options: `Draft`, `Sent`, `Partially Signed`, `Completed`, `Voided`, `Expired`. Default: `Draft`. |
| Provider | `provider` | Select |  | Delivery method: Internal (email with a signing link), DocuSign or EmSigner. Options: `Internal`, `DocuSign`, `EmSigner`. Default: `Internal`. |
| Created By | `created_by` | Link |  | The user who created the request; filled on insert. Read-only. |
| Reference DocType | `reference_doctype` | Link |  | DocType of the record being signed, for example Contract. |
| Reference Name | `reference_name` | Dynamic Link |  | Name of the record being signed. |
| Expires On | `expires_on` | Datetime |  | After this time the link no longer works and the request shows as expired. Leave empty for no expiry. |
| Completed On | `completed_on` | Datetime |  | When the last signer signed. Read-only. |
| Document Content | `document_content` | Long Text |  | Text or HTML shown to signers on the signing page. It is sanitised before display. |
| Document Attachment | `document_attachment` | Attach |  | Optional file shown to signers, and passed to DocuSign or emSigner as the document. |
| Signers | `signers` | Table | Yes | Who must sign; see Child table: Document Signature Signer below. At least one row is required. |
| External Envelope ID | `external_envelope_id` | Data |  | ID returned by DocuSign or emSigner, used for status checks. Read-only. |
| Last External Status Payload | `external_status_payload` | Code |  | Last raw JSON status returned by the external provider. Read-only. |
| Amended From | `amended_from` | Link |  | Link to the request this one replaces. Read-only. |

### Child table: Document Signature Signer

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Signer Name | `signer_name` | Data | Yes | Name of the signer. Required. |
| Signer Email | `signer_email` | Data | Yes | Email address the signing link is sent to. Required. Must be a valid address. |
| Sign Order | `sign_order` | Int |  | Signing order. A signer cannot sign until every signer with a lower order has signed. Default: `1`. |
| Status | `status` | Select |  | Pending (default), Viewed when the signer opens the link, Signed, or Declined. Options: `Pending`, `Viewed`, `Signed`, `Declined`. Default: `Pending`. |
| Signed On | `signed_on` | Datetime |  | When the signer signed. |
| Viewed On | `viewed_on` | Datetime |  | When the signer first opened the link. |
| IP Address | `ip_address` | Data |  | Network address the signature came from. |
| Signature Data | `signature_data` | Long Text |  | What the signer submitted: the typed name, or a drawn signature as image data. |
| Signing Token | `signing_token` | Data |  | Secret 32-character token in the signing link; created automatically. It is the only credential the signer needs. Read-only. Hidden. Unique. |
| Consent Text Shown | `consent_text` | Text |  | Consent statement shown to the signer; the default wording is used when empty. |

## Naming and type

- DocType: `Document Signature Request` (module Esignature); the signers are in the child DocType `Document Signature Signer`.
- Naming: series `ESIGN-.YYYY.-.#####`.
- The DocType supports amendment (**Amended From**).

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |
| Legal Assistant | Yes |  |  |  |  |

## Controller behaviour

- **On validate:** every signer row without a token gets a new one, and each signer email is checked; an invalid address stops the save.
- **On insert:** `created_by` is set to the current user.
- **On update:** when `status` changes to Sent, the request is sent through its provider (`sheria.esignature.api.send_for_signature`). Saving a request with status Draft sends nothing.
- No email, DocuSign call or emSigner call happens while a request stays in Draft.

**Whitelisted methods** (module `sheria.esignature.api`)

| Method | What it does | Errors |
|---|---|---|
| `create_signature_request(reference_doctype, reference_name, signers, title, provider, expires_on, document_content, document_attachment)` | Creates a Draft request. Needs create permission on the request and read permission on the referenced record. Provider defaults to **Default Provider** in [Esign Settings](esign-settings.md), else Internal. | `At least one signer is required.`, `Each signer requires signer_name and signer_email.` |
| `send_for_signature(request_name)` | Moves Draft to Sent and sends through the provider. | `Cannot send a signature request in status '{0}'.` (Internal provider) |
| `void_signature_request(request_name, reason)` | Sets status Voided and records the reason. | `Cannot void a request in status '{0}'.` for Completed or Voided |
| `poll_status(request_name)` | Asks the provider for the current status and updates the request. | |

**Public methods used by the signing page.** They need no login; the signer's token is the credential.

| Method | Limit | What it does |
|---|---|---|
| `get_signing_context(token)` | 60 per minute | Returns the document for the signer and marks the signer Viewed the first time. Returns a message instead for a voided, expired or completed request. |
| `submit_signature(token, signature_data, consent)` | 20 per minute | Records the signature. Completes the request when all signers have signed. |
| `decline_signature(token, reason)` | | Sets the signer to Declined and the request to Voided. |
| `emsigner_webhook(request, sig, ...)` | 60 per minute, POST | Receives status calls from emSigner; see [E-signature providers](../administration/esign-providers.md). |

Messages the signer can see:

| Message | When |
|---|---|
| `This signing link is invalid.` | The token matches no signer. |
| `This signing link has expired. Please contact the sender.` | **Expires On** has passed. |
| `This signing request has been voided and is no longer active.` | The request is Voided. |
| `This document has been fully signed.` | The request is Completed. |
| `This signing request is no longer active.` | A signature is submitted for a request that is not active. |
| `This document has already been signed.` | The signer already signed. |
| `Earlier signers must sign first.` | A signer with a lower **Sign Order** has not signed. |
| `You must confirm the consent disclosure to sign.` | The consent box was not ticked. |
| `Signature data is required.` | The signature field was empty. |

When every signer has signed, the request becomes Completed and `completed_on` is stamped. If the referenced DocType has a field named `signature_status`, it is set to Completed. [Contract](contract.md) has no such field, so contracts are not updated; the contract keeps the request name in **Signature Request**.

## Related pages

- [E-signature](../workflows/e-signature.md)
- [Esign Settings](esign-settings.md)
- [E-signature providers](../administration/esign-providers.md)
- [Contract](contract.md)
