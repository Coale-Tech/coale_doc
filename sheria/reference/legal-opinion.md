---
title: Legal Opinion
order: 20
---

A Legal Opinion is a written advice document kept with its history. Every time the opinion text changes, the previous text is stored as a [Legal Opinion Version](legal-opinion-version.md), so earlier wording can always be recovered. An opinion can point to related cases, contracts, legislative drafts and other opinions.

![A Legal Opinion in Desk](../images/legal-opinion-01-form.png)

![The Legal Opinion list in Desk](../images/legal-opinion-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Subject of the opinion. Required. |
| Status | `status` | Select |  | Draft, Under Review, Finalized or Superseded. Set by hand. Options: `Draft`, `Under Review`, `Finalized`, `Superseded`. Default: `Draft`. |
| Requested By | `requested_by` | Data |  | Free-text name of the person who asked for the opinion. |
| Practice Area | `practice_area` | Link |  | Practice area of the opinion. |
| Legal Case | `legal_case` | Link |  | Optional [Legal Case](legal-case.md) the opinion concerns. |
| Contract | `contract` | Link |  | Optional [Contract](contract.md) the opinion concerns. |
| Tags | `tags` | Small Text |  | Comma-separated tags; searched by `search_legal_opinions`. |
| Content | `content` | Text Editor |  | The current opinion text. Changing it creates a version. |
| Current Version | `current_version_number` | Int |  | Starts at 1 and goes up by one each time the content changes. Read-only. Default: `1`. |
| Cross References | `cross_references_table` | Table |  | Links to related records; see Child table: Legal Opinion Cross Reference below. |

### Child table: Legal Opinion Cross Reference

#### Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Reference Type | `reference_doctype` | Select | Yes | Kind of record: Legal Case, Contract, Legislative Draft or Legal Opinion. Required. Options: `Legal Case`, `Contract`, `Legislative Draft`, `Legal Opinion`. |
| Reference | `reference_name` | Dynamic Link | Yes | The record. Required. |
| Note | `note` | Small Text |  | Why the record is related. |

## Naming and type

- DocType: `Legal Opinion` (module Legal Advisory); child DocType `Legal Opinion Cross Reference`.
- Naming: series `OPN-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

## Controller behaviour

- **Before save, when `content` has changed:** `current_version_number` goes up by one and a Legal Opinion Version is inserted with that new number, the **previous** text in its snapshot, and the summary `Auto-snapshot before save (content changed)`. The current text always stays in **Content**.
- `create_legal_opinion_version(name, amendment_summary)` takes a snapshot by hand: it raises the number and stores the current text with your summary (`Manual version snapshot` if you give none).
- `search_legal_opinions(query, tags, practice_area)` searches the title, content and tags and returns up to 100 results.

## Related pages

- [Legal Opinion Version](legal-opinion-version.md)
- [Legal advisory](../workflows/legal-advisory.md)
- [Legislative Draft](legislative-draft.md)
- [Contract](contract.md)
