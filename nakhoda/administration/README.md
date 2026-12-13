---
title: Administration
order: 60
---

This section is for the person who keeps a Nakhoda site running: what the app schedules, which queues it uses, what it caches, how the AI providers and quotas behave, how to read its logs, and what to do when something stops. Configuration screens themselves are described in [Getting started](../getting-started/README.md) and in the [reference](../reference/README.md); this section covers the behaviour behind them.

Every statement here is taken from the app source at `Coale-Tech/nakhoda` (`https://github.com/Coale-Tech/nakhoda`). Where the source contradicts its own planning documents, the page says so.

## Pages

| Page | What it covers |
|---|---|
| [Scheduled jobs](scheduled-jobs.md) | Every `scheduler_events` entry, the migrate hooks, and the Flow triggers that send executive reports. |
| [Queues and workers](queues-and-workers.md) | Which jobs go on `long`, their timeouts, de-duplication and locks. |
| [Caching](caching.md) | The dashboard payload cache, the demand and attempt registries, and the other caches. |
| [AI providers and models](ai-providers-and-models.md) | Provider table, model tiers, routing, fallback and the subscription-login modes. |
| [AI quota and usage](ai-quota-and-usage.md) | The two quota counters, reset behaviour, the **AI Usage Log** and the **Nakhoda Agent Run** log. |
| [Warehouse and DuckDB](warehouse-and-duckdb.md) | The optional DuckDB copy: sync, freshness, limits. |
| [Whitelisted API catalogue](api-reference.md) | Every whitelisted function with its path, arguments and permission checks. |
| [Logs and error codes](logs-and-error-codes.md) | Where each failure is logged and the exact message text. |
| [On-call runbook](oncall-runbook.md) | What to check, in order, when something looks wrong. |
| [Backup and upgrade](backup-and-upgrade.md) | What each patch and migrate hook does, and what a backup does and does not contain. |
| [Troubleshooting](troubleshooting.md) | Symptom, cause and fix table. |
