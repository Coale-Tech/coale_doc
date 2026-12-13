---
title: Backup and upgrade
order: 100
---

This page says what a backup of a Nakhoda site contains, what to check before an upgrade, and what each shipped patch and migrate hook does to your data.

## What to back up

| Data | Where | In `bench backup`? |
|---|---|---|
| Settings, semantic models, metrics, verified queries, spaces, MCP servers, templates, agent runs, executive reports | Database (DocTypes) | Yes |
| API keys and subscription tokens | Database, in Frappe's encrypted password store (`__Auth`) | Yes, but they only decrypt with the site's `encryption_key` in `site_config.json`. Back that up separately and keep it as secret as the keys. |
| Semantic profile file `nakhoda-empty-columns.json` | `<site>/private/files/` | Only with `--with-files`. It is rebuilt by `bench migrate` or the daily refresh. |
| DuckDB copy | `<site>/private/nakhoda_warehouse/` | **No**, deliberately: it is outside `private/files`, is large and is rebuildable. After a restore, rebuild it (**Rebuild**, or wait for the midnight job). |
| Dashboard payload cache, demand and attempt registries | Redis | No. Rebuilt on demand. |
| Flow models, agents, triggers | Frappe Flow's own DocTypes | Yes, as part of the database. Triggers are re-declared on migrate. |

After restoring to a new site, run `bench --site <site> migrate`. That recreates the Flow triggers, resyncs imported templates and rebuilds the semantic profile.

## Before you upgrade

1. The target Frappe must be 16.60 or newer; `before_install` rejects older. `pyproject.toml` pins `frappe >= 16.60.0`.
2. Stock Frappe Insights must be 3.50 or newer and below 4.
3. Take a database backup, plus `site_config.json`.
4. Run migrate on a scratch copy first if you have customised intelligence templates (see below).

`bench update` and `bench migrate` are the supported upgrade routes. The after-migrate hooks are listed in [Scheduled jobs](scheduled-jobs.md#migrate-and-install-hooks).

## What migrate does to your data

| Step | Effect | Reversible? |
|---|---|---|
| `before_migrate: mark_legacy_v2_check_done` | If Insights is installed but its `Insights Query` table is absent, marks stock Insights' legacy-v2 check as run in **Patch Log**. | Delete the **Patch Log** row to undo. |
| Patches (below) | One-time data migrations. | See each patch. |
| `after_migrate: sync_intelligence_template_updates` | Updates un-customised imported template copies to the shipped version. | Customised copies are never touched. Un-customised copies are overwritten; restore from backup. |
| `after_migrate: enqueue_after_migrate` | Queues the semantic profile refresh and curation sync. | Nothing is lost if it fails. |

## Patches

All are in `patches.txt` under `[post_model_sync]`, so they run after the DocType schema has been updated.

### `nakhoda.patches.v1_0.migrate_ai_provider_settings`

Carries the old single-provider settings in **Nakhoda Settings** (`agent_provider`, `agent_base_url`, `agent_api_key`, `agent_auth_mode` and the `model_fast` / `model_balanced` family) to the per-provider fields. It reads the values from `tabSingles` and `__Auth` directly.

| Old provider | New `ai_provider` |
|---|---|
| OpenRouter | `openrouter` |
| OpenAI | `openai` |
| Ollama | `ollama` |
| NVIDIA | `nvidia` |
| Moonshot (Kimi) | `moonshot` |
| Other (OpenAI-Compatible) | `openai` |

It is **idempotent**: every write is guarded on the destination being empty, and the old values are deleted last, so an interrupted run resumes safely.

### `nakhoda.patches.v1_1.copy_insights_settings`

Copies values from stock **Insights Settings** into **Nakhoda Intelligence Settings**, so a site coming from the previous Coale Insights fork keeps its configuration.

- Plain fields are copied only while the destination is empty or still at its field default.
- Password fields are copied only while the destination has no stored secret.
- **Insights Territory Geo Map** rows are re-parented to the `territory_geo_mapping` table only if the new settings has none.
- It does nothing if either DocType is missing.

`bench install-app` marks patches as done without running them, so `after_install` calls the same `copy_settings()` function.

### `nakhoda.patches.v1_1.strip_stock_doctypes`

Removes DocType definitions that the previous fork carried in the `Nakhoda` module and that are not part of this app: `Nakhoda Dashboard Chart`, `Nakhoda Table Import Log`, `Nakhoda Chart`, `Nakhoda Dashboard`, `Nakhoda Query`, `Nakhoda Workbook`, `Nakhoda Folder`, `Nakhoda Table` and `Nakhoda Data Source` (the child table first).

- It **refuses** to run if any of them holds rows, with `Refusing to strip DocTypes that hold rows (SPEC assumption 2): ...`. The migrate fails; nothing has been deleted. Export or delete the rows deliberately, then re-run migrate.
- It deletes the DocType record only; it does not drop the `tab*` table. Tables of removed DocTypes stay in the database until you drop them yourself.
- It then clears the cache.

## Moving from the previous Coale Insights fork

Nakhoda absorbs the fork's intelligence features and runs on top of stock Frappe Insights. The upgrade path relies on the three patches above plus the `before_migrate` hook. The `AI Usage Log`, `AI Insight Alert` and the other moved-in DocTypes keep their names and data. The fork's old chat provider settings are carried by `migrate_ai_provider_settings`.

> **Unverified:** a complete end-to-end upgrade of a production site from the fork. The patches and hooks were read, not run.
