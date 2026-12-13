---
title: hooks.py walkthrough
order: 40
---

`nakhoda/hooks.py` is short on purpose. Nakhoda registers no `doc_events` and no `fixtures` hook; its behaviour hangs off scheduler events, install and migrate hooks, and two Flow hooks. This page explains each entry and why it is there.

## Identity and routing

| Hook | Value | Purpose |
|---|---|---|
| `app_name` / title | `nakhoda` / `Nakhoda` | |
| `app_license` | `agpl-3.0` | The licence string Frappe shows. `pyproject.toml` declares `AGPL-3.0-or-later`. |
| `required_apps` | `["frappe", "insights"]` | Frappe refuses to install Nakhoda on a site without Insights. |
| `add_to_apps_screen` | name `nakhoda`, title `Nakhoda`, route `/nakhoda`, logo `/assets/nakhoda/nakhoda-logo.png` | The tile on the apps screen. |
| `website_route_rules` | `/nakhoda` and `/nakhoda/<path:app_path>` map to `_nakhoda` | Every sub-path serves the SPA shell (`nakhoda/www/_nakhoda.py`), so the Vue router can own client-side routes. |
| `nakhoda_intelligence_templates` | `"intelligence_templates"` | Tells the template library where this app keeps templates. See [Intelligence templates](intelligence-templates.md). Any other app can set the same hook. |

## Install

| Hook | Function | Why |
|---|---|---|
| `before_install` | `nakhoda.install.check_frappe_version` | Throws unless Frappe is 16.60 or newer (`FRAPPE_MIN = (16, 60)`). Flow is required. |
| `before_install` | `nakhoda.install.check_insights_version` | Throws unless Insights is `>=3.50,<4`. The bridge depends on Insights internals that change between majors. |
| `after_install` | `nakhoda.install.after_install` | Runs `copy_settings()` from the `copy_insights_settings` patch. `bench install-app` marks patches as done without running them, so a fresh install would otherwise miss the copy. |

Messages are quoted in [Troubleshooting](../administration/troubleshooting.md).

## Migrate

| Hook | Function | Why |
|---|---|---|
| `before_migrate` | `nakhoda.install.mark_legacy_v2_check_done` | If Insights is installed but the `Insights Query` table does not exist, records Insights' `check_legacy_v2_data_before_upgrade` patch as run. On a site from the previous Coale Insights fork's lineage that patch would otherwise fail with a MariaDB 1146 error. |
| `after_migrate` | `nakhoda.api.templates.sync_intelligence_template_updates` | Updates un-customised template copies when a newer shipped version exists. |
| `after_migrate` | `nakhoda.semantic.profile.enqueue_after_migrate` | Queues the semantic profile refresh and curation sync on `long`, `timeout=1800`. Never raises. |

`patches.txt` has three entries under `[post_model_sync]`: `migrate_ai_provider_settings`, `copy_insights_settings`, `strip_stock_doctypes`. See [Backup and upgrade](../administration/backup-and-upgrade.md).

## Scheduler

| Event | Function |
|---|---|
| `daily` | `nakhoda.agent.quota.reset_quota`, `nakhoda.intelligence.analytics.ml_engine.reset_ai_quota` |
| `daily_long` | `nakhoda.semantic.profile.refresh` |
| `cron` `0 6,13 * * *` | `nakhoda.intelligence.utils.refresh_dashboard_caches` |
| `cron` `0 0 * * *` | `nakhoda.intelligence.warehouse.refresh` |

Details are in [Scheduled jobs](../administration/scheduled-jobs.md). To add a scheduled task, add it here, make the function import cheaply, and make it idempotent: the scheduler may run it again after a failure.

## Flow

| Hook | Value | Purpose |
|---|---|---|
| `flow_agents` | `nakhoda.ai.executive.agents`, `nakhoda.ai.analyst.agents`, `nakhoda.ai.domains.agents` | Callables that return `frappe.flow.Agent` objects. Flow reads these on migrate and registers the agents. Each returns `[]` when no enabled Flow Model exists. |
| `flow_triggers` | `nakhoda.ai.executive.triggers` | Callable returning the three cron-driven executive-report triggers. |

The agents are: `nakhoda/Nakhoda Analyst`, the executive reporter, and one `nakhoda/<Type> Intelligence` per dashboard type. See [Adding a domain agent](adding-a-domain-agent.md).

## What is not here

- **No `doc_events`.** Cache invalidation after a semantic model edit lives in the controllers of `Nakhoda Semantic Model` (`on_update`, `on_trash`) and `Nakhoda Metric`, which call `curation.forget()`.
- **No `fixtures`.** `nakhoda/fixtures/role.json` exists and defines one role, `Insights User`, with desk access off; no `fixtures` entry in `hooks.py` refers to it.
- **No `permission_query_conditions` or `has_permission` hooks.** Permissions are enforced inside the data layer (see [Permission model implementation](permissions-implementation.md)).
- **No skills hook.** Skill files are shipped in `skills/` and are not registered from `hooks.py` (see [Skills](skills.md)).

## Related notes

`docs/hooks-port.md` in the repository records which hooks of the previous fork were ported, dropped or replaced. It is a planning note; `hooks.py` is the truth.

> **Unverified:** how `fixtures/role.json` is loaded. `hooks.py` declares no `fixtures` entry and nothing in `install.py` references the file; Frappe's own fixture sync imports every JSON file in an app's `fixtures/` folder on migrate, which is the likely route but was not confirmed here.
