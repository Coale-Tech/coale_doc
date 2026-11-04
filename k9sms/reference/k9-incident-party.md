---
title: K9 Incident Party
order: 120
---

Child table of [K9 Incident Report](k9-incident-report.md): people and organisations involved.

**Module:** K9 Operations. **Kind:** child table.

![K9 Incident Party parties](../images/k9-incident-report-03-parties.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Type** | `party_type` | Select | v |  | `Suspect`, `Victim`, `Witness`, `Officer`, `Other` | List view. |
| **Name** | `name` | Data |  |  |  | List view. |
| **Contact Info** | `contact_info` | Data |  |  |  |  |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Incident Report](k9-incident-report.md).

## Behaviour

- No controller logic. The report's form script reacts to the `party_type` field of a row.

## Related pages

- [K9 Incident Report](k9-incident-report.md)
- [Reference index](README.md)
