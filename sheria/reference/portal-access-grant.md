---
title: Portal Access Grant
order: 10
---

A Portal Access Grant gives a client's portal user permission to see their cases and requests in the client portal, and sets how far that access goes. It ties a portal **User** to a **Customer**, optionally narrows the access to a single case, and can expire.

![A Portal Access Grant in Desk](../images/portal-access-grant-01-form.png)

![The Portal Access Grant list in Desk](../images/portal-access-grant-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Customer | `customer` | Link | Yes | The client the user represents. Required. |
| Portal User | `contact_user` | Link | Yes | The portal **User**. Required. Must not hold a staff role, and must be linked to a Contact that is linked to the same Customer. |
| Legal Case (optional) | `legal_case` | Link |  | Optional. When set, the access covers only this [Legal Case](legal-case.md). When empty it covers every case of the customer. |
| Access Level | `access_level` | Select | Yes | View Only (default), View and Comment, or Full Collaboration. Comments on service requests need View and Comment or Full Collaboration; uploading documents needs Full Collaboration. Options: `View Only`, `View and Comment`, `Full Collaboration`. Default: `View Only`. |
| Granted By | `granted_by` | Link |  | The user who created the grant; filled on insert. Read-only. |
| Granted On | `granted_on` | Datetime |  | When the grant was created; filled on insert. Read-only. |
| Revoked On | `revoked_on` | Datetime |  | A grant with this set is no longer live. Read-only. |
| Expiry Date | `expiry_date` | Date |  | Last day the grant is live; empty means no expiry. |
| Notes | `notes` | Small Text |  | Why the grant was given. |

## Naming and type

- DocType: `Portal Access Grant` (module Client Portal).
- Naming: series `PAG-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

## Controller behaviour

- **On insert:** **Granted By** and **Granted On** are filled.
- **On validate:**
  - A user with a staff role is refused: `Portal Access Grant can only be issued to external portal users, not staff`.
  - The user must have a Contact (`Portal user {0} has no linked Contact — cannot grant customer access`).
  - That Contact must link to the grant's Customer (`Portal user {0} is not linked to Customer {1} via a Contact — create the Contact Dynamic Link first`).
- A grant is live when **Revoked On** is empty and **Expiry Date** is empty or in the future.
- Portal users have read access only to [Legal Case](legal-case.md), [Service Request](service-request.md) and [Consultation](consultation.md) records covered by a live grant. Portal pages hide the AI review, risk assessment and internal notes of a case.
- The DocType is Desk only: the Sheria web app does not offer it.

## Related pages

- [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md)
- [External Counsel Portal Grant](external-counsel-portal-grant.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
