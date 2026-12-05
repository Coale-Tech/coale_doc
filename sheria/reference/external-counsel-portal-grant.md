---
title: External Counsel Portal Grant
order: 40
---

An External Counsel Portal Grant lets one portal user at an outside firm see the firm's engagements and invoices, and sets how far that access goes. Without a live grant a firm's portal user sees nothing.

![An External Counsel Portal Grant in Desk](../images/external-counsel-portal-grant-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| External Counsel | `external_counsel` | Link | Yes | The firm. Required. |
| Portal User | `contact_user` | Link |  | The firm's portal **User**. Must be the same user as **Portal Login User** on the firm's External Counsel record, and must not hold a staff role. |
| Engagement (optional) | `engagement` | Link |  | Optional. When set, the grant covers only this engagement. |
| Legal Case (optional) | `legal_case` | Link |  | Optional. When set, the grant is scoped to this case. |
| Access Level | `access_level` | Select | Yes | View Only, View and Comment, or Full Collaboration. Comments need View and Comment or Full Collaboration; writes from the portal need Full Collaboration. Options: `View Only`, `View and Comment`, `Full Collaboration`. Default: `View Only`. |
| Granted By | `granted_by` | Link |  | The user who created the grant; filled on insert. Read-only. |
| Granted On | `granted_on` | Datetime |  | When the grant was created; filled on insert. Read-only. |
| Revoked On | `revoked_on` | Datetime |  | Date and time the grant was revoked. A grant with this set is no longer live. Read-only. |
| Expiry Date | `expiry_date` | Date |  | Last day the grant is live. After it the grant no longer applies. |
| Notes | `notes` | Small Text |  | Why the grant was given. |

## Naming and type

- DocType: `External Counsel Portal Grant` (module Client Portal).
- Naming: series `ECPG-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

## Controller behaviour

- **On insert:** **Granted By** and **Granted On** are filled.
- **On validate:** a **Portal User** with a staff role (System Manager, Legal Admin, Lawyer or Legal Assistant) stops the save: `External Counsel Portal Grant can only be issued to external portal users, not staff`.
- **On validate:** if the firm has a **Portal Login User** and it differs from the grant's user: `Portal user {0} does not match External Counsel {1}'s contact_user ({2}) — update the counsel record or the grant first`.
- A grant is live when **Revoked On** is empty and **Expiry Date** is empty or in the future.

## Related pages

- [External Counsel](external-counsel.md)
- [External Counsel Engagement](external-counsel-engagement.md)
- [Portal Access Grant](portal-access-grant.md), the equivalent for clients
- [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md)
