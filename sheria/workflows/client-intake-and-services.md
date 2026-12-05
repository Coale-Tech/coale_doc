---
title: Client intake and services
order: 60
---

This page covers how new work reaches the firm: the **service catalogue**, **service requests** (including from the public website), **consultations**, **client feedback**, and the CRM hand-off that creates a case from a won opportunity.

## 1. The service catalogue

Publish what you offer so clients can request it.

| Record | Purpose |
|---|---|
| [Service Category](../reference/service-category.md) | Groups services (for example Advisory, Conveyancing). Categories can be nested with *Parent Category* and ordered with *Sort Order*. |
| [Legal Service](../reference/legal-service.md) | One offering: code, name, category, price, billing type, estimated duration, requirements and terms. Tick *Featured* to highlight it, untick *Is Active* to hide it. |
| [Legal Resource](../reference/legal-resource.md) | Articles, FAQs, guides, news, forms and templates. Only resources ticked **Published** are served to the public. |

![Legal Service](../images/client-intake-and-services-07-legal-service-form.png)

![Legal Resource](../images/client-intake-and-services-08-legal-resource.png)

## 2. Service requests

A **Service Request** is a client asking for a service. Staff can create one in Desk; clients and website visitors can submit one through the public form or the client portal.

![Service Request](../images/client-intake-and-services-01-service-request.png)

The urgency chosen by the client sets the *Priority*: Normal gives Medium, Urgent gives High and Critical gives Critical. A *Preferred Date* in the past is refused (`Preferred date cannot be in the past`).

### Statuses

Draft, Received, Under Review, Approved, In Progress, Completed, Rejected and Cancelled.

### Review

Legal Admin and System Manager see **Actions > Approve** and **Actions > Reject** while the request is Received or Under Review.

![Actions menu](../images/client-intake-and-services-02-actions-menu.png)

| Action | Result |
|---|---|
| **Approve** | Asks *Approve this service request? A Legal Case will be created automatically.* Sets the status to Approved and creates a **Legal Case** for the client. The *Service Request Approved* notification can email the client (see [Notifications](../administration/notifications.md)). |
| **Reject** | Asks for a reason, stored in *Rejection Reason*, and sets the status to Rejected. |

Setting a request to Completed stamps *Actual Completion*.

### Invoice a request

For Approved, In Progress and Completed requests that have a **Service Fee** and no invoice, **Create > Create Invoice** raises a Sales Invoice. It stops with `A positive service fee is required to create an invoice` or `This service request is already invoiced ({0})`. The invoice number is stored in *Invoice Reference*; payments update *Payment Status* (Pending, Partial, Paid). See [Billing and invoicing](billing-and-invoicing.md).

### From the public website

Three public (guest) endpoints exist, documented in the [API reference](../administration/api-reference.md#guest-endpoints):

- `submit_service_request` creates a Service Request. It is rate limited and binds the request to the Customer whose Contact has the same email address.
- `submit_contact` takes a name, email and message and emails the *Admin Email* in [Sheria Settings](../getting-started/sheria-settings.md).
- `get_legal_resources` returns published resources.

## 3. Consultations

A **Consultation** records an appointment between a client and a lawyer.

![Consultation](../images/client-intake-and-services-04-consultation.png)

| Item | Detail |
|---|---|
| Date | *Consultation Date* is required. |
| Status | Scheduled, In Progress, Completed, Cancelled, No Show. |
| Type | Initial, Follow-up, Case Review, General Advice. |
| Invoice | **Create > Create Invoice** needs a positive *Consultation Fee*. It stops with `This consultation is already invoiced ({0})`. The line is billed as *Legal Consultation*. Paying the invoice ticks *Paid*. |
| AI | **AI > Run AI Review** (or *Re-run*) summarises the consultation with the configured AI provider. See [AI case reviewer](ai-case-reviewer.md). |

## 4. Client feedback

A **Client Feedback** record holds four star ratings (overall, communication, timeliness, value), free text and an *Anonymous* flag, linked to a client, a service request or a case. Staff move it through Submitted, Reviewed and Acknowledged and can write a *Response*. **AI > Run AI Review** adds sentiment, themes, a summary and a suggested response.

![Client Feedback](../images/client-intake-and-services-05-client-feedback.png)

Clients can read and create feedback.

## 5. From CRM to case

If the CRM app is installed, Sheria validates leads and opportunities and converts won work:

- **KRA PIN** format is checked: `A` or `P`, nine digits and a letter (`KRA PIN must match format: A/P followed by 9 digits and a letter (e.g., A123456789B)`). A PIN already used elsewhere is refused: `KRA PIN {x} is already used by {y}`.
- *Individual* clients need a name (`Name is required for Individual clients`); *Company* clients need an organisation name (`Company/Organization name is required for Company clients`).
- Setting an Opportunity to **Converted** creates the Customer if there is none and a Legal Case.

The extra fields (client type, KRA PIN, ID or passport number, company registration number, practice area, case priority, confidentiality agreement signed) are listed in [Custom fields](../reference/custom-fields.md).

## Related pages

- [Matter lifecycle](matter-lifecycle.md)
- [Billing and invoicing](billing-and-invoicing.md)
- [Service Request reference](../reference/service-request.md)
- [Consultation reference](../reference/consultation.md)
