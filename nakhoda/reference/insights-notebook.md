---
title: Insights Notebook
order: 210
---

An **Insights Notebook** is a titled record with a single field, the title. The DocType came from the earlier Coale Insights fork; its name and field are kept so existing notebooks survive the move, and only its module changed to Nakhoda.

It is not the same as **Nakhoda Notebook Run**, which logs executions of notebook cells. This DocType holds no cells and no results, and no Nakhoda code links to it.

> **Unverified:** what the fork used these records for. The controller and the DocType carry no description, and the Nakhoda app does not use them. The project's specification lists "merge with Nakhoda Notebook Run, or keep both" as an open question and moves the DocType as is.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | The notebook's name. Title field of the record, shown in the list and in links. |

## Naming and type

- DocType: `Insights Notebook`, module Nakhoda, standard.
- Naming: by expression `NB-{####}` (for example `NB-0001`). The DocType allows renaming, which is how a notebook can carry a readable name such as `Uncategorized`.
- Track changes: no. The list is sorted by last modified, newest first.
- Linked DocTypes: none.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |
| Insights User | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`on_trash` blocks deleting the notebook whose name is `Uncategorized`, with the message **Cannot delete the default notebook**. Any other notebook can be deleted.

The app does not create an `Uncategorized` notebook. Nakhoda ships no fixture for it (its `fixtures` folder holds only a role record), so the guard protects a record that exists only on a site that already had it from the fork, or that someone created and renamed by hand.

## Who creates the records

Nothing in the Nakhoda app creates or reads this DocType. Records are created from the Desk list by the roles above.

## Related pages

- [Reference overview](README.md)
