---
title: Housekeeping Checklist Template
order: 140
---

A Housekeeping Checklist Template is a reusable list of cleaning steps for one kind of [Housekeeping Task](housekeeping-task.md). When a task is created, Hoteli copies the steps of the matching template onto the task as its **Cleaning Checklist**; housekeepers tick the steps as they work and mandatory steps must be ticked before the task can be completed. Templates are maintained by the Hotel Manager or a Housekeeping Supervisor. See [Housekeeping](../workflows/housekeeping.md) for how the checklist is used on a task.

![The Housekeeping Checklist Template list filtered to the sample templates](../images/housekeeping-checklist-template-02-list.png)

![The Housekeeping Checklist Template form for a Deep Cleaning room template with six steps](../images/housekeeping-checklist-template-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Template Name | `template_name` | Data | Yes | Unique. |
| Task Type | `task_type` | Select | Yes | Options: `Daily Cleaning`, `Checkout Cleaning`, `Deep Cleaning`, `Maintenance Cleaning`, `Special Request`, `Inspection`, `Restocking`, `Laundry Service`, `Public Area Cleaning`, `Maintenance Task`. |
| Location Type | `location_type` | Select | Yes | Options: `Room`, `Public Area`. Default `Room`. |
| Is Default | `is_default` | Check | No | Automatically applied to new tasks matching the same task_type + location_type. Default `0`. |
| Is Active | `is_active` | Check | No | Default `1`. |
| **Checklist Items** *(section break)* | | | | |
| Items | `items` | Table | Yes | Rows of **Housekeeping Checklist Template Item**. |

## Child table: Items (`items`, DocType Housekeeping Checklist Template Item)

Each row is one cleaning step. Steps are copied to the task in this order; `is_mandatory` steps block completion of the task until they are ticked, optional steps do not.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Checklist Item | `item_name` | Data | Yes |  |
| Sequence | `sequence` | Int | No |  |
| Mandatory | `is_mandatory` | Check | No | Default `0`. |
| Description | `description` | Small Text | No |  |

## Naming, structure and links

Module `Hoteli`. Naming: `field:template_name`. Track changes is on (version history). Default sort `modified` DESC.

`Housekeeping Checklist Template Item`: Module `Hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Track changes is on (version history). Default sort `modified` DESC.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping Supervisor | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes |  |  |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

- **One default per combination.** Only one template can be the default for a given `task_type` and `location_type`. Saving a second default throws `Another default template ({0}) already exists for {1} / {2}. Unset it before making this one the default.`
- **How a template is chosen.** When a new task is saved and no `checklist_template` is chosen on it, Hoteli looks for the default template (`is_default` on, `is_active` on) for the task's `task_type` and `location_type` and copies its rows into the task's checklist. If a `checklist_template` is chosen on the task, that template is used instead. Inactive templates are never picked automatically. If no template matches, the task simply has an empty checklist.
- **Copy, not link.** The checklist on the task is a copy. Changing the template later does not change tasks that already exist.
- **Completion rule.** On the task, completing it while a mandatory step is open throws `Cannot complete task — mandatory checklist items still open: {0}` (the open step names are listed). On the sample site this showed `Cannot complete task — mandatory checklist items still open: Change bed linen, Clean bathroom`.

Sample templates used in the screenshots: `DOCS Deep Clean Checklist` (Deep Cleaning, Room, default, four mandatory and two optional steps), `DOCS Lobby Checklist` (Public Area Cleaning, Public Area, default) and `DOCS Quick Turnover` (Checkout Cleaning, Room, not default).

## Related pages

- [Housekeeping Task](housekeeping-task.md)
- [Public Area](public-area.md)
- [Housekeeping Zone](housekeeping-zone.md)
- [Housekeeping](../workflows/housekeeping.md)
