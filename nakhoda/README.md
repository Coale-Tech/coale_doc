---
title: Nakhoda
order: 10
---

Nakhoda (app `nakhoda`, publisher CoaleTech) is an analytics app for Frappe and ERPNext. You ask a question in plain language, and an AI agent answers it from your own data, as you, under your own permissions. It also ships the intelligence dashboards, executive reports, forecasting and machine-learning views that earlier CoaleTech deployments ran as the "Coale Insights" fork of Frappe Insights. Nakhoda sits next to stock Frappe Insights: Insights stays installed and keeps its own screens at `/insights`, and Nakhoda adds a separate web app at `/nakhoda`.

The source is public at `https://github.com/Coale-Tech/nakhoda` and is licensed AGPL-3.0. The repository README describes the project as early: it is at the first phase of its build plan, so expect screens and settings to change.

## The idea

Most BI tools start from a blank warehouse and ask you to teach them what the columns mean. In a Frappe site the application already defines that: DocTypes, field labels, link fields, child tables and permissions. Nakhoda reads those definitions and gives them to the agent as its semantic layer, so you do not have to model your data before you can ask about it.

Three design choices follow from that.

| Choice | What it means for you |
|---|---|
| The agent emits operations, not SQL. | The model writes a pipeline from a closed list of operations. The app validates the pipeline before anything runs, and a pipeline outside the grammar is refused. See [Operations](#operations). |
| The agent runs as you. | A question runs in your session, through stock Insights' query engine. A table or column you may not read raises a permission error instead of returning an empty result, so a count never reads as a false zero. |
| Some things are refused for good. | The grammar has no operation that runs code in the web process, no 90-function expression language, and no drag-and-drop pipeline builder. The repository README lists these as standing refusals, not later work. |

### Operations

The grammar at HEAD of the repository has eleven operations: seven that compile to SQL (`source`, `join`, `filter`, `select`, `summarize`, `order_by`, `limit`) and four machine-learning operations (`forecast`, `detect_anomalies`, `segment`, `score`). A pipeline is SQL operations, then optionally one machine-learning operation as the last step. The repository README states that all 40 questions in its benchmark need only the seven SQL operations.

> **Note:** The repository README and the engine source disagree on the count. The README says the grammar needs "7 operations"; `nakhoda/engine/operations.py` defines eleven, and its docstring explains that the last four were added later for the machine-learning dashboards. This page uses the code.

### What the benchmark shows

The repository ships a benchmark harness (`nakhoda/tests/semantic_bench/`). Its README reports the same 40 questions run against the same models with one variable changed:

| Schema given to the model | Questions answered correctly |
|---|---|
| Raw table definitions (DDL) | 78.3% |
| Schema derived from DocType metadata | 95.8% |

That is a gain of 17.5 points (McNemar exact test, p = 1.9e-05), and the README adds that a small model given the derived schema beat a frontier model given the raw one. These are the project's own results on its own question set. They are not a guarantee for your data.

## What you get

| Area | What it is |
|---|---|
| Ask | A chat page at `/nakhoda`. You type a question, the agent finds the right tables, runs a pipeline and returns a table with its assumptions. A saved, approved question (a verified query) answers without calling a model. |
| Intelligence dashboards | Domain dashboards (Sales, Customer, Financial, Tax, Procurement, Inventory, Risk, HR, Marketing, Manufacturing, ESG, Executive, Pricing, ML) carried over from the Coale Insights fork. |
| Executive reports | Generated summaries that can be emailed to the recipients you list in [Nakhoda Intelligence Settings](getting-started/intelligence-settings.md). |
| Semantic model | One curated record per DocType that improves how the agent understands your data. Optional: Ask works without it. |
| Settings | Two single DocTypes: [Nakhoda Settings](getting-started/settings.md) for limits, quota and the legacy AI provider fields, and [Nakhoda Intelligence Settings](getting-started/intelligence-settings.md) for the dashboards, finance parameters and the intelligence AI provider. |

> **Note:** The repository README says Ask shows the SQL it will run before it runs. At HEAD, the engine's `run_pipeline` returns `sql` as `None`, because stock Insights compiles the query internally, and ADR 0002 in the repository lists the SQL panel as not yet restored on Insights. What every Ask answer shows today is the operations the pipeline ran and a notice that your permissions may have narrowed the result.

## How a question is answered

1. You open **Ask** at `/nakhoda` and type a question.
2. If a submitted verified query matches the question's words (case, punctuation and spacing ignored), Nakhoda runs it as you. It uses no model, no session and no quota.
3. Otherwise Nakhoda starts the Frappe Flow agent `Nakhoda Analyst`. The agent has three tools: look for a verified query, find tables, and run a pipeline.
4. The pipeline is validated against the grammar, translated for stock Insights, and run as you with a row cap.
5. The answer returns with the table, the steps taken and a notice if your permissions may have removed rows.

The model that powers step 3 is a Frappe Flow Model, chosen in the Nakhoda settings dialog. See [First run](getting-started/first-run.md).

## Who uses it

| Role | Typical use |
|---|---|
| Nakhoda Admin | Runs the app: settings, the semantic model, templates, verified queries. |
| Nakhoda User | Works with the records Nakhoda stores for them: their own agent runs and thread turns, verified queries, read access to metrics and the semantic model. |
| Nakhoda Intelligence | Uses the dashboard AI chat and the intelligence records carried over from the fork. |
| Flow User | A Frappe Flow role. Required to use Ask. |
| System Manager | Installs and configures everything. |

The full matrix is in [Roles and permissions](getting-started/roles-and-permissions.md).

## Module map

| Section | Use it to |
|---|---|
| [Getting started](getting-started/README.md) | Check requirements, install, configure the settings and give people access. |
| [Workflows](workflows/README.md) | Follow a task from start to finish. |
| [Reference](reference/README.md) | Look up every field of every record. |
| [Reports](reports/README.md) | Understand the dashboards and reports. |
| [Administration](administration/README.md) | Run the scheduled jobs, providers and day-to-day operation. |
| [Developer](developer/README.md) | Extend the app or work on its code. |

## Requirements at a glance

Nakhoda needs Frappe 16.60 or newer and stock Frappe Insights 3.50 or newer in the 3.x line. It refuses to install otherwise. See [Requirements](getting-started/requirements.md) for the full list.
