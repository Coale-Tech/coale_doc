---
title: Reference
order: 40
---

One page per DocType, with every field, the naming rule, the permission table and what the controller does on save. The pages are named after the DocType: lowercase, hyphenated, full name. Child tables each have their own page and are linked from their parent.

Nakhoda has two groups of DocTypes. The **Nakhoda** DocTypes are native to this app. The **Insights and AI** DocTypes were moved in from the previous Coale Insights fork, whose intelligence features Nakhoda absorbed. Three roles appear in the permission tables: `System Manager`, `Nakhoda Admin` and `Nakhoda User`; see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Settings

| DocType | Purpose |
|---|---|
| [Nakhoda Settings](nakhoda-settings.md) | Row cap, AI switch, AI provider and models for questions, request quota. |
| [Nakhoda Intelligence Settings](nakhoda-intelligence-settings.md) | Dashboard AI provider, cost-structure thresholds, executive report recipients, query engine. |

## Asking questions

| DocType | Purpose |
|---|---|
| [Nakhoda Space](nakhoda-space.md) | A named scope for questions: instructions and a default data source. |
| [Nakhoda MCP Server](nakhoda-mcp-server.md) | A third-party MCP server registered against a space. |
| [Nakhoda Verified Query](nakhoda-verified-query.md) | A stored question and pipeline approved by submitting it. |
| [Nakhoda Agent Run](nakhoda-agent-run.md) | Audit record of one question to the data agent. |
| [Nakhoda Thread Turn](nakhoda-thread-turn.md) | One prompt to the multi-step agent, with its steps, report and proposed dashboard patch. |
| [Nakhoda Notebook Run](nakhoda-notebook-run.md) | Audit record of one notebook execution. |

## Semantic layer

| DocType | Purpose |
|---|---|
| [Nakhoda Semantic Model](nakhoda-semantic-model.md) | One DocType described in business terms for retrieval. |
| [Nakhoda Semantic Field](nakhoda-semantic-field.md) | Child table: one column of a semantic model. |
| [Nakhoda Metric](nakhoda-metric.md) | A named, defined, optionally certified measure. |

## Dashboards

| DocType | Purpose |
|---|---|
| [Nakhoda Intelligence Template](nakhoda-intelligence-template.md) | A domain dashboard: source query, metrics, panels, playbook. |
| [Nakhoda Intelligence Metric](nakhoda-intelligence-metric.md) | Child table: one headline number of a dashboard. |
| [Nakhoda Intelligence ML Operation](nakhoda-intelligence-ml-operation.md) | Child table: one ML step attached to a dashboard. |
| [Nakhoda Dashboard Version](nakhoda-dashboard-version.md) | Undo record for a dashboard patch. |

## Insights and AI (moved in from Coale Insights)

| DocType | Purpose |
|---|---|
| [AI Insight Alert](ai-insight-alert.md) | A rule that tells people when a metric crosses a value. |
| [AI Insight Feedback](ai-insight-feedback.md) | A thumbs-up or thumbs-down rating on an AI answer. |
| [AI Insight Share](ai-insight-share.md) | A share link for a chat session. |
| [AI Knowledge Base](ai-knowledge-base.md) | A named collection of reference documents the dashboard AI can quote. |
| [AI Knowledge Document](ai-knowledge-document.md) | Child table: one source file inside a knowledge base. |
| [AI Usage Log](ai-usage-log.md) | One call to an AI model through the model router. |
| [Dashboard AI Agent Config](dashboard-ai-agent-config.md) | Settings of the AI chat assistant for one dashboard type. |
| [Dashboard Chat Session](dashboard-chat-session.md) | One conversation between a user and a dashboard's AI assistant. |
| [Executive Report](executive-report.md) | A stored daily, weekly or monthly management summary. |
| [Insights AI Query](insights-ai-query.md) | Audit row for one question asked of a dashboard AI assistant. |
| [Insights Financial Action](insights-financial-action.md) | A follow-up task raised from an insight or alert. |
| [Insights Notebook](insights-notebook.md) | A titled notebook record. |
| [Insights Territory Geo Map](insights-territory-geo-map.md) | Child table of Nakhoda Intelligence Settings: which map region a territory belongs to. |
| [Search Activity Log](search-activity-log.md) | One search made in the cross-dashboard search. |
| [Search Favorite](search-favorite.md) | A search a user saved to run again. |
