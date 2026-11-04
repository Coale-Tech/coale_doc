---
title: K9 Incident Injury
order: 110
---

Child table of [K9 Incident Report](k9-incident-report.md): injuries to people or K9s.

**Module:** K9 Operations. **Kind:** child table.

![K9 Incident Injury injuries](../images/k9-incident-report-04-injuries.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Injured Party** | `injured_party` | Select | v |  | `Suspect`, `Handler`, `K9`, `Public`, `Other` | List view. |
| **Injury Type** | `injury_type` | Data | v |  |  | List view. |
| **Body Location** | `body_location` | Data |  |  |  | List view. |
| **Severity** | `severity` | Select |  |  | `Minor`, `Moderate`, `Serious`, `Critical` | List view. |
| **Treatment** | `treatment_provided` | Small Text |  |  |  |  |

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
