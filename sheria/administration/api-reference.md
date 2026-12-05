---
title: API reference
order: 80
---

Sheria exposes its features as whitelisted Frappe methods, called at `https://yoursite.example.com/api/method/<dotted.path>`. The web app uses the same methods. You can use them for integrations such as an intake form on your public website.

## Conventions

- **Authentication.** Send an API key and secret (**User > API Access > Generate Keys**) as `Authorization: token <api_key>:<api_secret>`, or a logged-in session cookie. Only the methods in [Guest endpoints](#guest-endpoints) work without authentication.
- **Verbs.** Methods marked POST reject GET. Pass arguments as JSON or form fields.
- **Permissions.** Methods check the caller's permissions on the documents they touch; lawyers see only their own cases. A missing permission returns a `403` with the Frappe permission message.
- **Responses.** A successful call returns `{"message": <value>}`. An error returns a Frappe exception with the messages listed on [Error messages](error-messages.md).

## Trust accounting

Module `sheria.api`. Trust methods need access to Trust Account Transaction and Trust Account Ledger, which only System Manager and Legal Admin have. See [Trust accounting](../workflows/trust-accounting.md).

| Method | Arguments | Returns |
|---|---|---|
| `create_trust_account_transaction` (POST) | `client`, `amount`, `transaction_type`, `description`, `reference` (optional) | The new transaction **as a draft**. It still has to be submitted by an approver. Needs create permission on the transaction and read on the Customer. |
| `get_client_trust_balance` | `client` | `{client, balance}` from the Customer's Trust Balance. |
| `get_client_trust_statement` | `client`, `date_from`, `date_to` (both optional) | Ledger entries in date order with name, transaction, date, type, amount, balance change, balance after and description. |
| `apply_client_payment` (POST) | `client`, `amount`, `payment_type`, `reference`, `description` | `{status, type, payment_entry}` for a Payment Entry, or `{..., transaction}` for a trust payment. See below. |

### apply_client_payment

Records money received from a client, or paid out of trust. The amount must be greater than zero, and you need permission to create Payment Entries and read the Customer (and to create Trust Account Transactions for the *Trust* type).

- With a Sales Invoice in `reference`, the payment is submitted against that invoice. The invoice must belong to the client, and the amount cannot exceed its outstanding balance. A bank payment records the reference number and date.
- Without a `reference`, a non-trust payment is recorded as an unallocated received Payment Entry. It needs a company in [Sheria Settings](../reference/sheria-settings.md) and a default receivable and cash or bank account.
- With the *Trust* type and no reference, a Trust Account Transaction of type Payment is created and submitted, with the description `Payment from trust account` unless you supply one.
- With the *Trust* type and a reference, the call is refused: record a received payment against the invoice, or a trust withdrawal without a reference.

## Billing

| Method | Arguments | Returns |
|---|---|---|
| `create_case_sales_order` (POST) | `case`, `amount` (optional), `payment_terms_template` (optional) | `{sales_order, total}`. The Sales Order is submitted. |
| `get_case_billing_status` | `case` | Agreed, billed, paid and outstanding amounts for the case's Sales Order. |
| `generate_invoice_from_timesheets` (POST) | `timesheets` (list), `client` | `{invoice, total, rows_count}`. |
| `generate_invoice_from_legal_fees` (POST) | `case` | A Sales Invoice for the case's unbilled Legal Fees; the fees are linked to it so they cannot be billed twice. |

See [Billing and invoicing](../workflows/billing-and-invoicing.md).

## Cases, hearings and fees

| Method | Purpose |
|---|---|
| `get_legal_cases`, `get_legal_case`, `create_legal_case` (POST), `update_legal_case` (POST) | List, read, create and update Legal Cases. |
| `get_case_hearings`, `get_case_hearing`, `create_case_hearing` (POST), `update_case_hearing` (POST) | The same for Case Hearings. |
| `get_legal_fees`, `get_legal_fee`, `create_legal_fee` (POST), `update_legal_fee` (POST) | The same for Legal Fees. |
| `get_case_statistics`, `get_upcoming_hearings`, `get_recent_activities`, `get_dashboard_data`, `get_calendar_events`, `get_case_activities` | Data for the web app's dashboard, calendar and case activity. |
| `generate_legal_document` | Fill a [Legal Document Template](../reference/legal-document-template.md) for a record. `sheria.client_services.doctype.legal_document_template.legal_document_template.generate_document` is the desk equivalent. |
| `get_case_emails`, `create_email_communication`, `search_emails`, `send_whatsapp`, `send_case_whatsapp`, `get_whatsapp_templates` | Email and WhatsApp helpers for a case. They send real messages. |

Hearing and attendance-fee actions are also available: `send_hearing_reminder` (POST) on Case Hearing, and `submit_note`, `approve_note` and `reject_note` (POST) on Attendance Fee Note.

## Generic helpers used by the web app

`get_doctype_list`, `get_doctype_doc`, `create_doctype_doc`, `update_doctype_doc`, `delete_doctype_doc` and `get_doctype_meta` read and write documents of any DocType the caller can access. `get_views`, `save_view`, `set_default_view`, `get_fields_layout`, `save_fields_layout`, `get_report_data`, `get_my_profile`, `update_my_profile` and `get_my_roles` support saved views, layouts, reports and the profile page. Users and invitations: `get_users`, `add_existing_users`, `update_user_role`, `remove_sheria_roles_from_user`, `invite_by_email` and `accept_invitation`; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Guest endpoints

Three methods accept requests from visitors who are not logged in. All are rate limited, trim their inputs and validate email addresses.

| Method | Arguments | Behaviour |
|---|---|---|
| `submit_service_request` (POST) | `service_type`, `description`, `client_name`; optional `priority`, `email`, `phone`, `preferred_date` | Creates a Service Request with status Received and returns `{status: "success", request_id}`. A client is matched only by an email already on a customer's contact; otherwise a new customer is created. `service_type` is a Legal Service code or name. `client_name` and `description` are required. Limits: 20 requests per hour per address, and 5 per hour per email. |
| `submit_contact` (POST) | `name`, `email`, `phone`, `message` | Creates a Contact, emails the **Admin Email** in Sheria Settings if one is set, and returns `{status: "success"}`. `name`, `email` and `message` are required. Limits: 20 per hour per address, 5 per hour per email. |
| `get_legal_resources` | `category` (default all), `search`, `page`, `page_size` (up to 50) | Published [Legal Resources](../reference/legal-resource.md), newest first, with `total` and `total_pages`. Resource bodies are not returned. |

`accept_invitation` (GET) is also open to guests: it takes the invitation key from the link in the invitation email. An invalid or expired key returns `Invalid or expired key`.

Esignature signing links use their own guest methods; see [E-signature](../workflows/e-signature.md).

## E-filing import

`sheria.legal_practice.efiling.import_cases(cases, firm)` (POST) imports cases and hearings that were read from a court e-filing portal. Only System Manager and Legal Admin can call it. It is repeatable: a case is matched on its tracking number plus court case number, and a hearing on a key built from the portal activity, so running it again updates instead of duplicating. `firm` is the name of your firm as it appears on the portal's party lists, used to identify your client.

Each item of `cases` has:

| Key | Meaning |
|---|---|
| `tracking_no`, `case_number`, `url` | Portal identifiers. |
| `portal_status` | `active` or fees waived becomes In Progress, `pending` becomes Open, `closed` becomes Closed, anything else becomes Archived. |
| `filing_date`, `case_type`, `station`, `description` | Case details. A matching Court, Case Type, Judge or Customer is created if it does not exist. |
| `parties` | List of `{category, role, name, firm}`. |
| `activities` | List of `{activity, date, room, judges, outcome, notes}`. Each becomes a Case Hearing; a past activity is Completed, or Adjourned when the outcome says so. |

It returns `{created, updated, hearings, errors}`. The portal sits behind a login that cannot be automated from the server, so the data is read in a browser session and posted to this method as JSON.

## Methods documented elsewhere

| Area | Page |
|---|---|
| AI reviews, Ollama connection | [AI Case Reviewer](../workflows/ai-case-reviewer.md) |
| Contracts and approvals | [Contracts](../workflows/contracts.md) |
| Esignature requests and webhooks | [E-signature](../workflows/e-signature.md) |
| Conveyancing, opinions, legislative drafts | [Legal advisory](../workflows/legal-advisory.md) |
| Client portal and external counsel | [Client portal](../workflows/client-portal-and-external-counsel.md) |
| Document search and Drive | [Document intelligence](../workflows/document-intelligence-and-drive.md) |
| Cloud sync | [Cloud sync](../workflows/cloud-sync.md) |
