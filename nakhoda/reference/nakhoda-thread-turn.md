---
title: Nakhoda Thread Turn
order: 40
---

A **Nakhoda Thread Turn** records one prompt to the multi-step "converse" agent and everything it did in reply: the reasoning and data steps, the written report, any dashboard patch it proposed, and how the turn ended. A turn can ask the data engine several questions (each one a [Nakhoda Agent Run](nakhoda-agent-run.md)), write a markdown report from the results, and propose changes to a dashboard. The turn never applies a dashboard change itself; the person does that afterwards, which creates a [Nakhoda Dashboard Version](nakhoda-dashboard-version.md).

Rows are written by `agent/thread.py:_record` with permissions bypassed. You do not create them by hand: the DocType is `in_create` and every field is read-only.

## Fields

All fields are read-only.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| User | `user` | Link (User) | Yes | Who asked. |
| Space | `space` | Link (Nakhoda Space) | No | The space the turn ran in. |
| Dashboard | `dashboard` | Link (Nakhoda Intelligence Template) | No | The dashboard the prompt was asked from; its tables and `skill` text shape the answer. |
| Question | `question` | Small Text | Yes | The prompt as typed. |
| Steps | `steps` | Code (JSON) | No | The loop's steps in order. |
| Step Count | `step_count` | Int | No | Number of steps taken. |
| Report | `report` | Long Text | No | The written answer, in markdown. It may embed `chart://<agent run>` references; these are resolved when the turn is read by re-running the stored pipeline, so the chart always shows current data. |
| Patch Ops | `patch_ops` | Code (JSON) | No | The dashboard changes proposed: a list of `add_chart`, `set_filter` or `remove_item` operations. |
| Patch Diff | `patch_diff` | Code (JSON) | No | What those operations would change, computed against the dashboard as it was. |
| Applied Version | `applied_version` | Link (Nakhoda Dashboard Version) | No | Set when the person applies the patch; cleared if that version is reverted. |
| Status | `status` | Select | No | `ok`, `error` or `budget`. Default `ok`. `budget` means the agent ran out of steps. |
| Error | `error` | Small Text | No | The reason, when `status` is not `ok`. |
| Execution Time | `execution_time` | Float | No | Seconds for the whole turn. |

Layout: **Loop** (steps), **Output** (report, patch) and **Outcome** (applied version, status, error, time) sections.

## Naming and type

- DocType: `Nakhoda Thread Turn` (module Nakhoda), standard, not submittable. No `autoname`, so Frappe's default (a hash) applies.
- Linked DocTypes: `User`, `Nakhoda Space`, `Nakhoda Intelligence Template`, `Nakhoda Dashboard Version`. [Nakhoda Agent Run](nakhoda-agent-run.md) points back to it through `thread_turn`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Own rows only |  | Yes (own) |  |  |

Admin roles also have email, export, print, report and share. Nakhoda User has read, create, email, print and report with the **if owner** condition. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller has no validation of its own. The loop (`agent/thread.py:converse`) behaves as follows.

- **Budget.** At most 6 steps in all (`MAX_STEPS`), of which at most 3 may be data questions (`MAX_DATA_STEPS`). When the budget is used up, the turn is stored with status `budget` and `error` `no answer within 6 steps`.
- **Never raises for a model mistake.** The turn is stored with status `error` and the reason. The reasons it can store:

| `error` | When |
|---|---|
| `empty question` | The prompt is blank. |
| `AI is turned off (Nakhoda Settings, AI Provider tab).` | `enable_ai` is off. |
| `The AI request quota for this period is used up (Nakhoda Settings, AI Provider tab).` | Quota used up. |
| `No AI model is configured (Nakhoda Settings, AI Provider tab).` | No model for any tier. |
| `rate limited repeatedly: {detail}` | Repeated rate-limit responses. |
| `every model was unavailable: {models}` | Every candidate model failed. |
| `the model produced no action` (or the stated reason) | The model's reply could not be used after one repair attempt. |
| The raised text | The dashboard or semantic index could not be loaded. |

  A permission failure on the dashboard is raised to the caller rather than stored.
- **Quota.** The loop's own reasoning steps and its data questions both consume request quota; the exact count per turn is not documented here. See [Nakhoda Settings](nakhoda-settings.md).
- **Dashboard access.** `api.agent.converse(question, dashboard, space)` checks that the user may read the dashboard before starting. `api.agent.get_thread_turn(name)` requires read permission on the turn.
- **After the insert**, the loop sets `thread_turn` on every Agent Run it caused.
- **Applying a patch.** `api.dashboards.apply_dashboard_patch(dashboard_name, ops, thread_turn)` sets `applied_version` on the turn; `revert_dashboard_patch` clears it on every turn that pointed at the reverted version.

## Related pages

[Nakhoda Agent Run](nakhoda-agent-run.md), [Nakhoda Dashboard Version](nakhoda-dashboard-version.md), [Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Nakhoda Space](nakhoda-space.md), [Nakhoda Settings](nakhoda-settings.md), [Reference](README.md).
