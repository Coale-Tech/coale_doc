---
title: K9 Incident Witness
order: 140
---

Child table of [K9 Incident Report](k9-incident-report.md): witnesses and their statements.

**Module:** K9 Operations. **Kind:** child table.

![K9 Incident Witness witnesses](../images/k9-incident-report-05-witnesses.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Name** | `witness_name` | Data | v |  |  | List view. |
| **Phone** | `contact_phone` | Data |  |  |  | List view. |
| **Email** | `contact_email` | Data |  |  |  |  |
| **Relationship** | `relationship` | Data |  |  |  |  |
| **Statement Obtained** | `statement_obtained` | Check |  | 0 |  | List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Incident Report](k9-incident-report.md).

## Behaviour

- No controller logic.

## Related pages

- [K9 Incident Report](k9-incident-report.md)
- [Reference index](README.md)
