---
title: External Counsel
order: 10
---

An External Counsel record is a law firm outside CoaleTech Advocates that the firm instructs on a matter, for example as local counsel in another town. It holds the firm's contact details and optionally the portal login its lawyer uses. Work done by the firm is tracked through [External Counsel Engagement](external-counsel-engagement.md) and [External Counsel Invoice](external-counsel-invoice.md).

![An External Counsel record in Desk](../images/external-counsel-01-form.png)

![The External Counsel list in Desk](../images/external-counsel-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Firm Name | `firm_name` | Data | Yes | Name of the firm; it is also the record name, so it must be unique. Required. Unique. |
| Status | `status` | Select | Yes | Active or Inactive. A new record becomes Active when saved without a value. Options: `Active`, `Inactive`. Default: `Active`. |
| Contact Person | `contact_person` | Data |  | Named contact at the firm. |
| Contact Email | `contact_email` | Data |  | Contact email address. |
| Portal Login User | `contact_user` | Link |  | Optional portal **User** account for the firm. The portal permission code matches this user to the firm. A user who holds a staff role is refused. |
| Practice Areas | `practice_areas` | Small Text |  | Comma-separated practice areas, for information. |
| Notes | `notes` | Small Text |  | Internal notes. |

## Naming and type

- DocType: `External Counsel` (module Client Portal).
- Naming: by field `firm_name`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Controller behaviour

- **Before insert:** an empty **Status** is set to Active.
- **On validate:** if **Portal Login User** holds any of the roles System Manager, Legal Admin, Lawyer or Legal Assistant, the save stops with `External Counsel portal user {0} holds an internal Sheria staff role — create a separate portal-only user for the firm instead`. Create a separate user with no staff role.
- Portal users who are the contact user of a firm can only see engagements and invoices covered by a live [External Counsel Portal Grant](external-counsel-portal-grant.md).

## Related pages

- [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md)
- [External Counsel Engagement](external-counsel-engagement.md)
- [External Counsel Invoice](external-counsel-invoice.md)
- [External Counsel Portal Grant](external-counsel-portal-grant.md)
