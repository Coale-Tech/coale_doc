---
title: Esign Settings
order: 10
---

Esign Settings is the single settings record that decides how signature requests are delivered. It holds the default provider, the credentials for DocuSign and emSigner, and the expiry and email wording used by the built-in (Internal) provider. For provider choices and setup steps read [E-signature providers](../administration/esign-providers.md).

![The Esign Settings form](../images/esign-settings-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Default Provider | `default_provider` | Select | Yes | Provider used when a request is created without one. Internal needs no credentials. DocuSign and EmSigner only work once their credential fields below are filled in. Options: `Internal`, `DocuSign`, `EmSigner`. Default: `Internal`. |
| DocuSign Integration Key (Client ID) | `docusign_client_id` | Data |  | DocuSign integration key (client ID). |
| DocuSign Client Secret (RSA private key) | `docusign_client_secret` | Password |  | Despite the label, this holds the RSA private key (PEM text) used for the DocuSign JWT grant. Stored as a password field. |
| DocuSign Account ID (API Account ID) | `docusign_account_id` | Data |  | DocuSign API account ID. |
| DocuSign Base URL | `docusign_base_url` | Data |  | Base URL of the DocuSign REST API. Use `https://demo.docusign.net/restapi` for the sandbox and `https://www.docusign.net/restapi` for production. A URL containing `demo` makes the app authenticate against `account-d.docusign.com`; any other URL uses `account.docusign.com`. Default: `https://demo.docusign.net/restapi`. |
| EmSigner API Key | `emsigner_api_key` | Password |  | Bearer key sent to emSigner. Stored as a password field. |
| EmSigner Base URL | `emsigner_base_url` | Data |  | Endpoint issued by emSigner for your tenant. Default: `https://api.emsigner.com/v1`. |
| EmSigner Signer ID (Tenant) | `emsigner_signer_id` | Data |  | emSigner signer (tenant) ID. |
| EmSigner Webhook Secret | `emsigner_webhook_secret` | Password |  | Shared secret used to sign the callback URL and to check the signature on calls coming back from emSigner. Stored as a password field. |
| Default Expiry (days) | `internal_expiry_days` | Int |  | Intended default life of an Internal signing link in days. Default: `14`. |
| Email Subject Template | `internal_email_subject` | Data |  | Subject of the email sent to each signer. Placeholder: `{{title}}`. Default: `Please sign: {title}`. |
| Email Body Template | `internal_email_template` | Text |  | HTML body of the email sent to each signer. Placeholders: `{{title}}`, `{{signer_name}}`, `{{signing_url}}`. Default: `<p>Hello {signer_name},</p> <p>You have been asked to sign <strong>{title}</strong>.</p> <p>Please open the secure signing link below to review and sign the document.</p> <p><a href="{signing_url}">Open the signing page</a></p> <p>This link is unique to you. Please do not share it.</p> <p>Thank you,<br>Sheria</p>`. |

## Naming and type

- DocType: `Esign Settings` (module Esignature), a **Single** DocType: there is exactly one record, opened from the Desk search bar or at `/desk/esign-settings`.
- The Sheria web app opens it at **Esignature > Esign Settings**.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes |  |  |  |
| Lawyer | Yes |  |  |  |  |

## Controller behaviour

The DocType has no validation of its own. Its values are read when a request is sent:

- A provider counts as configured only when its fields are filled: DocuSign needs client ID, private key and account ID; emSigner needs API key, base URL and signer ID.
- An unconfigured external provider stops the send with `{0} is not configured. Add credentials in Esign Settings.`
- DocuSign without a private key stops with `DocuSign private key is not configured in Esign Settings.`
- emSigner without a webhook secret stops with `EmSigner Webhook Secret is not configured in Esign Settings.`
- If the provider name on a request is not one of the three, the Internal provider is used and a warning is written to the Error Log.

## Related pages

- [E-signature providers](../administration/esign-providers.md)
- [E-signature](../workflows/e-signature.md)
- [Document Signature Request](document-signature-request.md)
- [Sheria Settings](sheria-settings.md)
