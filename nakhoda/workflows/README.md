---
title: Workflows
order: 30
---

This section describes the tasks you do in Nakhoda: asking a question, curating what the model knows about your data, verifying queries, importing template dashboards, running executive reports and tuning the AI settings. Each page states the goal, what you need, the steps with their exact menu path, what the system does in the background, how to check the result, and the errors you can meet.

Nakhoda has one user-facing surface, a single-page app served at `/nakhoda`. Some processes have no screen in that app. For those, the page says so and describes the Desk DocType (`/app/<doctype>`) or the API method you use instead.

| Page | What it covers |
|---|---|
| [Asking a question](asking-a-question.md) | The **Ask** page: how a question becomes an answer, what the receipt, inspector and permission notice mean |
| [Curating the semantic model](curating-the-semantic-model.md) | Editing document descriptions, synonyms and columns, regenerating them, and defining certified metrics |
| [Verified queries](verified-queries.md) | Authoring, submitting and running `Nakhoda Verified Query` records, and how Ask matches them |
| [Template dashboards](template-dashboards.md) | Listing, importing and updating shipped Intelligence Templates, and reading their data |
| [Dashboard patch and revert](dashboard-patch-and-revert.md) | Applying a change set to a template dashboard and reverting it |
| [Dashboard agents and chat](dashboard-agents-and-chat.md) | The per-dashboard chat button, its agents, skills and administrator guidance |
| [MCP servers](mcp-servers.md) | Registering MCP servers and testing the connection, and what is not wired |
| [Notebooks](notebooks.md) | Running Python cells in the sandboxed notebook kernel (administrators only) |
| [Executive reports](executive-reports.md) | Generating, previewing, downloading and scheduling daily, weekly and monthly reports |
| [AI Insights](ai-insights.md) | The AI Insights page, its alerts and its share links |
| [AI model and quotas](ai-model-and-quotas.md) | Choosing the Flow Model, the request quota and per-agent settings |
| [Query engine and warehouse](query-engine-and-warehouse.md) | The row cap, cache TTL, strict columns, and the MariaDB or DuckDB engine |
| [Finance and report settings](finance-and-report-settings.md) | Report recipients, tax rate, ROCE target, cost centres, benchmark ratios and keyword lists |

## How the pages relate

You work with Nakhoda in three layers:

1. **Ask and curation.** Ask answers free-text questions through Flow, Frappe's agent framework. Curation (the semantic model, certified metrics and verified queries) decides how accurate those answers are. A verified query that matches your question short-circuits the model entirely.
2. **Intelligence dashboards.** The dashboards under **Intelligence** in the sidebar compute from your ledgers on the server and are described in the [Reports](../reports/README.md) section.
3. **Settings.** Models, quotas, thresholds and recipients are set in the **Settings** dialog of the app and in the `Nakhoda Settings` and `Nakhoda Intelligence Settings` DocTypes. See [Nakhoda Settings](../getting-started/settings.md) and [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md).

Roles referenced on these pages (`Nakhoda Admin`, `Nakhoda User`, `System Manager`, `Flow User`) are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

> **Unverified:** Several processes (template library, dashboard patch, MCP servers, notebooks) have no screen in the `/nakhoda` app in the code at HEAD. Their pages describe the Desk DocType and the whitelisted API method. If a screen has been added since, the page needs updating.
