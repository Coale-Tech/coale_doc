---
title: Legislative Draft
order: 10
---

A Legislative Draft holds the text of a bill, act, amendment or regulation the firm is drafting or tracking, together with its status and an amendment history. Each change to the full text adds a history row with the previous wording.

![A Legislative Draft in Desk](../images/legislative-draft-01-form.png)

![The Legislative Draft list in Desk](../images/legislative-draft-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Draft Type | `draft_type` | Select | Yes | Bill, Act, Amendment or Regulation. Required. Options: `Bill`, `Act`, `Amendment`, `Regulation`. |
| Jurisdiction | `jurisdiction` | Data |  | For example National or County. |
| Status | `status` | Select |  | Drafting, Internal Review, External Review, Tabled, Enacted or Withdrawn. Set by hand. Options: `Drafting`, `Internal Review`, `External Review`, `Tabled`, `Enacted`, `Withdrawn`. Default: `Drafting`. |
| Sponsor | `sponsor` | Data |  | External sponsor, such as a member or committee. |
| Practice Area | `practice_area` | Link |  | Practice area of the draft. |
| Title | `title` | Data | Yes | Title of the draft. Required. |
| Summary | `summary` | Text Editor |  | Short description. |
| Full Text | `full_text` | Text Editor |  | The current draft text. Changing it adds an amendment history row. |
| Current Version | `current_version` | Int |  | Starts at 1 and goes up by one each time the full text changes. Read-only. Default: `1`. |
| Amendment History | `amendment_history` | Table |  | Prior versions of the text; see Child table: Legislative Draft Version below. Read-only. |

### Child table: Legislative Draft Version

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Draft | `draft` | Link |  | Back-reference to the draft. |
| Version Number | `version_number` | Int | Yes | Version number recorded with the row. Required. |
| Amendment Summary | `amendment_summary` | Text |  | Why the row was added. Automatic rows say `Auto-snapshot before save (full_text changed)`. |
| Created By | `created_by` | Data |  | User who saved the draft. Read-only. |
| Created On | `version_created_on` | Datetime |  | When the row was added. Read-only. |
| Content Snapshot | `content_snapshot` | Long Text |  | The text of the draft before the change. Read-only. |

## Naming and type

- DocType: `Legislative Draft` (module Legal Advisory); child DocType `Legislative Draft Version`.
- Naming: series `LD-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

## Controller behaviour

- **Before save, when `full_text` has changed:** `current_version` goes up by one and an **Amendment History** row is added with that number and the **previous** text.
- `create_legislative_draft_version(name, amendment_summary)` adds a history row by hand, even if the text has not changed.

## Related pages

- [Legal advisory](../workflows/legal-advisory.md)
- [Legal Opinion](legal-opinion.md), which can cross-reference a draft
