---
title: Testing
order: 110
---

Nakhoda's tests come in three kinds: **no-site** tests that run on a bare Python interpreter, **site** tests that need a scratch Frappe site, and a **benchmark** that measures answer quality against a fixture database. This page lists each, the commands, and what CI runs. All of it is in `nakhoda/tests/` and `nakhoda/bench/`.

## Rules for running tests

- Run site tests only on a scratch site with `allow_tests` set to `1`. Never run them on a site that holds real data.
- Run bench commands from the bench root.
- Do not skip or delete a test without a stated reason; `CONSTRAINTS.md` forbids it.

## Commands

| Purpose | Command |
|---|---|
| One no-site test module | `python -m unittest nakhoda.tests.<module>` |
| Site tests for the app | `bench --site <scratch> run-tests --app nakhoda` |
| One site-test module | `bench --site <scratch> run-tests --app nakhoda --module nakhoda.tests.<module>` |
| Migration on a clean site | `bench --site <scratch> migrate` |
| Dependency consistency | `uv pip check` |
| Clean-room check | `NAKHODA_COPYLEFT_ROOTS=<path to stock upstream checkout> python -m unittest nakhoda.tests.test_clean_room` (CI first runs `python -m nakhoda.tests.clean_room`) |
| Python lint | `ruff check nakhoda/` and `ruff format --check nakhoda/` |
| Frontend | `yarn build` and `yarn test` in `frontend/` |

The clean-room tool caches its index under `~/.cache/nakhoda`; set `NAKHODA_CACHE` to move it.

`ruff` configuration (in `pyproject.toml`): line length 110, tab indentation, target Python 3.10, rules `F E W I UP B RUF`. `nakhoda/tests/semantic_bench` and `docs` are excluded. The ported code in `intelligence/**` and `api/intelligence/**` has relaxed per-file ignores and is excluded from format checking.

## Suite layout

