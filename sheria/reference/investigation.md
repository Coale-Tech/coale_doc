---
title: Investigation
order: 130
---

An **Investigation** tracks fact-finding on a [Legal Case](legal-case.md): who the suspects are and what evidence was collected. The workflow is in [Investigations and intellectual property](../workflows/investigations-and-ip.md).

![Investigation form](../images/investigations-and-ip-01-investigation.png)

Saving with *Closed On* earlier than *Opened On* stops with `Closed On cannot be before Opened On`. Legal Admin and System Manager see every investigation; other roles see only those on cases they are scoped to.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Legal Case | `legal_case` | Link | Yes | Links to `Legal Case`. |
| Lead Investigator | `lead_investigator` | Link |  | Links to `User`. |
| Status | `status` | Select |  | Options: `Open`, `Active`, `Closed`. Default: `Open`. |
| Opened On | `opened_on` | Date |  | Default: `Today`. |
| Closed On | `closed_on` | Date |  |  |
| Findings | `findings` | Text Editor |  |  |
| Suspects | `suspects_table` | Table |  | Links to `Case Suspect`. |
| Evidence | `evidence_table` | Table |  | Links to `Evidence Item`. |

## Naming and type

- DocType: `Investigation` (module Legal Practice), standard.
- Naming: `INV-.YYYY.-.#####`.
- Linked DocTypes: `Legal Case`, `User`, `Case Suspect`, `Evidence Item`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## Child table: Case Suspect

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Full Name | `full_name` | Data | Yes |  |
| ID Number | `id_number` | Data |  |  |
| Status | `status` | Select |  | Options: `Suspect`, `Accused`, `Charged`, `Acquitted`, `Convicted`. Default: `Suspect`. |
| Arrest Date | `arrest_date` | Date |  |  |
| Arrest Location | `arrest_location` | Data |  |  |
| Notes | `notes` | Small Text |  |  |

## Child table: Evidence Item

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Item Description | `item_description` | Data | Yes |  |
| Evidence Type | `evidence_type` | Select |  | Options: `Physical`, `Digital`, `Document`, `Testimony`. Default: `Physical`. |
| Collected Date | `collected_date` | Date |  | Default: `Today`. |
| Collected By | `collected_by` | Link |  | Links to `User`. |
| Storage Location | `storage_location` | Data |  |  |
| Status | `status` | Select |  | Options: `Collected`, `In Custody`, `Released`, `Destroyed`. Default: `Collected`. |
| Custody Log | `custody_log` | Small Text |  |  |
