---
title: Nakhoda Space
order: 20
---

A **Nakhoda Space** is a named scope for questions. It carries standing instructions for the model, a default data source, and the list of MCP servers registered against it. A question asked "in a space" (the `space` argument of the converse endpoint, `api/agent.py:converse`) is answered with that space's instructions in the prompt and against that space's data source. Spaces are the owner of [Nakhoda MCP Server](nakhoda-mcp-server.md) records and are recorded on every [Nakhoda Agent Run](nakhoda-agent-run.md) and [Nakhoda Thread Turn](nakhoda-thread-turn.md) they produce.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Unique. Also the record name. |
| Default Data Source | `default_source` | Link (Insights Data Source v3) | No | Where questions in this space run. When blank, the site default is used (`Site DB`). |
| Default Space | `is_default` | Check | No | Default `0`. Saving a space with this on clears it on every other space. |
| Disabled | `disabled` | Check | No | Default `0`. |
| Instructions | `instructions` | Small Text | No | Standing instructions put in front of the model for every question in this space, for example fiscal-year conventions or terms to prefer. At most 20 lines; see the validation below. Kept short so a space cannot crowd out the question and the data context. |

Layout: the first section holds `title`, `default_source`, `is_default` and `disabled`; **Instructions** is a section of its own.

> **Unverified:** I found no code that reads `is_default` or `disabled` other than the controller's own exclusivity rule. A disabled space is not refused when a question names it, and no code chooses the default space automatically. Treat both as labels until you confirm otherwise on a running site.

## Naming and type

- DocType: `Nakhoda Space` (module Nakhoda), standard, not submittable.
- Naming: `field:title`, so the name is the title. Rename is allowed.
- Title field: `title`.
- Linked DocTypes: `Insights Data Source v3`. Referenced by `Nakhoda MCP Server.space`, `Nakhoda Agent Run.space` and `Nakhoda Thread Turn.space`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Yes |  |  |  |  |

Admin roles also have email, export, print, report and share; Nakhoda User also has report. Asking a question in a space requires read permission on the space (`manager._resolve_source` calls `check_permission("read")`). See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- `validate` counts the non-blank lines in `instructions`. More than 20 stops the save with `Instructions must be 20 lines or fewer (got 25).` (the numbers are the limit and the actual count).
- `validate` with `is_default` on sets `is_default` to `0` on every other space.
- `resolve_source()` returns `default_source`, or `Site DB` when it is blank.
- The converse loop (`agent/thread.py`) loads `instructions` from the space and adds them to the prompt. `agent/plugins.py:enabled_servers(space)` filters MCP servers by space.

## Related pages

[Nakhoda MCP Server](nakhoda-mcp-server.md), [Nakhoda Agent Run](nakhoda-agent-run.md), [Nakhoda Thread Turn](nakhoda-thread-turn.md), [Nakhoda Settings](nakhoda-settings.md), [Reference](README.md).
