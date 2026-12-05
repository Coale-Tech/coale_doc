---
title: Architecture
order: 10
---

Mkaguzi is a Frappe app (`mkaguzi`, title Mkaguzi, publisher Coale Tech) that depends on ERPNext (`required_apps = ["erpnext"]`). It adds the audit, risk, compliance and reporting DocTypes, a small agent framework that raises findings from ERP data, an optional AI review of those findings, and hooks that copy changes from ERPNext documents into an audit trail. This page describes how the pieces fit together so that you can read or extend the code. For the hook list see [Hooks and events](./hooks-and-events.md), for the endpoints see [API reference](./api-reference.md), and for recipes see [Extending Mkaguzi](./extending-mkaguzi.md).

## Modules

`modules.txt` lists eight modules. Each is a folder under `mkaguzi/mkaguzi/` (the Python package is `mkaguzi`, the module folder `mkaguzi/mkaguzi/mkaguzi/` belongs to the module named Mkaguzi). The counts are DocType definitions (JSON files, child tables included).

| Module | DocTypes | Holds |
|---|---|---|
| Mkaguzi | 19 | [Mkaguzi Settings](../reference/mkaguzi-settings.md), [Mkaguzi Alert](../reference/mkaguzi-alert.md), [Ollama Model](../reference/ollama-model.md), [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md), [Monitoring Exception](../reference/monitoring-exception.md), [Audit Doctype Catalog](../reference/audit-doctype-catalog.md), [Module Sync Status](../reference/module-sync-status.md), [Data Period](../reference/data-period.md), [Period Type](../reference/period-type.md), [Audit Integrity Report](../reference/audit-integrity-report.md), [Audit Test Template](../reference/audit-test-template.md) and their child tables. Number cards, dashboard charts, the workspaces and the onboarding are also in this module folder. |
| Audit | 54 | Planning and execution: [Annual Audit Plan](../reference/annual-audit-plan.md), [Audit Calendar](../reference/audit-calendar.md), [Audit Charter](../reference/audit-charter.md), [Audit Engagement](../reference/audit-engagement.md), [Audit Program](../reference/audit-program.md), [Working Paper](../reference/working-paper.md), [Audit Time Log](../reference/audit-time-log.md), [Audit GL Entry](../reference/audit-gl-entry.md), [Audit Committee Meeting](../reference/audit-committee-meeting.md), [Audit Committee Briefing](../reference/audit-committee-briefing.md), [Audit Report](../reference/audit-report.md), [Audit Archive](../reference/audit-archive.md), competency records, and the agent DocTypes [Agent Configuration](../reference/agent-configuration.md) and [Agent Execution Log](../reference/agent-execution-log.md). |
| Findings | 13 | [Audit Finding](../reference/audit-finding.md), [Corrective Action Plan](../reference/corrective-action-plan.md), [Finding Template](../reference/finding-template.md), [Follow-up Tracker](../reference/follow-up-tracker.md) and their child tables. |
| Risk | 15 | [Audit Universe](../reference/audit-universe.md), [Risk Assessment](../reference/risk-assessment.md), [Risk Appetite Framework](../reference/risk-appetite-framework.md), [Risk Indicator](../reference/risk-indicator.md), [Anomaly Alert](../reference/anomaly-alert.md) and their child tables. |
| Compliance | 12 | [Compliance Requirement](../reference/compliance-requirement.md), [Compliance Checklist](../reference/compliance-checklist.md), [Regulatory Body](../reference/regulatory-body.md), [Regulatory Framework Manager](../reference/regulatory-framework-manager.md), [Tax Compliance Tracker](../reference/tax-compliance-tracker.md) and their child tables. |
| Reporting | 10 | [Board Report](../reference/board-report.md), [Report Template](../reference/report-template.md), [Management Dashboard](../reference/management-dashboard.md), [Advanced Reporting Engine](../reference/advanced-reporting-engine.md) and child tables. |
| Integration | 1 | [Audit Trail Entry](../reference/audit-trail-entry.md). |
| Security | 4 | [Advanced Security Framework](../reference/advanced-security-framework.md), [Data Privacy Framework](../reference/data-privacy-framework.md), [Security Analytics Engine](../reference/security-analytics-engine.md), Privacy Law. |

