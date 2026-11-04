---
title: Site Contact
order: 30
---

**Site Contact** is a child table on [Client Site](client-site.md) (field `site_contacts`) listing the client's people. It decides who receives incident e-mails and whose phone number the SOS SMS is sent to.

![Site Contacts grid on a Client Site (e-mails masked)](../images/site-contact-01-contacts-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Contact Name** | `contact_name` | Data | Yes | Full name of the contact. |
| **Email** | `email` | Data |  | E-mail address; validated as an e-mail (`options = Email`). Incident e-mails go to every row that has an address and **Receives Notifications** ticked. |
| **Phone** | `phone` | Data |  | Phone number. `_send_sos_sms` sends the SOS text to the phone of one row of the site (limit 1, no explicit order), and does nothing if that row has no phone. |
| **Role** | `role` | Data |  | Free-text role at the client, for example Facilities Manager. Informational. |
| **Receives Notifications** | `receives_notifications` | Check |  | Include this contact in automatic incident e-mails (see [Occurrence](occurrence.md)). Default: checked. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`) of [Client Site](client-site.md).

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller logic. Consumers:
- `Occurrence.notify_client_if_configured` builds the recipient list from rows with `receives_notifications` and `email`, sends an e-mail with subject `[<severity>] Occurrence at <site name>: <category>` and sets **Client Notified** on the occurrence.
- `api.mobile._send_sos_sms` reads `phone` and `email` of one Site Contact row (limit 1) when a guard raises an SOS.

## Related pages

- [Client Site](client-site.md)
- [Occurrence](occurrence.md)
- [Incidents and SLA notifications](../workflows/incidents-and-sla-notifications.md)
- [SOS panic alert](../workflows/sos-panic-alert.md)
