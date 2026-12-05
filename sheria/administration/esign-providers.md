---
title: E-signature providers
order: 70
---

Sheria can deliver a signature request in three ways: the built-in **Internal** provider, which emails each signer a secure link, or an external service, **DocuSign** or **emSigner**. This page explains how to choose, what each provider needs in [Esign Settings](../reference/esign-settings.md), how status comes back, and what the error messages mean. For the day-to-day process read [E-signature](../workflows/e-signature.md).

## Choosing a provider

| | Internal | DocuSign | emSigner |
|---|---|---|---|
| Needs credentials | No | Integration key, RSA private key, account ID | API key, base URL, signer ID, webhook secret |
| Where the signer signs | Sheria's own signing page | DocuSign | emSigner |
| Email sent by | Your site's outgoing email | DocuSign | emSigner |
| Status comes back by | Immediately, because signing happens in Sheria | When `poll_status` is called | emSigner calls your site back (webhook) |
| Recorded for audit | Typed or drawn signature, consent text, network address, time | Envelope ID and status payload | Envelope ID and status payload |

The **Default Provider** in Esign Settings is used for new requests that do not name a provider. Each request can still choose its own on its **Provider** field. A request that names an unknown provider falls back to Internal and writes a warning to the Error Log.

## Internal provider

1. Open Esign Settings (`/desk/esign-settings`, or **Esignature > Esign Settings** in the Sheria web app) and set **Default Provider** to Internal.

   ![The Esign Settings form](../images/esign-settings-01-form.png)

2. Set **Email Subject Template** and **Email Body Template**. The placeholders are `{title}`, `{signer_name}` and `{signing_url}`. Leave them empty to get the defaults: the subject `Please sign: {title}`, and a short HTML message with a link.
3. Make sure your site can send email. The provider calls the site's standard email sending; if sending fails for one signer, the error is written to the Error Log as `Sheria Esign: failed to email signer` and the other signers are still processed.

Only signers whose status is Pending or Viewed are emailed. Each signer's link contains their own secret token.

**Expiry.** The **Expires On** field of each request sets when its links stop working. Set it on each request.

## DocuSign

1. In DocuSign, create an integration (an app) with JWT authentication, generate an RSA key pair, and grant consent for the user the integration acts as.
2. In Esign Settings fill in:
   - **DocuSign Integration Key (Client ID)**.
   - **DocuSign Client Secret (RSA private key)**: paste the private key (PEM) here. The field is a password field and is not shown again.
   - **DocuSign Account ID (API Account ID)**.
   - **DocuSign Base URL**: `https://demo.docusign.net/restapi` for the sandbox (the default) or `https://www.docusign.net/restapi` for production.
3. Set **Default Provider** to DocuSign, or choose DocuSign on individual requests.

How it behaves:

- DocuSign is enabled only when the client ID, private key and account ID are all present.
- The site signs in with a JWT (RS256, scope `signature impersonation`). When the base URL contains `demo` it uses `account-d.docusign.com`; otherwise it uses `account.docusign.com`.
- Sending creates an envelope with the subject `Please sign: <title>`, the document, and one recipient per signer in sign order. The envelope ID and DocuSign's reply are stored on the request.
- Status is read when `sheria.esignature.api.poll_status(request_name)` runs. It maps `completed` to Completed and `declined` or `voided` to Voided. No scheduled job calls it, so call it from a script or the API when you need an update.

> **Requires external service configuration:** a DocuSign account and credentials.

## emSigner

1. From emSigner obtain your API key, the base URL for your tenant and your signer (tenant) ID.
2. Choose a long random **EmSigner Webhook Secret**.
3. In Esign Settings fill in **EmSigner API Key**, **EmSigner Base URL** (default `https://api.emsigner.com/v1`), **EmSigner Signer ID (Tenant)** and **EmSigner Webhook Secret**.
4. Make sure `https://yoursite.example.com` is reachable from the internet, because emSigner calls it back.

How it behaves:

- emSigner is enabled only when the API key, base URL and signer ID are present.
- Sending posts the envelope to `{base URL}/envelopes` with a Bearer key. The request includes a callback URL: `https://yoursite.example.com/api/method/sheria.esignature.api.emsigner_webhook?request=<request name>&sig=<signature>`.
- The signature is the HMAC-SHA256 (hex) of the request name, keyed with the webhook secret. When emSigner calls back, the site recomputes it and accepts the call only if it matches.
- The webhook accepts POST only, is limited to 60 calls a minute, and maps the status in the payload: `signed` or `completed` set Completed; `declined`, `voided` or `cancelled` set Voided; `partially_signed` or `in_progress` set Partially Signed. The payload is stored on the request.
- `poll_status` also reads `{base URL}/envelopes/{id}/status`.

If you change the webhook secret, callbacks registered for older envelopes no longer verify.

> **Requires external service configuration:** an emSigner account, credentials and a callback URL.

## Error messages

| Message | Meaning and fix |
|---|---|
| `DocuSign is not configured. Add credentials in Esign Settings.` | The provider on the request is DocuSign but a credential is missing. Fill in the DocuSign fields. |
| `EmSigner is not configured. Add credentials in Esign Settings.` | The same for emSigner. |
| `DocuSign private key is not configured in Esign Settings.` | The RSA private key field is empty. |
| `EmSigner Webhook Secret is not configured in Esign Settings.` | Set the webhook secret before sending. |
| `Cannot send a signature request in status '{0}'.` | The Internal provider only sends Draft or Sent requests. |
| `Missing request reference.` | The webhook call has no `request` parameter. |
| `Signature request not found.` | The webhook names a request that does not exist. |
| `Invalid callback signature.` | The `sig` does not match; the secret differs or the URL was altered. |
| `Signature request is not configured for EmSigner.` | The webhook names a request whose provider is not EmSigner. |
| `Sheria Esign: failed to email signer` (Error Log) | The email for a signer failed; check outgoing email settings and the address. |

## Who can change these settings

System Manager has full access to Esign Settings, Legal Admin can read and write, and Lawyers can read. Credentials are password fields: treat them as secrets and do not paste them into tickets or chat.

## Related pages

- [Esign Settings](../reference/esign-settings.md)
- [Document Signature Request](../reference/document-signature-request.md)
- [E-signature](../workflows/e-signature.md)
- [Error messages](error-messages.md)
