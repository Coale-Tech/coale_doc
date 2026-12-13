---
title: Architecture
order: 10
---

Nakhoda is a Frappe app that sits on top of stock Frappe Insights and Frappe Flow. It adds a closed query grammar that a language model emits instead of SQL, a semantic layer that tells the model what the site's tables mean, and a set of ported intelligence dashboards. This page is the map; the other developer pages go deep on one part each.

## Dependencies

| Dependency | Version | Role |
|---|---|---|
| Frappe | 16.60 or newer (`before_install` throws below) | Framework. Flow, the agent runtime, ships with it. |
| Frappe Insights | 3.50 or newer, below 4 (`before_install` throws outside the range) | The query executor. Nakhoda translates its grammar into Insights' query format and runs it. |
| `required_apps` in `hooks.py` | `frappe`, `insights` | |

Nakhoda copies no Insights source (ADR 0001, decision D1). Outside `insights_bridge.py`, no module under `nakhoda/` imports `insights.*`; that is a floor in `CONSTRAINTS.md`.

## Package layout

| Path | Purpose |
|---|---|
| `nakhoda/engine/` | The grammar: `operations.py` (pipeline validation), `expression.py` (expression validation), `run.py` (production entry point), `ml.py` (the ML operations), `dashboard.py` (dashboard patch grammar), plus retained ibis code (`pipeline.py`, `permissions.py`, `cache.py`) and the notebook runner. |
| `nakhoda/insights_bridge.py` | The only file that imports `insights.*`. Translates a validated pipeline into a stock **Insights Query v3** and runs it as the session user. |
| `nakhoda/semantic/` | The semantic layer: `profile.py` (empty-column scan), `curation.py`, `model.py`, `retrieval.py`. |
| `nakhoda/ai/` | The Flow-based AI: `ask.py` (Ask), `analyst.py` (tools), `domains.py` (one agent per dashboard), `executive.py` (reports and triggers). |
| `nakhoda/agent/` | The older provider stack: `manager.py`, `tiers.py`, `router.py`, `providers.py`, `quota.py`, `thread.py`, `plugins.py`, `verified.py`, and the subscription auth modules. |
| `nakhoda/intelligence/` | The ported dashboards, their agents, the ML engine, the DuckDB warehouse, and their own `permissions.py`. |
| `nakhoda/api/` | Whitelisted endpoints. See the [catalogue](../administration/api-reference.md). |
| `nakhoda/connectors/` | Retained ibis backends. See [Adding a connector](adding-a-connector.md). |
| `nakhoda/nakhoda/doctype/` | DocTypes. |
| `nakhoda/intelligence_templates/` | Shipped dashboard templates. |
| `skills/` | Domain-agent playbooks (`SKILL.md`). |
| `frontend/` | The Vue 3 single-page app, served at `/nakhoda`. |
| `nakhoda/bench/`, `nakhoda/tests/` | The benchmark harness and the test suite. |

## The two request paths

### Primary path: pipeline through stock Insights

This is what Ask, verified queries and dashboards-from-templates run.

```
operations (JSON)
  -> engine.operations.validate_pipeline      closed grammar, no database
  -> engine.operations.split_pipeline         SQL prefix + optional ML tail
  -> insights_bridge.translate                to an Insights Query v3 document
  -> insights_bridge.run                      as the session user, cache=False
  -> engine.ml.apply                          only if the pipeline ends in an ML operation
```

`engine/run.py: run_pipeline` is the single function that does this. A grammar refusal becomes `frappe.ValidationError` with title **Invalid pipeline**. The result is a dict with `columns`, `rows`, `row_count`, `truncated`, `execution_time`, `sql` (always `None` here), `ml_operation` and `notice`.

Permissions on this path are stock Insights': the query is built and run as the signed-in user, and Insights' `NotPermitted` is passed up to the caller after `forget_refusal`; the bridge never returns an empty frame in its place (ADR 0001, D5). See [Permission model implementation](permissions-implementation.md).