The DocTypes of the Audit module also include [Compliance Check](../reference/compliance-check.md), [Whistleblower Report](../reference/whistleblower-report.md), [Stakeholder Survey](../reference/stakeholder-survey.md), [Quality Assessment](../reference/quality-assessment.md), [External Auditor Coordination](../reference/external-auditor-coordination.md) and [Environmental Audit](../reference/environmental-audit.md); the DocType catalog in the administration section lists every module and DocType ([DocType catalog and module sync](../administration/doctype-catalog-and-module-sync.md)).

## Package layout

Every directory below is under `mkaguzi/mkaguzi/` in the app repository.

| Path | Purpose |
|---|---|
| `hooks.py`, `install.py`, `patches.txt`, `patches/` | App configuration, install and migrate seeding, one-off migration steps. |
| `hooks_handlers.py` | The `on_update` status-comment handler and the `on_trash` archive handler. |
| `integration/` | `sync.py` (the audit-trail doc event handlers), `discovery.py`, `analyzer.py`, `templates.py`, and the Audit Trail Entry DocType. |
| `agents/` | `agent_base.py` (`AuditAgent`), `agent_registry.py`, `agent_executor.py`, `scheduler.py`, `ai_reviewer.py`, and the three agents `financial_agent.py`, `risk_agent.py`, `compliance_agent.py`. |
| `ai/` | `base_provider.py`, `ollama_client.py`, `provider_factory.py`: the language-model client used by the reviewer and the Finding Assistant. |
| `api/` | Whitelisted modules: `agents`, `ai`, `analytics`, `audit_api` (with `audit_api_dashboard`, `audit_api_integrity`, `audit_api_notifications`, `audit_api_sync` mixins), `audit_kpis`, `audit_universe_refresh`, `auditor_utilization`, `compliance`, `continuous_monitoring`, `email_digest`, `finding_assistant` (with `finding_assistant_prompts`), `gl_sampling`, `plan_variance`, `risk`, `workpaper_templates`. |
| `risk/` | `anomaly_detection_engine.py` and `sync.py` for real-time risk monitoring. |
| `utils/` | `settings.py`, `statuses.py`, `workflow.py`, `permissions.py`, `error_handler.py`, `cache_manager.py`, `api_response.py`, `query_manager.py`, `erpnext_queries.py`. |
| `<module>/doctype/<name>/` | DocType JSON, controller (`<name>.py`) and form script (`<name>.js`). |
| `<module>/report/<name>/` | Script Reports (`.json`, `.py`, `.js`): five in Audit, one in Compliance, two in Findings, two in Risk. |
| `<module>/workflow/<name>/` | Workflow definitions: Audit Engagement Approval, Audit Report Approval, Working Paper Sign-off (Audit); Audit Finding Closure, Corrective Action Workflow (Findings); Risk Assessment Approval (Risk). |
| `<module>/print_format/`, `<module>/web_form/` | Print formats and web forms, see [Web forms and print formats](../administration/web-forms-and-print-formats.md). |
| `mkaguzi/number_card/`, `mkaguzi/dashboard_chart/`, `mkaguzi/workspace/`, `mkaguzi/module_onboarding/`, `mkaguzi/onboarding_step/` | 23 number cards, 6 dashboard charts, 6 workspaces, 1 module onboarding with 8 steps. See [Number cards and charts](../administration/number-cards-and-charts.md). |
| `page/risk_heatmap/`, `page/agent_reports/` | Two Desk pages. The heatmap is described in [Risk heatmap](../reports/risk-heatmap.md). |
| `public/js/` | `finding_assistant_dialog.js` (loaded on every Desk page) and `audit_finding_list.js` (adds the **AI Draft** button to the Audit Finding list). |
| `fixtures/` | `custom_field.json`, `email_template.json`, `notification.json`. |
| `workspace_sidebar/`, `desktop_icon/` | The Internal Audit sidebar and desktop icon. |

## Layers

```
 Desk forms and pages (DocType JS, public/js, page/*)       External clients
        |                                                         |
        |     frappe.client.*   +   mkaguzi.*  (whitelisted, session or token auth)
        v                                                         v
 DocType controllers (validate / on_update ...)   <--   hooks.py doc_events
        |                                                         |
        v                                                         v
 MariaDB  tab<DocType>        Scheduler (hooks.py scheduler_events)   Notifications (fixtures)
```

