---
title: Troubleshooting
order: 110
---

Each row below is derived from the code that produces the symptom. Messages in quotes are exact. For where the logs are, see [Logs and error codes](logs-and-error-codes.md).

## Installation and upgrade

| Symptom | Cause | Fix |
|---|---|---|
| `Nakhoda needs Frappe 16.60 or newer (Frappe Flow); found {0}.` | Frappe is older than 16.60. | Upgrade Frappe. Flow ships with it. |
| `Nakhoda needs Frappe Insights 3.50 or newer 3.x; it is not installed.` | Stock Insights is missing. | Install Insights first. |
| `Nakhoda supports Frappe Insights >=3.50,<4; found {0}.` | Insights is too old or is 4.x. | Install a 3.50 or newer 3.x release. |
| Migrate fails with MariaDB error 1146 on the `Insights Query` table | A site from the previous fork's lineage. | The `before_migrate` hook normally prevents it. Check that Nakhoda is installed in `apps.txt` and that the hook ran; see [Backup and upgrade](backup-and-upgrade.md). |
| Migrate fails: `Refusing to strip DocTypes that hold rows` | The old fork's DocTypes still contain data. | Export or delete those rows, then migrate again. |

## Ask and AI

| Symptom | Cause | Fix |
|---|---|---|
| `Ask needs the Flow User role. Ask your administrator to add it.` | The user lacks Flow's `Flow User` role. | Add the role. |
| `AI is not set up. Add a model under Flow settings, then run migrate.` | No enabled **Flow Model**. | Add a model in Flow, then `bench migrate`. |
| `The AI question limit for this period is used up.` | **Nakhoda Settings** quota reached. | Raise `daily_ai_quota`, set `0` for unlimited, or wait for the window to reset. See [AI quota and usage](ai-quota-and-usage.md). |
| Intelligence AI features report the quota reached while Ask works | The two quotas are separate. | Raise `daily_ai_quota` in **Nakhoda Intelligence Settings**. `0` there means 100. |
| `No API key configured for {label} (Nakhoda Settings AI Provider tab).` | No key in the field, environment variable or legacy variable. | Set the key in the field, or the provider's environment variable. |
| `ChatGPT Subscription selected but not connected (AI Provider settings tab).` | Subscription mode is on but the login is missing or expired. | Reconnect from the **AI Provider** tab, or switch back to `API Key`. |
| `rate limited repeatedly: {detail}` | Three consecutive rate limits. | Wait, or configure a fallback model or a different provider. |
| Answers are slow and **Nakhoda Agent Run** shows `escalated` often | `FAST` model fails on the questions. | Set `ai_model_fallback`, or choose a stronger primary model. |
| A question that has a verified answer still calls a model | The match is text equality after stripping case, punctuation and whitespace; a different wording does not match. Or the **Nakhoda Verified Query** is a draft. | Submit the verified query; add the common wording as another verified query. |
| Model refuses the query: `The model could not produce a query this engine can run ({detail})` | The model's pipeline broke a grammar rule, even after one repair. | Read `{detail}`; see the error table in [Logs and error codes](logs-and-error-codes.md). Add a verified query for the question. |
| Ask returns fewer rows than the table holds | `max_rows` cap, or the user's row permissions. | `truncated: true` means the cap; `notice.narrowed` means permissions removed rows. |

## Dashboards

| Symptom | Cause | Fix |
|---|---|---|
| Dashboards always show "warming" | No worker consumes `long`, or the compute keeps failing. | Start workers. See [Queues and workers](queues-and-workers.md). |
| `its worker process was killed` message | The worker was killed (usually memory). | Check worker logs; use the DuckDB copy or more memory. |
| One dashboard is stuck after three failures | The attempt registry holds the failure. | Fix the cause, then clear the cache. |
| `Not permitted to read ..., which the ... dashboard is built from.` | The user cannot read every DocType that dashboard uses. | Grant read on the listed DocType, or accept that the dashboard is not available to that user. |
| `Not permitted to view HR aggregate analytics` | The user has none of `HR Manager`, `HR User`. | Add one of the roles. |
| Figures differ between two users | Row-level permissions: each user's figures are limited by their User Permissions. This is intended. | None. |
| ESG dashboard shows no figures | ESG is not implemented; the endpoints return `not_implemented`. | None. |
| Dashboards slow although `query_engine` is `DuckDB` | The copy is not fresh (`no_copy`, `too_old` or `code_changed`). | See [Warehouse and DuckDB](warehouse-and-duckdb.md). |
| `Warehouse sync did not copy tabGL Entry; the dashboards cannot run without it` | `tabGL Entry` absent or unreadable by the database user. | Check the database account and that ERPNext is installed. |

## Reports and templates

| Symptom | Cause | Fix |
|---|---|---|
| Executive report stored but not mailed | `executive_report_recipients` is empty ("Report stored; no recipients set, nothing sent"). | Set recipients. |
| No scheduled executive reports | No **Flow Trigger** rows, or the Flow daemon was down when the cron fired. | See [Scheduled jobs](scheduled-jobs.md#executive-report-triggers). |
| `Intelligence template {0} requires apps that are not installed: {1}` | The template's `required_apps` are missing. | Install the app, or use another template. |
| A template did not update after an upgrade | The imported copy is customised (checksum missing or different). | Re-import, or edit the copy by hand. |
| A shipped template is missing from the library | Its `manifest.json` is invalid; the **Error Log** has `Invalid Intelligence Template manifest`. | Fix the manifest. |

## MCP servers

| Symptom | Cause | Fix |
|---|---|---|
| `Command is required for a Stdio server.` / `URL is required for a Streamable HTTP server.` | The server record is incomplete. | Fill the field for the chosen transport. |
| **Unreachable** after **Test connection** | The command failed to start, or the URL did not answer within `timeout_seconds` (default 10). | Read `last_error` on the record. |
| Test connection refused | It needs `System Manager` or `Nakhoda Admin` and write permission on the record. | Use an administrator. |

## Notebook

| Symptom | Cause | Fix |
|---|---|---|
| **Notebook kernel unavailable** | The notebook kernel is a Docker container and Docker is not available to the worker. | Install and start Docker, or do not use notebooks. |
| Running cells is refused | `api/notebooks.run_cells` needs `Nakhoda Admin` or `System Manager`. | Use an administrator. |
