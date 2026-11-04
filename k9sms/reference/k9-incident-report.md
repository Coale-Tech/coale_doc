---
title: K9 Incident Report
order: 130
---

A submittable incident record (use of force, bite incident, K9 injury, K9 death and so on) with parties, injuries, witnesses and actions, driven by the `K9 Incident Report Workflow`.

**Module:** K9 Operations. **Kind:** submittable, tracks changes.

![K9 Incident Report list view](../images/k9-incident-report-01-list.png)

![K9 Incident Report form part1](../images/k9-incident-report-02-form-part1.png)

![K9 Incident Report form part2](../images/k9-incident-report-02-form-part2.png)

![K9 Incident Report parties](../images/k9-incident-report-03-parties.png)

![K9 Incident Report injuries](../images/k9-incident-report-04-injuries.png)

![K9 Incident Report witnesses](../images/k9-incident-report-05-witnesses.png)

![K9 Incident Report actions](../images/k9-incident-report-06-actions.png)

## Naming

Naming series (`naming_series` field), default `INC-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `INC-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Incident Date** | `incident_date` | Date | v | Today |  | List view. |
| **Incident Type** | `incident_type` | Select | v |  | `Use of Force`, `Bite Incident`, `K9 Injury`, `Handler Injury`, `Suspect Injury`, `Public Injury`, `Property Damage`, `Lost K9`, `K9 Death`, `Other` | List view, list filter. |
| **Location** | `location` | Data | v |  |  | List view. |
| **Incident Time** | `incident_time` | Time | v | now |  |  |
| **Handler** | `handler` | Link | v |  | -> Employee | List filter. |
| **Weather Conditions** | `weather_conditions` | Data |  |  |  |  |

### Incident Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Description** | `description` | Text | v |  |  |  |
| **Immediate Actions Taken** | `immediate_actions` | Text |  |  |  |  |

### Parties Involved

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Parties** | `parties` | Table |  |  | -> K9 Incident Party |  |

### Injuries

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Injuries** | `injuries` | Table |  |  | -> K9 Incident Injury |  |

### Witnesses

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Witnesses** | `witnesses` | Table |  |  | -> K9 Incident Witness |  |

### Follow-up Actions

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Actions** | `actions` | Table |  |  | -> K9 Incident Action |  |

### Additional Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Police Report Number** | `police_report_number` | Data |  |  |  |  |
| **Case Number** | `case_number` | Data |  |  |  |  |
| **Evidence Collected** | `evidence_collected` | Small Text |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  | v | v |  | v | v | v |
| K9 Legal | v | v | v |  | v | v |  | v | v | v |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- `Employee` (stock Frappe/ERPNext DocType): via `handler`
- [K9 Incident Party](k9-incident-party.md): via `parties (table)`
- [K9 Incident Injury](k9-incident-injury.md): via `injuries (table)`
- [K9 Incident Witness](k9-incident-witness.md): via `witnesses (table)`
- [K9 Incident Action](k9-incident-action.md): via `actions (table)`

## Behaviour

- `validate()` rejects an `incident_date` in the future.
- `on_submit()` sends notifications for the critical types `Use of Force`, `Bite Incident`, `K9 Injury` and `K9 Death`: it shares the document (read and write) with every user holding the role `K9 Unit Commander` or `K9 Legal` and emails them a summary (K9, type, date, location).
- The workflow (fixture `workflow.json`) has states Draft, Pending Commander Review, Pending Legal Review, Closed, Rejected; see [Workflows](../administration/workflows-and-fixtures.md).
- The **Court Pack Generator** report builds a printable summary of one K9 from the profile, deployments and incidents; see [K9 Court Pack Generator](../reports/k9-court-pack-generator.md).
- Form script: workflow indicator, critical-incident indicator, **Copy Summary** button, behaviour on party type and action status changes.

## Validations and messages

| Message | Raised when |
|---|---|
| Incident Date cannot be in the future | validate |

## Related pages

- [K9 Incident Party](k9-incident-party.md)
- [K9 Incident Injury](k9-incident-injury.md)
- [K9 Incident Witness](k9-incident-witness.md)
- [K9 Incident Action](k9-incident-action.md)
- [K9 Deployment](k9-deployment.md)
- [Incident reports and court pack workflow](../workflows/incident-reports-and-court-pack.md)
- [Reference index](README.md)