### Retained path: ibis and connectors

`engine/pipeline.py`, `engine/permissions.py`, `engine/cache.py` and `connectors/*` compile a pipeline to one ibis expression and run it on a connector. No production module imports them. Only `nakhoda/bench/*` and `nakhoda/tests/*` do. They are kept as the benchmark's reference executor and as a second implementation of the grammar's semantics.

> The ADR 0001 and SPEC wording that "four execution paths use `permissions.policy_for`" is stale: in production nothing calls it.

## The two AI stacks

| | Flow stack | Provider stack |
|---|---|---|
| Entry | `api/agent.py: ask`, `get_answer` | `api/agent.py: converse`; `agent/manager.py: ask` |
| Model access | Frappe Flow models | `agent/providers.py` and **Nakhoda Settings** |
| Loop | The Flow agent calls tools (`find_tables`, `find_verified_query`, `run_pipeline`, `dashboard_snapshot`) | Fixed ladder of tiers; the thread loop has four closed actions: `ask_data`, `propose_patch`, `write_report`, `reply` |
| Record | **Flow Run** | **Nakhoda Agent Run**, **Nakhoda Thread Turn** |
| Status | Current (ADR 0002) | Still present and whitelisted |

ADR 0002 says Flow replaced the chat stack. The code still contains the older stack, its endpoints (`api/agent.py: converse`, `api/ai.py`, `api/ai_settings.py`), and its settings, so both are documented here and in the [administration section](../administration/ai-providers-and-models.md).

Separately, the **intelligence** AI (`intelligence/ai/*`) is a third, older layer used by the ported dashboards. It has its own provider classes (`provider_factory.py`, one client per provider), its own quota and its own settings document.

## Ask end to end

1. `api.agent.ask(question, session)` calls `ai.ask.start`. A match in **Nakhoda Verified Query** answers at once, with no model and no quota.
2. Otherwise it checks that a Flow model exists, the user has the `Flow User` role, and the quota is available, creates a Flow session for the agent `nakhoda/Nakhoda Analyst`, starts a run, and consumes quota.
3. The analyst agent calls `find_tables`, may call `find_verified_query`, then `run_pipeline(operations, data_source, assumptions)`. These tools run read-only as the session user.
4. `api.agent.get_answer(session, run)` returns `{"status": "running"}` until the run ends. On success it re-runs the last successful `run_pipeline` call to return up to `RESULT_ROWS = 100` rows. The model itself saw `MODEL_ROWS = 50`.

## Domain agents

One Flow agent per dashboard type, named `nakhoda/<Type> Intelligence`, built from the persona in `intelligence/agents/`. Read-only. See [Adding a domain agent](adding-a-domain-agent.md).

## The intelligence layer

A port of the previous Coale Insights fork's backend. Its endpoints sit under `nakhoda.api.intelligence.*`, are guarded by `intelligence/permissions.py` (a separate model from the engine's), and compute payloads in background jobs (see [Caching](../administration/caching.md)). Its aggregates are compiled with ibis through `intelligence/ibis_source.py` and run inside the database (MariaDB, or the DuckDB copy), so no large result is crunched in Python; the module's own docstring records that crunching in a forked RQ worker segfaulted. This is separate from `connectors/`. Its tables can be read from a DuckDB copy (see [Warehouse and DuckDB](../administration/warehouse-and-duckdb.md)). Some endpoints (ESG, three `general.*` ones) are placeholders returning `not_implemented`.

## Data model

Fifteen native DocTypes in `nakhoda/nakhoda/doctype/` (settings, semantic model and fields, metrics, verified queries, agent runs, thread turns, spaces, dashboard versions, MCP servers, notebook runs, intelligence templates) plus the DocTypes moved in from the previous fork (`ai_*`, `dashboard_*`, `executive_report`, `insights_*`, `search_*`). See the [reference section](../reference/README.md).
