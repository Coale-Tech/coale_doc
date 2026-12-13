---
title: Asking a question
order: 10
---

**Ask** is the first item in the sidebar of the Nakhoda app (route `/`, group **Workbench**). You type a business question in plain language and receive a table or chart, plus a receipt that says how the answer was produced. Ask reads your data as you, so it never shows rows your Frappe permissions hide.

## Before you start

| Requirement | Why |
|---|---|
| The `Flow User` role | Ask creates a Flow session in your name. Without the role you see "Ask needs the Flow User role. Ask your administrator to add it." |
| An enabled `Flow Model` | The Flow agent `nakhoda/Nakhoda Analyst` is only created when a model exists. See [AI model and quotas](ai-model-and-quotas.md). |
| Quota left in the current window | Each model-generated answer consumes one request. See below. |

A question that matches a [verified query](verified-queries.md) needs none of these three: it uses no model, no session and no quota, and works with AI switched off.

## Ask a question

1. Open `/nakhoda`. The empty state reads "Ask a question".
2. Click the box that reads "Ask about Finance & Sales..." and type the question.
3. Press **Enter** or click **Ask**. Enter is ignored while an answer is pending or when the box is blank. While waiting, the button reads "Asking...".
4. Read the answer. A table shows at most 100 rows (`PREVIEW_ROWS`). A chart, when one fits, replaces the table; the two are never shown together.
5. To refine the answer, type a follow-up in the same box. Follow-ups reuse the same Flow session, so the model sees the earlier turns.

Two badges sit beside the box: **Your permissions** (rows are filtered as you) and **Dry-run first** (the pipeline is validated before it runs).

## What the system does

`nakhoda.api.agent.ask` (a POST) calls `nakhoda.ai.ask.start`, which works through these steps in order and stops at the first that applies:

1. An empty question returns "Ask a question."
2. **Verified match.** The question is normalised (case, punctuation and whitespace removed) and compared for exact equality with the `question` of each submitted `Nakhoda Verified Query`. A match is run immediately and returned. Matching is not semantic; there are no embeddings.
3. If the Flow agent `nakhoda/Nakhoda Analyst` is not enabled: "AI is not set up. Add a model under Flow settings, then run migrate."
4. If the quota is used up: "The AI question limit for this period is used up."
5. A Flow session is created. A `frappe.PermissionError` here produces the `Flow User` message above.
6. The Flow run starts and one request is counted against the quota.

The browser then polls `nakhoda.api.agent.get_answer` every 2 seconds for up to 5 minutes. If nothing arrives: "The answer is taking too long. Flow still holds it."

Inside the run, the **Nakhoda Analyst** agent can call three tools, at most 12 iterations:

| Tool | Use |
|---|---|
| `find_verified_query` | Looked up first, every time |
| `find_tables` | Retrieves up to 8 relevant documents from the semantic model, within a 7,843-token budget |
| `run_pipeline` | Executes a pipeline in the operation grammar (see [Query engine and warehouse](query-engine-and-warehouse.md)) |

The agent may retry a failed pipeline up to three times, must state its assumptions, may not invent data, and cannot change anything. The model sees at most 50 result rows; your screen gets up to 100.

When the run completes, Nakhoda re-runs the last successful `run_pipeline` call as you with a 100-row cap, applies a chart if the shape suits one, and returns the result.

## Reading the answer

| Element | Meaning |
|---|---|
| Badge **Verified** or **Generated** | **Verified** came from a verified query; **Generated** came from the model |
| Title "Matched verified query" or the model name | Where the answer came from |
| Receipt | For generated answers: the model, the operation count and the time. For verified answers: "Verified query", the row count and the time |
| Metric line | `row_count`, column count, elapsed milliseconds and "truncated" when rows were cut |
| **Inspect N steps** | Opens the inspector listing the operations that ran. Shown for generated answers only |
| "Results are narrowed by your permissions." | Rows were removed because of your document, company or user permissions. It does not say how many |

The inspector has an **Edit & re-run** control. It is not connected: it does nothing to the answer.

> **Unverified:** The code contains components for structured assumptions and ambiguity prompts, but the live Ask path never fills them. Assumptions the model states appear only as text in its reply.

Conversations are held in the browser's memory for the open page. Reloading the page starts a new thread; the Flow session itself remains in Flow.

## Verify

- Ask a question you can answer from a list view, for example the count of submitted Sales Invoices this month, and compare.
- Open **Inspect N steps** and check that the first operation is a `source` on the table you expect.
- As a user with a narrower permission set, ask the same question and confirm the permission notice appears and the figure is smaller.

## Errors and fixes

| Message | Cause and fix |
|---|---|
| Ask needs the Flow User role. Ask your administrator to add it. | Add the `Flow User` role to the user |
| AI is not set up. Add a model under Flow settings, then run migrate. | No enabled `Flow Model`. Add one, then run `bench migrate` so the agent is synced |
| The AI question limit for this period is used up. | The quota window is exhausted. Raise `daily_ai_quota` or wait for the reset. See [AI model and quotas](ai-model-and-quotas.md) |
| The answer is taking too long. Flow still holds it. | Polling stopped after 5 minutes. The run may still finish in Flow |
| The answer did not finish ({0}). | The Flow run ended without a result; `{0}` is the run status |
| That answer does not exist. | The run id is unknown, for example after a Flow clean-up |
| Invalid pipeline | The grammar refused the pipeline (the grammar is closed: eleven operations, no `sql` or `code` operation). The error title is "Invalid pipeline" |
| Not permitted (from Insights) | The pipeline reads a table you may not read. Ask an administrator for read access to that document |

## Not part of the live Ask path

The older `nakhoda.api.agent.converse` endpoint and the `agent/manager.py` code behind it still exist. They are used by no screen in the app. Their errors ("AI is turned off (Nakhoda Settings, AI Provider tab).") refer to an AI Provider tab that the current **Settings** dialog does not have. Use **Ask**.