- **Controllers** hold the rules of each DocType: validation, status checks and the whitelisted methods that sit next to the DocType (for example `audit_finding.make_corrective_action_plan`).
- **`api/`** holds cross-DocType endpoints and the scheduler entry points that work on many records.
- **`hooks.py`** wires ERPNext documents to the audit-trail handlers, status changes to comments, deletions to the archive, and jobs to the scheduler.
- **`utils/settings.py`** is the single access point for [Mkaguzi Settings](../reference/mkaguzi-settings.md). `get_mkaguzi_settings()` returns the single document, `get_agent_defaults()` and `get_agent_config_for_type(agent_type)` build the agent defaults (per-agent fields override the global ones when they are set), and `get_cache_config()` and `get_scheduling_config()` read the cache and scheduling values.
- **`utils/cache_manager.py`** provides `CacheManager` (cache keys prefixed `mkaguzi:`) and the `@cached(ttl=..., key_prefix=...)` decorator. The default time-to-live is the `cache_default_ttl` setting, 300 seconds when it is not set.
- **`utils/error_handler.py`** provides `SecureErrorHandler` (`sanitize_error_message`, `log_error_securely`, `handle_api_error`), and **`utils/api_response.py`** provides `APIResponseBuilder.success(data, message)`. Not every endpoint uses them: some return plain lists or dictionaries. Read the entry of each method in the [API reference](./api-reference.md).
- **`utils/permissions.py`** provides `safe_insert(doc)`, used by the audit-trail handlers to add a comment without failing the host transaction.
- **`utils/statuses.py`** holds the status constants shared by the API code, for example `FINDING_OPEN` and `ENGAGEMENT_COMPLETED`.

## Main data flows

### ERPNext change to Audit Trail Entry

1. A user creates, submits or cancels one of the hooked ERPNext documents (the list is in [Hooks and events](./hooks-and-events.md)).
2. `mkaguzi.integration.sync.create_audit_trail_entry` (insert) or `create_submit_cancel_trail_entry` (submit, cancel) maps the DocType to a module (Financial, HR, Payroll, Inventory or Access).
3. `AuditAPI._create_audit_entry` inserts an [Audit Trail Entry](../reference/audit-trail-entry.md) with the operation, the user, the timestamp, a risk level and a review flag.
4. For a high-risk or large document the handler also adds a comment on the source document. See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md).

### Scheduler or API to Audit Finding

1. The quarterly job `mkaguzi.agents.scheduler.run_quarterly_agents`, or a call to an API method such as `mkaguzi.agents.scheduler.run_agent_manually`, passes a task to `AgentExecutor.execute_agent_task`.
2. The executor merges the registry default configuration with the overrides, creates the agent through `AgentRegistry` and calls `agent.execute_task(task_data)`.
3. The agent analyses ERP data. For each issue it calls `AuditAgent.create_audit_finding`, which inserts an [Audit Finding](../reference/audit-finding.md) with `finding_status = Open`, `auto_generated = 1`, `ai_review_status = Pending` and `source_agent` set to the agent class name.
4. The executor writes an [Agent Execution Log](../reference/agent-execution-log.md), commits, and, when the result contains findings, queues `mkaguzi.agents.ai_reviewer.review_agent_findings`.
5. The reviewer asks the configured language model for a second opinion and stores it in the AI fields of each finding. It never changes `risk_rating`. If the model's severity suggestion differs and `severity_mismatch_notify` is on, it emails and sends an SMS to the roles in `mismatch_notification_roles`.
6. A person reviews the finding and moves it through the Audit Finding Closure workflow. See [Findings and corrective actions](../workflows/findings-and-corrective-actions.md) and [AI finding assistant](../workflows/ai-finding-assistant.md).

### Monitoring rule to Anomaly Alert

1. The hourly job `mkaguzi.api.continuous_monitoring.run_all_due_rules` runs every enabled [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) whose **Next Run** has passed or is empty.
2. Each rule type (Query Filter, Threshold, Duplicate, Missing Value, Date Range, Custom Method) returns candidate records. A record that already has an open exception for the same rule is skipped.
3. The engine inserts a [Monitoring Exception](../reference/monitoring-exception.md) and, when the rule asks for it, an [Anomaly Alert](../reference/anomaly-alert.md) through `raise_alert`, which skips an alert that is already open with the same type, source and description. See [Continuous monitoring](../workflows/continuous-monitoring.md).

## Agent framework