| Group | Files (under `nakhoda/tests/`) | Needs a site? |
|---|---|---|
| Grammar and ML | `test_operations`, `test_engine`, `test_ml` | No (ML needs pandas, scikit-learn, statsmodels, scipy) |
| Bridge | `test_bridge_translate`, `test_bridge_contract`, `test_bridge_permissions` | Translate: no. Permissions: yes |
| Ask and agents | `test_ask_flow`, `test_analyst_flow`, `test_executive_flow`, `test_domain_agents`, `test_agent`, `test_agent_live` | Mostly no; `*_live` yes |
| Permissions and safety | `test_endpoint_guard`, `test_no_global_cache`, `test_no_raw_sql`, `test_restricted_reader`, `test_subscription_secrets` | Static halves no; row-visibility halves yes |
| Dashboards | `test_dashboard`, many `test_dashboard_*_repairs`, `test_budget_variance_*`, brief and reconciliation tests | Varies |
| Templates and install | `test_templates`, `test_install`, `test_notebook` | Varies |
| Placeholders | `test_esg_not_implemented` | No |
| Clean room | `test_clean_room`, `clean_room.py` | No |
| Parity | `parity/` (`capture_fork.py`, `parity_core.py`, `registry.py`, `test_intelligence_parity.py`, `frozen_clock.py`) | Yes. Compares the ported intelligence output with output frozen from the previous fork. |
| Support | `gold_pipelines.py` (the benchmark's reference pipelines), `restricted_fixture.py`, `restricted_reader_registry.py`, `source_scan.py`, `bench_baseline.jsonl` | n/a |
| Semantic benchmark | `semantic_bench/` | Fixture only |

### Tests that guard architecture

These fail the build when the rule they protect is broken:

| Test | Rule |
|---|---|
| `test_endpoint_guard.NoAllowGuest` | No whitelisted function allows guests. |
| `test_endpoint_guard.EveryEndpointHasAGuard` | Every whitelisted function under `nakhoda.api.intelligence` and `nakhoda.api.ai_settings` contains a permission guard. |
| `test_restricted_reader.PortedEndpoints` | Every ported read endpoint is classified in `restricted_reader_registry.py` (`ROW_SENSITIVE`, `ROW_INSENSITIVE` with a reason, or `NOT_READ_ENDPOINTS`), and a restricted user's answer must differ from Administrator's for the sensitive ones. Site test. |
| `test_no_global_cache` | No cache key in the intelligence code can be shared between users. |
| `test_no_raw_sql` | No `frappe.db.sql` in `nakhoda/`. |
| `test_clean_room` | No source file shingles against the AGPL/GPL corpora. |
| `test_domain_agents` | Every `skills/<name>/SKILL.md` is attached to an agent and its `name:` equals its folder. |
| `test_templates.NoLiveSurface` | No per-dashboard-type code outside the ported engine. |
| `test_esg_not_implemented` | The ESG endpoints return `not_implemented` and no figures. |
| `test_warm_endpoints` | Every endpoint the warm pass names resolves, so a rename cannot silently disable warming. |

> **Mismatch:** the ML-surface rule (no dedicated ML route, nav item, chart component or origin badge) is described by a comment in `ci.yml`, by `frontend/tests/ml-pipeline.spec.js` and by the build plan as `nakhoda.tests.test_no_ml_surface`. That source file is not in the tree (only a stale compiled `.pyc` remains), so the rule is not enforced by a Python test at this commit. The CI job `ml-operations` runs only `test_ml` and `test_operations`.

## The semantic benchmark

`nakhoda/tests/semantic_bench/` measures whether the semantic layer improves generated pipelines. It compares two contexts (`context_a.txt`, `context_b.txt`) over 40 questions and three model tiers.

```
python -m nakhoda.tests.semantic_bench.build    # builds /tmp/semantic-bench/erp.duckdb (about 6m40s)
python -m nakhoda.tests.semantic_bench.grade
```

`build` needs an ERPNext v16.29.0 checkout. Environment overrides: `SEMANTIC_BENCH_ERPNEXT`, `SEMANTIC_BENCH_FRAPPE`, `SEMANTIC_BENCH_OUT`. The recorded headline is 78.3% to 95.8% correct (+17.5 percentage points, McNemar p = 1.9e-05). The README in that folder lists known gaps: only 40 questions, one phantom column, and a generation step that is not stored on disk. The CI `semantic` job (Gate A) runs `nakhoda.tests.test_semantic`.

## The bench harness

`nakhoda/bench/` runs a model against a fixture database through the grammar and grades the results. It does not use Frappe permissions.

| Command | Purpose |
|---|---|
| `python -m nakhoda.bench plan --run DIR [--targets sql,ops] [--arms B_semantic]` | Create a run plan. |
| `python -m nakhoda.bench run --run DIR --models openai\|replay [--from FILE]` | Execute (or replay recorded outputs). |
| `python -m nakhoda.bench grade --run DIR` | Grade. |
| `python -m nakhoda.bench.flow_loop --model chatgpt/gpt-5.6-terra [--set frozen\|full] [--limit N] [--workers 4]` | Drive the Flow-style loop (up to `MAX_TURNS = 12`) with litellm against the DuckDB fixture. `--resume` re-asks unfinished questions. |

Question sets: `frozen` (fixture `/tmp/semantic-bench`, rebuilt with `python -m nakhoda.tests.semantic_bench.build`, 40 questions, 95.8% baseline) and `full` (fixture `/tmp/nakhoda-fixture`, rebuilt with `python -m nakhoda.bench.fixture`). `tests/bench_baseline.jsonl` records the baseline the duplicate-removal gate compares against.

## CI

`.github/workflows/ci.yml` runs on pushes to `develop` and `main` and on pull requests; a new run cancels the previous run of the same ref. All jobs use Python 3.12.

| Job | Runs |
|---|---|
| `clean-room` | Checks out the stock Insights `develop` branch as the corpus and runs the clean-room check (shingle cache in `~/.cache/nakhoda`). |
| `semantic` | Gate A, with ERPNext v16.29.0: `python -m unittest nakhoda.tests.test_semantic -v`. |
| `ml-operations` | Installs `pandas~=2.3.3`, `scikit-learn~=1.7`, `statsmodels~=0.14`, `scipy~=1.16`; runs `test_ml` and `test_operations`. |
| `intelligence-templates` | `nakhoda.tests.test_templates.NoLiveSurface`. |
| `dashboard-patch` | `nakhoda.tests.test_dashboard`. |
| `lint` | `ruff==0.15.19`; `ruff check .` and `ruff format --check .`. |

**Site-level tests are not run in CI.** They must be run by hand on a scratch site before merging a change that touches permissions, DocTypes or the bridge.

The CI lint step runs over the whole repository (`ruff check .`), while the contributing guide and `CONSTRAINTS.md` name `ruff check nakhoda/`. Satisfy both.
