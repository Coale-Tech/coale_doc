---
title: Nakhoda Agent Run
order: 35
---

A **Nakhoda Agent Run** is the audit record of one question put to the data agent: who asked, which route answered it (a verified query or a model-generated pipeline), which model tier and model were used, whether the agent had to escalate or degrade, the pipeline that ran, and how it ended. It lets an administrator answer "why did it say that?" after the fact, and lets the app re-run the stored pipeline to redraw a chart.

Rows are written by the agent only (`agent/manager.py:_log`, with permissions bypassed). You do not create them by hand: the DocType is `in_create`, and every field is read-only.

**Which questions leave a run.** The only caller of `manager.ask()` is the multi-step converse loop (`agent/thread.py`, reached by `api.agent.converse`). The Ask box endpoint (`api.agent.ask`, `ai/ask.py`) runs on Frappe Flow and does **not** write Agent Run rows, so a question asked there leaves no Agent Run.

## Fields

All fields are read-only.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| User | `user` | Link (User) | Yes | Who asked. |
| Space | `space` | Link (Nakhoda Space) | No | The space the question was asked in, if any. |
| Question | `question` | Small Text | Yes | The question as typed. |
| Source | `source` | Select | No | `generated` or `verified`. Default `generated`. `verified` means a [verified query](nakhoda-verified-query.md) matched and no model was called. |
| Matched Verified Query | `matched_verified_query` | Link (Nakhoda Verified Query) | No | Set when `source` is `verified`. |
| Thread Turn | `thread_turn` | Link (Nakhoda Thread Turn) | No | The converse turn this run belonged to; set after the turn is stored. |
| Tier | `tier` | Select | No | Blank, `FAST`, `BALANCED` or `PREMIUM`. The model tier that produced the answer. |
| Tier Reason | `tier_reason` | Small Text | No | Why the router chose that starting tier (a structural reason, such as the number of tables the question needs). |
| Model | `model` | Data | No | The model id that answered. |
| Escalated | `escalated` | Check | No | Default `0`. Set when the first attempt failed validation and a higher rung was tried. |
| Escalation Reason | `escalation_reason` | Small Text | No | The validation failure that caused it. |
| Degraded | `degraded` | Check | No | Default `0`. Set when every model in a tier was unavailable and the agent fell back. |
| Degradation Reason | `degradation_reason` | Small Text | No | |
| Operations | `operations` | Code (JSON) | No | The pipeline that ran. [Re-running](#controller-behaviour) uses this. |
| Assumptions | `assumptions` | Code (JSON) | No | Set only on a model-generated answer: the assumptions the model stated, each marked `applied` (it proceeded on it) or `needs_you` (it wants confirmation). |
| SQL | `sql` | Code (SQL) | No | The statement produced for the pipeline. |
| Rows Returned | `row_count` | Int | No | |
| Execution Time (Seconds) | `execution_time` | Float | No | Precision 3. |
| Status | `status` | Select | No | `ok` or `error`. Default `ok`. |
| Error | `error` | Small Text | No | The reason, when `status` is `error`. |

Layout: the main section, **Routing** (`tier` through `degradation_reason`) and **Result** (`operations` through `error`).

## Naming and type

- DocType: `Nakhoda Agent Run` (module Nakhoda), standard, not submittable. No `autoname`, so Frappe's default (a hash) applies.
- `in_create` is set (no New button); change tracking is off; the list is sorted by creation, newest first.
- Linked DocTypes: `User`, `Nakhoda Space`, `Nakhoda Verified Query`, `Nakhoda Thread Turn`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Own rows only |  | Yes (own) |  |  |

Admin roles also have email, export, print, report and share. Nakhoda User has read, create, email, print and report with the **if owner** condition, so a user sees only their own questions. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller has no validation of its own. What writes and uses the record:

1. `manager.ask(question, space)` runs these steps in order. The text stored in `error` is shown in the second column.

| Step | Result stored |
|---|---|
| Empty question | `empty question` |
| A verified query matches | A row with `source` `verified`, `matched_verified_query` and `operations`. Runs even when AI is off or the quota is used up. |
| AI switched off | `AI is turned off (Nakhoda Settings, AI Provider tab).` |
| Quota used up | `The AI request quota for this period is used up (Nakhoda Settings, AI Provider tab).` |
| Repeated rate limits | `rate limited repeatedly: {detail}` |
| No model for any tier | `No AI model is configured (Nakhoda Settings, AI Provider tab).` |
| Escalation also failed | The row stores only `{detail}`; the caller receives `The model could not produce a query this engine can run ({detail})`. |
| Semantic index cannot be built | `could not build the semantic index: {exc}` |

2. Tiers are tried `FAST`, `BALANCED`, `PREMIUM`; a validation failure moves to the next rung and sets `escalated`. See [Nakhoda Settings](nakhoda-settings.md) for how models map to tiers.
3. A successful generated answer consumes one unit of request quota.
4. After a converse turn is saved, the loop sets `thread_turn` on every run it caused.
5. `api/agent.py:run_chart` reads `operations` from a run to redraw a chart.

## Related pages

[Nakhoda Thread Turn](nakhoda-thread-turn.md), [Nakhoda Verified Query](nakhoda-verified-query.md), [Nakhoda Space](nakhoda-space.md), [Nakhoda Settings](nakhoda-settings.md), [Reference](README.md).