- **`AuditAgent`** (`agents/agent_base.py`) is an abstract class. A subclass implements `execute_task(task_data)` and returns a result dictionary. The base class provides `with_audit_defaults(task_data, with_dates)`, `default_company()` and `create_audit_finding(...)`, which inserts with `ignore_permissions=True` and returns `{name, severity}`. Valid finding categories are Control Deficiency, Non-Compliance, Inefficiency, Error, Fraud Indicator and Best Practice Opportunity; a type outside this list is matched by keyword and otherwise becomes Control Deficiency.
- **`AgentRegistry`** (`agents/agent_registry.py`) keeps a class-level dictionary keyed by lowercase type: `financial`, `risk`, `compliance`. Each entry holds the class path, a description, a category and a default configuration. The defaults are built when the module is first imported in a process, from Mkaguzi Settings. `load_from_db()` is meant to merge the `config_json` of active Agent Configuration records into those defaults; it runs on every Agent Configuration save and delete and on every Mkaguzi Settings save. The registry lives in the memory of one process and the code does not publish a reload to other processes. The scheduler and the manual-run API read the active Agent Configuration themselves (`_get_active_config_data` in `agents/scheduler.py`) and pass it to the executor as overrides.
- **`AgentExecutor`** (`agents/agent_executor.py`) creates a new agent object for every call, so agents carry no state between runs.
- **Task types** are fixed in each agent. Financial: `analyze_transactions`, `detect_fraud`, `reconcile_gl`, `analyze_journal_entries`, `duplicate_payment_check`, `benford_analysis`, `audit_sales_invoices`, `audit_purchase_invoices`, `audit_payment_entries`, `audit_journal_entries`. Risk: `predict_risks`, `assess_module_risks`, `adjust_thresholds`, `aggregate_risks`, `assess_financial_risk`, `assess_hr_risk`, `assess_inventory_risk`. Compliance: `verify_compliance`, `identify_gaps`, `get_compliance_status`, `generate_compliance_report`. An unknown task type returns `{status: error, error: "Unknown task type: <type>"}`.

> **Unverified:** `load_from_db()` compares the stored **Agent Type** (`Financial`, title case) with the lowercase registry keys. Read from the code, the merge matches no entry and the registry defaults stay as built at import. Not run.

**Notes.** The **Agent Type** of an Agent Configuration offers Financial, Risk and Compliance, and the type of an Agent Execution Log offers Financial, Risk, Compliance and Unknown; the executor writes `Unknown` for any other type. The quarterly job and the default tasks are defined per those three types. [Agents and Ollama](../workflows/agents-and-ollama.md) describes the user side.

## AI provider

`AIProviderFactory` (`ai/provider_factory.py`) registers two provider names, `ollama` and `ollama_cloud`, both served by `OllamaClient`. An unknown name falls back to `ollama_cloud` and logs a warning. `chat_completion` tries the configured model and then each fallback model in order. It returns the reply text, or a string starting with `[AI_ERROR] ` when every model failed. The reviewer and the Finding Assistant treat that prefix as a failure. Provider settings are in [Mkaguzi Settings](../getting-started/mkaguzi-settings.md).

## Configuration and seed data

- **Install.** `after_install` seeds workflow states, the nine audit roles, finding templates, audit test templates, report templates, compliance requirements, Ollama models, default agent configurations, monitoring rules and assignment rules. `before_migrate` repeats the workflow-state and role seeding. Details are in [Hooks and events](./hooks-and-events.md).
- **Fixtures.** `fixtures/` holds the Custom Fields on Audit GL Entry (`engagement_reference`, `sampling_strategy`), 10 Email Templates and 7 Notifications, all synced on `bench migrate`.
- **Workflows.** `importable_doctypes = ["Workflow"]` makes `bench migrate` import each `<module>/workflow/<name>/<name>.json`.
- **Personal data.** `user_data_fields` is not set: audit records are retained, and the app does not register itself with the Frappe personal-data deletion flow.

## Where to read next

- [Hooks and events](./hooks-and-events.md): every hook, scheduler entry and install step.
- [API reference](./api-reference.md): whitelisted methods by area.
- [Extending Mkaguzi](./extending-mkaguzi.md): how to add an agent, an audited DocType, a monitoring rule or a report.
- [Scheduled jobs](../administration/scheduled-jobs.md): the same schedule from the administrator's side.
