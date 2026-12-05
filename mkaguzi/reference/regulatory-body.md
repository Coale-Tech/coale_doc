---
title: Regulatory Body
order: 330
---

Regulatory Body is a master list of regulators and standards bodies, with a website and a description. Compliance officers maintain it so that Regulatory Framework Manager records can point at a regulator.

**Module:** Compliance. **Kind:** standard.

![Regulatory Body list view with a sample record](../images/regulatory-body-01-list.png)

![Regulatory Body form, Details tab with sample data](../images/regulatory-body-02-form.png)

## Naming

Named by the value of the `body_name` field.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Body Name** | `body_name` | Data | v |  |  | Unique name; becomes the record name. Unique. List view. |
| **Website** | `website` | Data |  |  | URL | URL option field. |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  |
| Audit Manager | v | v | v |  |  |  |  |
| Auditor | v |  |  |  |  |  |  |

## Behaviour

- Naming: the record is named by Body Name, which is required and unique.
- The controller has no logic. The install does not seed any Regulatory Body records.
- Compliance Requirement uses its own fixed option list (ISO, SOX, GDPR, PCI-DSS, COSO, NIST, IIA Standards, Other) for its Regulatory Body field and does not link to this DocType.

## Related pages

- [Reference index](README.md)
