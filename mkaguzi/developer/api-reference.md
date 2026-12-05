---
title: API reference
order: 30
---

This page lists the whitelisted methods of the Mkaguzi app, grouped by area. A method is callable at `/api/method/<dotted path>`. The tables give the arguments, the permission check the method applies and what it returns. Read [Architecture](./architecture.md) for how the methods fit together and [Extending Mkaguzi](./extending-mkaguzi.md) for recipes.

## Calling a method

None of the methods sets `allow_guest`, so every call needs a logged-in user. Pass arguments as form fields or as a JSON body. The result is under the key `message`. A failed permission check returns the standard Frappe permission error (HTTP 403).

Authenticate a script with an API key and secret of a user (**User** > **API Access** > **Generate Keys**):

```bash
curl -X POST "https://your-site.example.com/api/method/mkaguzi.api.risk.get_top_risks" \
  -H "Authorization: token <api_key>:<api_secret>" \
  -H "Content-Type: application/json" \
  -d '{"limit": 5}'
```

From the Desk, use `frappe.call`:

```javascript
frappe.call({
  method: "mkaguzi.api.risk.get_top_risks",
  args: { limit: 5 },
  callback: (r) => console.log(r.message),
});
```

Notes that apply to every table:

- **Dotted path.** Each table starts with a prefix. The method name is added to it. Paths of DocType methods follow the file path, for example `mkaguzi.risk.doctype.anomaly_alert.anomaly_alert.create_anomaly_alert`.
- **Permission.** "read on X" means the method calls `frappe.has_permission("X", "read", throw=True)`. "none inside" means the method makes no explicit check; it then relies on the permission checks of the Frappe calls it makes (`frappe.get_list`, `get_doc`, `save`), or on none at all. Treat such methods as available to any logged-in user.
- **Response shape.** Methods built on `APIResponseBuilder` return `{success, data, timestamp}` (plus `message` and `meta` when given) and `{success: false, error, timestamp, error_code?, details?}` on failure. A paged response has `{success, data, pagination: {total, page, page_size, total_pages, has_next, has_prev}, timestamp}`. Other methods return plain lists or dictionaries, as shown per method.
- **Document methods.** Methods that take `self` (`start_engine`, `stop_engine`, `run_diagnostic_check` on Security Analytics Engine) are called on a document (for example `frm.call` in a form script), not through `/api/method`.
- **Verification.** Entries marked `> **Unverified:**` were read from the source and not run on a site.

## Platform, integration and settings

### `mkaguzi.api.audit_api`

The module functions delegate to one shared `AuditAPI` object. The class also has a method `get_audit_trail(self, ...)`; only the module function is the API path.

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `get_system_status` | none | read on Audit Program | `{timestamp, overall_status, modules, alerts, metrics}`. `overall_status` is `healthy`, `warning` or `error`. Each module entry is `{status, message, table_count, recent_activity, last_check}`. A count of 0 for Audit GL Entry, Audit Doctype Catalog or Audit Test Template gives the warning `No data found - module may need initialization`. `metrics` is cached for 300 seconds. |
| `run_integrity_check` | `check_type='full'` (`full`, `data`, `config`), `target_module=None` | create on Audit Integrity Report | The check list, a summary of `passed`, `failed`, `warnings`, `total`, and `overall_status` (`Passed` when no check failed). Inserts an [Audit Integrity Report](../reference/audit-integrity-report.md) with one result row per check. |
| `get_audit_dashboard` | `period='30'`, `module=None` | read on Audit Program | `{period, summary, charts, alerts, recent_activity}`; `summary` is cached for 600 seconds, `recent_activity` holds at most 10 items. |
| `sync_all_modules` | `force_sync=False` | write on Module Sync Status | One result per tracked module. A module synced within the last hour returns `{status: 'skipped', message: 'Recently synced'}` unless `force_sync` is true. |
| `get_audit_trail` | `doctype=None`, `docname=None`, `limit=100`, `start=0` | read on Audit Trail Entry | A paged response of [Audit Trail Entry](../reference/audit-trail-entry.md) rows. On an exception: `{success: false, error: 'Failed to retrieve audit trail', error_code: 'AUDIT_TRAIL_ERROR'}`. |
| `update_dashboard_data` | `module=None` | read on Audit Program | Refreshes the cached counts for `audit_trail`, `discovery`, `templates`; another module returns status `not_implemented`. |
| `send_notification` | `notification_type`, `recipients`, `data` | read on Audit Finding | Sends a plain-text email with `frappe.sendmail` to the listed addresses. `notification_type` is `finding_created`, `audit_completed`, `integrity_check_failed` or any other string. Returns `{status: 'success', notification_type}` or `{status: 'error', message}`. |
| `clear_cache` | `pattern=None` | read on Audit Program | Deletes the cache keys that start with `mkaguzi:` followed by `pattern`, or all `mkaguzi:` keys. Returns `{success: true, message: 'Cache cleared'}`. |

> **Unverified:** `get_audit_dashboard` queries use column names that are not fields of the DocTypes as shipped (`doctype_name` on Audit GL Entry; `status`, `reported_date` and `reported_by` on Audit Finding; `execution_date` and `overall_status` on Audit Integrity Report; `last_sync` on Module Sync Status). Where a query fails, the affected figure is omitted or zero.

> **Unverified:** `sync_all_modules` writes `last_sync`, `sync_status` (`success`, `skipped`, `error`), `error_message` and `sync_details` to [Module Sync Status](../reference/module-sync-status.md). That DocType defines Last Sync Date, the statuses Never Synced, Success, Failed, In Progress and Partial Success, Last Sync Errors and a required Sync Type.

### Other platform modules

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `mkaguzi.api.email_digest.send_weekly_digest` | none | none inside; scheduled Monday 07:00 | Sends the weekly digest to every enabled user with the role Audit Manager or Chief Audit Executive. Returns `{sent, errors, recipients}`. |
| `mkaguzi.api.ai.test_ollama_connection` | none | read on Mkaguzi Settings | The configured provider's `test_connection()` result, `{success, ...}`. Used by the **Test AI Connection** button on [Mkaguzi Settings](../reference/mkaguzi-settings.md). |
| `mkaguzi.integration.discovery.discover_doctypes` | none | write on Audit Doctype Catalog, else `Not permitted` | Catalogs every non-child DocType except Audit Doctype Catalog. Returns `{success, discovered, failed}`; publishes realtime progress. |
| `mkaguzi.integration.discovery.get_discovery_stats` | none | none inside | Catalog totals: `total_cataloged`, enabled count, last discovery time. |
| `mkaguzi.integration.discovery.enable_audit_for_doctype` | `doctype_name`, `enable=1` | write on Audit Doctype Catalog, else `Not permitted` | Sets the audit switch of the catalog entry and returns the result. |
| `mkaguzi.integration.analyzer.analyze_audit_data` | `filters=None` (`doctype`, `user`, `action`, `risk_level`), `date_range=None` | read on a DocType named `Audit Trail`, else `Not permitted` | Pattern analysis, user behaviour, risk analysis, anomalies, compliance gaps and recommendations from up to 10,000 Audit Trail Entry rows. With no data: `{"message": "No audit data found for the specified criteria"}`. |
| `mkaguzi.integration.analyzer.generate_audit_report` | `report_type` (`risk`, `activity`, `compliance`, `anomaly`), `filters=None`, `date_range=None` | as above | A structured report built from the analysis. |
| `mkaguzi.integration.analyzer.get_audit_insights` | `time_period='30_days'` (`7_days`, `30_days`, `90_days`; other values behave as `30_days`) | as above | Summary insights for the period. |
| `mkaguzi.integration.templates.get_audit_templates` | none | none inside | The template catalogue (Financial, Payroll, HR, Inventory, Procurement, Access). |
| `mkaguzi.integration.templates.create_program_from_template` | `category`, `engagement_name=None` | create on Audit Program | `{success, ...}` or `{success: false, error}`. |
| `mkaguzi.integration.templates.customize_audit_template` | `category`, `customizations` | none inside | The named template with the customisations applied. Nothing is saved. |
| `mkaguzi.integration.templates.save_custom_template` | `template_data` | create on Audit Test Template | Saves a custom template. |
| `mkaguzi.integration.templates.validate_template_config` | `template_data` | none inside | A validation result. Messages: `Template name is required`, `Template category is required`, `At least one test is required`, `Test N: Name is required`, `Test N: Type is required`, `Test N: Doctypes are required`, `Test N: Invalid frequency`, `Test N: Invalid risk level`. |
| `mkaguzi.controllers.integration_controllers.get_integration_status` | none | none inside | `financial`, `hr`, `inventory`, `access_control`, each `{count, pending_reviews, status}` (`Active` when the count is above 0), plus `last_sync` and `sync_health`. `sync_health` is `Healthy` unless an exception occurs; it does not inspect data. Failure throws `Failed to get integration status`. |

> **Unverified:** `get_discovery_stats` and `enable_audit_for_doctype` use a field named `is_audit_enabled`; [Audit Doctype Catalog](../reference/audit-doctype-catalog.md) defines **Is Active**.

> **Unverified:** the three `analyzer` functions check permission on a DocType named `Audit Trail`. The app defines Audit Trail Entry and no DocType named Audit Trail, so the check applies to whatever DocType of that name exists on the site.

> **Unverified:** `create_program_from_template` reads the time with `now().strftime(...)`. `frappe.utils.now()` returns a string, so on a standard site the call returns `{success: false, error: ...}`. It also writes `audit_category`, `template_used`, `status` and `test_procedures`, which are not fields of [Audit Program](../reference/audit-program.md) as shipped. `save_custom_template` writes `tests` and `is_custom`, which are not fields of [Audit Test Template](../reference/audit-test-template.md).

### DocType methods of the platform family

| Dotted path | Arguments | Permission | Returns |
|---|---|---|---|
| `mkaguzi.integration.doctype.audit_trail_entry.audit_trail_entry.get_audit_trail_entries` | `doctype`, `document_name`, `limit=100` | none inside | Entries of one source document, newest first. |
| `...audit_trail_entry.get_high_risk_entries` | `limit=50` | none inside | Entries with Risk Level High or Critical and Status Open. |
| `...audit_trail_entry.mark_as_reviewed` | `entry_name` | write on Audit Trail Entry, else `You don't have permission to update Audit Trail Entries` | Sets Status to Reviewed. |
| `mkaguzi.mkaguzi.doctype.audit_doctype_catalog.audit_doctype_catalog.get_catalog_summary` | none | read on Audit Doctype Catalog, else `Not permitted` | `{total_active, total_inactive, categories, risk_levels}`. |
| `mkaguzi.mkaguzi.doctype.audit_integrity_report.audit_integrity_report.generate_integrity_report` | `report_type`, `audit_period`, `include_checks=None` | create on Audit Integrity Report | Name of the new report; error `Report generation failed: {0}`. |
| `...audit_integrity_report.get_report_templates` | none | none inside | The five report type descriptions. |
| `mkaguzi.mkaguzi.doctype.module_sync_status.module_sync_status.run_module_sync` | `module_name`, `sync_type` | write on Module Sync Status, else `Not permitted` | `{message, status, processed, failed}`; errors `Unknown sync type: {0}`, `Sync failed: {0}`. |
| `...module_sync_status.get_sync_dashboard` | none | read on Module Sync Status | Totals plus up to 10 `due_syncs`. |
| `mkaguzi.mkaguzi.doctype.data_period.data_period.get_active_data_periods` | `fiscal_year=None` | none inside | Submitted, active periods. |
| `...data_period.get_current_data_period` | none | none inside | The current open period, or nothing. |
| `...data_period.close_data_period` | `period_name` | write on Data Period (throws if missing) | `{success: true, message: 'Data Period closed successfully'}`. |
| `...data_period.reopen_data_period` | `period_name` | write on Data Period (throws if missing) | `{success: true, message: 'Data Period reopened successfully'}`. |
| `...data_period.create_fiscal_year` | `year`, `start_date`, `end_date` | create on Fiscal Year | `{success, message, name}`; `Fiscal Year already exists` or `Fiscal Year created successfully`. |
| `...data_period.create_period_type` | `name`, `description=""` | create on Period Type | `{success, message, name}`; `Period Type already exists` or `Period Type created successfully`. |

A leading `...` repeats the module path of the row above it.

### KPI endpoints used by number cards

Each returns one number and requires a logged-in user; there is no further check.

| Module | Methods |
|---|---|
| `mkaguzi.api.audit_kpis` | `audit_plan_completion_rate`, `finding_closure_rate`, `cap_on_time_rate`, `repeat_findings_rate`, `average_engagement_cycle_time`, `findings_per_engagement`, `risk_coverage_percentage` |
| `mkaguzi.api.auditor_utilization` | `auditor_avg_utilization_number`, `total_audit_hours_ytd_number`, `billable_hours_rate_number`, and `get_utilization(from_date=None, to_date=None, auditor=None)`, which returns one row per auditor (`auditor`, `billable_hours`, `non_billable_hours`, `total_hours`, `target_hours`, `utilization_percent`, `planning_hours`, `fieldwork_hours`, `reporting_hours`, `engagements_worked`) sorted by utilisation. The target is 1,720 hours a year, pro-rated over the period. |
| `mkaguzi.api.plan_variance` | `get_variance_report(plan_year=None)`, `plan_executed_rate(plan_year=None)`, `unplanned_audits_count(plan_year=None)`. A non-integer `plan_year` throws `plan_year must be a valid integer year, e.g. 2025`. |

The number cards that call them are described in [Number cards and charts](../administration/number-cards-and-charts.md).

## Agents and AI review

Several methods pass error text through `SecureErrorHandler.sanitize_error_message`. A message longer than 200 characters is cut to 200 characters plus `...`. A message that contains `password`, `token`, `secret`, `key`, `credential`, `ssn`, `credit_card`, `bank_account` or `pin` (any letter case, anywhere in the text) is replaced with `Error: Sensitive information redacted`. The full text goes to the Error Log. The workflow side is described in [Agents and Ollama](../workflows/agents-and-ollama.md) and [AI finding assistant](../workflows/ai-finding-assistant.md).

### `mkaguzi.agents.scheduler`

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `run_agent_manually` | `agent_type` (Financial, Risk or Compliance, any letter case), `task_type=None`, `task_data=None` (JSON string or object, merged over the default task; unreadable JSON is ignored) | create on Agent Execution Log | `{success, agent_type, task_type, status, result, error}`. `success` is true when the executor status is `success`. `result` is the agent's result and can itself hold `status: error`. Runs synchronously and writes one [Agent Execution Log](../reference/agent-execution-log.md). Errors: `No default task defined for <agent_type> agent`; other failures as a sanitised message logged under `Run Agent Manually Error`. |
| `run_all_agents` | `task_data=None` (overrides per type, for example `{"Financial": {"limit": 200}}`) | create on Agent Execution Log | `{success: true, message: "<n>/<m> agents executed successfully", results: {<Type>: {status, configuration_name, tasks_executed, task_results[]}}}`. Runs the default task of every type that has an active configuration. A type's `status` is `success` when its loop completed even if a task inside returned an error; read `task_results[].status`. |
| `get_agent_status` | none | none inside | `{active_agents, total_agents, active_configurations[], recent_executions[], system_status}`. `active_agents` counts logs with status Running; `total_agents` counts active configurations; `recent_executions` holds the 20 newest logs of the last 7 days; `system_status` is the fixed text `healthy`. |
| `test_agent` | `agent_type`, `task_type='analyze_transactions'`, `task_data=None` | create on Agent Execution Log | The `run_agent_manually` result. On failure returns `{success: false, error, agent_type, task_type}` instead of raising. |

Default tasks: Financial `{task_type: analyze_transactions, limit: 100}`, Risk `{task_type: assess_financial_risk, limit: 100}`, Compliance `{task_type: verify_compliance}`. The configuration used is the active [Agent Configuration](../reference/agent-configuration.md) of the type with the highest `priority` text value, or the registry default when none is active. Side effects of a run: one execution log, the Audit Findings the agent creates and a queued AI review job.

Not whitelisted: `run_quarterly_agents()` (the cron job) runs, for each type that has an active configuration, Financial `analyze_transactions` then `detect_fraud`; Risk `assess_financial_risk` then `predict_risks`; Compliance `verify_compliance`. Its limits come from Mkaguzi Settings (`financial_task_limit` 1000, `fraud_detection_limit` 500, `risk_assessment_limit` 100, `risk_prediction_days` 30). A type without an active configuration is not run.

### `mkaguzi.api.agents`

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `get_available_agents` | none | none inside | List of `{agent_type, category, description, class_path, has_active_config}` from the registry. `agent_type` values are the lowercase registry keys. |
| `get_agent_tasks` | `agent_type` (any letter case) | none inside | List of `{task_type, description, parameters[]}` for `financial`, `risk` or `compliance`; an empty list otherwise. The list is a fixed catalogue: the `audit_*` financial tasks and the other Risk and Compliance tasks the agents accept are not in it. |
| `execute_agent` | `agent_type`, `task_type`, `task_data=None` | create on Agent Execution Log | The `run_agent_manually` result, after inserting a second Agent Execution Log with `duration_seconds` 1 and an `execution_summary`. |
| `run_all_agents_background` | `task_data=None` (accepted, not used) | create on Agent Execution Log | `{success: true, job_id, message: "All agents execution started in background"}`. Enqueues `mkaguzi.agents.scheduler.run_sunday_midnight_agents` on the `long` queue with a 3600 second timeout. |
| `get_agent_executions` | `limit=20`, `agent_type=None` (matched in title case), `status=None` | none inside; uses `frappe.get_all`, which does not apply user permissions | List of `{name, agent_type, task_type, task_name, status, duration_seconds, findings_generated, creation}`, newest first. |
| `get_agent_execution_details` | `execution_id` | none inside | `{name, agent_type, task_type, task_name, status, start_time, end_time, duration_seconds, input_data, output_data, execution_summary, findings_generated, finding_ids[], created, modified}`. The three JSON fields are parsed into objects (empty object when blank); `finding_ids` is split on commas. |
| `cancel_agent_execution` | `execution_id` | write on Agent Execution Log | `{success: true, message: "Agent execution cancelled"}`. Throws `Can only cancel Pending or Running executions` for other statuses. Sets the status to Cancelled; no running process is stopped. |

> **Unverified:** `execute_agent` compares `agent_type.title()` (for example `Financial`) with the lowercase `agent_type` values of `get_available_agents`. Read from the source, it throws `Unknown agent type: <agent_type>. Available: <list>` for every value. Use `run_agent_manually`.

> **Unverified:** `run_all_agents_background` enqueues `mkaguzi.agents.scheduler.run_sunday_midnight_agents`, and `mkaguzi.agents.scheduler` defines no function with that name, so the queued job has nothing to run. Use `mkaguzi.agents.scheduler.run_all_agents`, which runs synchronously.

### Agent Execution Log and Agent Configuration controllers

Prefix `mkaguzi.audit.doctype.agent_execution_log.agent_execution_log` and `mkaguzi.audit.doctype.agent_configuration.agent_configuration`. None applies an explicit permission check; errors are sanitised messages.

| Method | Arguments | Returns |
|---|---|---|
| `agent_execution_log.get_agent_execution_logs` | `filters=None` (JSON or object with `agent_type`, `agent_id`, `status`, `task_type`), `limit=50`, `offset=0` | `{logs: [{name, agent_id, agent_type, agent_name, task_type, task_name, status, start_time, end_time, duration_seconds, total_findings, critical_findings, records_processed, error_occurred}]}`, newest first. |
| `agent_execution_log.get_agent_execution_stats` | `agent_type=None`, `days=30` | `{total_executions, status_breakdown, agent_type_breakdown, average_duration, total_findings_generated, period_days}`. The agent type breakdown ignores the `agent_type` filter. |
| `agent_execution_log.retry_agent_execution` | `log_name` | `{success, message: "Agent execution retried successfully", result}`. Errors `Only failed executions can be retried`, `Maximum retry attempts reached`. Increments `retry_count`, re-runs the type with the stored `input_data` and no configuration, and writes a new log. |
| `agent_execution_log.cancel_agent_execution` | `log_name` | `{success: true, message: "Agent execution cancelled successfully"}`. Error `Only Pending or Running executions can be cancelled`. Publishes the realtime event `agent_execution_cancelled`. A separate endpoint from `mkaguzi.api.agents.cancel_agent_execution`. |
| `agent_configuration.get_agent_config` | `agent_type` | The merged configuration of the active configuration with the highest `priority` text value (`config_json` keys plus the timeout, memory, CPU, concurrency, logging and notification fields when set), with `configuration_name` and `name`; the registry default when none is active. |
| `agent_configuration.get_all_agent_configurations` | none | List of `{name, agent_type, configuration_name, is_active, priority, execution_schedule, timeout_seconds, modified}`. |
| `agent_configuration.get_agent_config_schema` | `agent_type` | `{agent_type, default_config, description, available_parameters}`, or `{error: "Unknown agent type"}`. |
| `agent_configuration.test_agent_config` | `config_name` | `{valid, configuration_name, agent_type, merged_config, message, agent_class}`; `valid` is false with `Agent class not found` when the class is not in the registry. It validates and does not run the agent. |

### AI review and provider

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `mkaguzi.agents.ai_reviewer.rerun_ai_review` | `finding_name` | write on Audit Finding, else `Not enough permissions to trigger AI review` | Nothing. Enqueues `mkaguzi.agents.ai_reviewer.review_single_finding` (queue `long`, timeout 300 seconds) and shows `AI review queued for finding <finding_name>`. The job writes to the finding with permission checks bypassed. |
| `mkaguzi.api.ai.test_ollama_connection` | none | read on Mkaguzi Settings | Success `{success: true, message: "Ollama connected at <base_url> (model: <model>)", data}`; failure `{success: false, error}`. Sends one chat request with `max_tokens` 8 to the first configured model. |

Background code that is not callable over HTTP: `review_agent_findings(execution_log_name)` (queued by the executor; applies `min_severity_for_review`, then `max_findings_per_run`, default 20), `review_single_finding`, `AIFindingReviewer.review_finding`, `AIProviderFactory.get_provider(name=None)` and `get_client()`, and `OllamaClient`. The reviewer raises and records Failed on the finding for `AI Review is disabled` and `Ollama Cloud API key not configured`. Error texts from the client are `Model '<model>' not found at <url>.`, `Ollama error (HTTP <code>): <detail>`, `Cannot connect to Ollama at <url>.` and `Ollama timeout for model <model>.`, returned to callers as a string that starts with `[AI_ERROR] `. Prompt limits: each text field is cut to 2000 characters after HTML is stripped; if the total exceeds 10,240 characters every field is cut to 500.

The client reads its base URL from `ollama_base_url`, else the environment variable `OLLAMA_BASE_URL`, else the default (`https://ollama.com` or `http://localhost:11434`); the cloud key from `ollama_api_key`, else `OLLAMA_API_KEY`. Models are tried in the order `ollama_model` (default `kimi-k2`), the `ollama_fallback_models` rows, then, for the local provider, the models found at `/api/tags`. Requests go to `/v1/chat/completions` (not streamed, 180 second timeout) and, on empty content, to `/api/chat`.

### Agent Reports page

`mkaguzi.page.agent_reports.agent_reports.get_execution_report(execution_id)` returns `{name, agent_type, task_name, task_type, status, start_time, end_time, duration_seconds, findings_generated, execution_summary, output_data, input_data}`. The last three keys appear only when the log field is not empty and hold the parsed JSON, or `{raw: <text>}` when the text is not JSON. No explicit permission check. On error it logs `Get Execution Report Error` and throws the error text.

## Security frameworks

The module-level functions below catch exceptions and return `{success: false, error: <exception text>}`; the text is not passed through the sanitiser. Prefix `mkaguzi.security.doctype.<doctype>.<doctype>`. The DocTypes are [Advanced Security Framework](../reference/advanced-security-framework.md), [Data Privacy Framework](../reference/data-privacy-framework.md) and [Security Analytics Engine](../reference/security-analytics-engine.md); the user side is in [Security and privacy frameworks](../workflows/security-and-privacy-frameworks.md).

| Method | Arguments | Returns and behaviour |
|---|---|---|
| `advanced_security_framework.activate_security_framework` | `framework_id` | Sets the status to Active. `{success: true, message: "Security framework activated successfully"}`. |
| `advanced_security_framework.detect_security_threat` | `framework_id`, `threat_type` (`anomaly`, `intrusion`, `unauthorized_access`, `data_breach`), `data` (JSON string) | `{success: true, threat_detected, response_action}`. An unknown type gives `threat_detected: false`, response `monitor`. Raises an [Anomaly Alert](../reference/anomaly-alert.md) through `raise_alert` (severity High for `anomaly`, Critical otherwise) and sends the email `Security Alert: <Threat Type>`. |
| `advanced_security_framework.encrypt_sensitive_data` | `framework_id`, `data` | write on the framework. `{success: true, encrypted_data}`. The key is generated for that call. |
| `advanced_security_framework.decrypt_sensitive_data` | `framework_id`, `encrypted_data` | write on the framework. Succeeds only for a value encrypted by the same document instance; otherwise `{success: false, error}`. |
| `advanced_security_framework.get_security_metrics` | `framework_id` | `{success, security_score, threat_level, compliance_score, metrics}`. Threat level: 80 and above Low, 60 to 79 Medium, 40 to 59 High, below 40 Critical. |
| `data_privacy_framework.handle_data_subject_request` | `framework_id`, `request_type`, `data_subject_id`, `request_data=None` | `{success: false, error}` with `Personal data collection is not implemented` (access, portability), `Personal data rectification is not implemented`, `Personal data erasure is not implemented`, `Stopping processing is not implemented`, `Restricting processing is not implemented`. Rectification without data: `Rectification data is required`; other types: `Unknown request type: <type>`. |
| `data_privacy_framework.manage_data_consent` | `framework_id`, `data_subject_id`, `consent_type`, `action`, `scope=None` | Appends a consent record with user, IP address and timestamp. `{success: true, message: "Consent <action> recorded"}`. |
| `data_privacy_framework.report_data_breach` | `framework_id`, `breach_data` | Appends an entry to `breach_notification_log` (`status` `reported`, `authority_notified` false, `subjects_notified` false). `{success: true, breach_id}`. Sends no notification. |
| `data_privacy_framework.get_privacy_metrics` | `framework_id` | `{success, compliance_score, open_violations, resolved_violations, metrics}`. |
| `data_privacy_framework.detect_privacy_violation` | `framework_id`, `violation_type`, `data` | `violation_detected: false` with severity `unknown` for the four known types (`unauthorized_access`, `consent_violation`, `retention_violation`, `data_breach`) and `low` for any other. |
| `security_analytics_engine.process_real_time_analytics` | `engine_id` | Counts failed `Login` Activity Log entries of the last hour per user and raises a High Access Anomaly alert for users at or above `failed_login_threshold` (default 5). Returns nothing. |
| `security_analytics_engine.update_threat_intelligence` | `engine_id` | Runs the feed fetch and appends the result to `analytics_logs`. Returns nothing. |
| `security_analytics_engine.start_engine`, `stop_engine`, `run_diagnostic_check` | document methods | `start_engine` sets Active (`Security Analytics Engine started successfully`); `stop_engine` turns an Active engine into Suspended (`Security Analytics Engine stopped successfully`); `run_diagnostic_check` returns `{data_sources, analytics_models, threat_feeds, performance, timestamp}`. |

**Notes.** For access, portability, rectification, erasure, objection and restriction requests the Data Privacy Framework methods return the error messages shown above; carry out those requests in your own privacy process. `detect_privacy_violation` returns `violation_detected: false` for each supported type. `update_threat_intelligence` takes no external feed; add your own feed integration to record indicators. `report_data_breach` records the breach.

## Findings and reporting

### Finding Assistant (`mkaguzi.api.finding_assistant`)

The assistant drafts an [Audit Finding](../reference/audit-finding.md) in the five-part structure (condition, criteria, cause, consequence, recommendation). The user side is in [AI finding assistant](../workflows/ai-finding-assistant.md).

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `generate_finding_draft` | `audit_area` (required; the dialog sends an Audit Universe name), `observation` (required), `evidence_notes=None`, `engagement_reference=None` (added only when the engagement exists), `template_name=None` (a Finding Template), `severity='Medium'` (Critical, High, Medium, Low) | none beyond a logged-in session | An object with `finding_title`, `finding_category`, `risk_category`, `severity`, `risk_rating`, `condition`, `criteria`, `cause`, `consequence`, `recommendation` (HTML strings) and, if accepted, `engagement_reference`. Inserts nothing. |
| `create_finding_from_draft` | `draft_json` (JSON object string) | create on Audit Finding | The name of the new Audit Finding. Copies only `finding_title`, `finding_category`, `risk_category`, `risk_rating`, `severity`, `condition`, `criteria`, `cause`, `consequence`, `recommendation`, `engagement_reference` and `risk_area` (empty values dropped), sets `finding_status` to `Open`, and inserts with permissions applied. Errors: `Invalid draft JSON: {0}`, `Finding title is required`; a missing mandatory field raises the usual mandatory-field error. |
| `list_matching_templates` | `audit_area` (required), `finding_category=None` | none beyond a logged-in session | Up to 20 active Finding Templates, each `{name, template_name, finding_category, risk_category, description}`. When the category filter matches nothing and `audit_area` is not empty, it searches the template name and description with `LIKE`. The shipped dialogs do not call it. |

How `generate_finding_draft` builds the draft:

1. A template-based draft always runs. Without a template, `finding_category` is Control Deficiency and `risk_category` is Operational. The title is `<hint>: <first sentence of the observation, up to 80 characters>`. `risk_rating` equals `severity` (an unknown severity gives Medium). Each section starts from the template text, or from a built-in default; the condition adds `Observation:` and, if given, `Evidence:`. Using a template here does not change its `usage_count`.
2. When Mkaguzi Settings has `ai_enabled` checked, one synchronous request goes to the configured provider with `temperature` from the settings (0.3 when empty) and `max_tokens` from the settings (2048 when empty). The reply is parsed as JSON (a fenced reply is unwrapped). Only `condition`, `criteria`, `cause`, `consequence` and `recommendation` are taken from it, and only when not empty. The title, categories, severity and risk rating are never changed by the AI.
3. If the provider is unreachable, unconfigured or returns an error, the layer returns text that starts with `[AI_ERROR] `. That text is not JSON, so the template draft is returned unchanged and without an error message. Errors in the AI step are written to the Error Log as `finding_assistant LLM augmentation failed`. The response does not say whether the AI refined the draft.
4. There is no result cache and no quota. Each attempt has a 180 second timeout, inside the web request.

The dialogs are in `public/js/finding_assistant_dialog.js`: **AI Draft** (**Generate Draft**) and **Review Draft Finding** (**Create Finding**, **Back**). On the second dialog, `risk_rating` keeps the value from the draft; changing **Severity** there changes `severity` only. The Audit Area is not stored on the finding because the draft does not contain `risk_area`.

### Methods on the findings and reporting DocTypes

Prefix `mkaguzi.<module>.doctype.<doctype>.<doctype>`. Except where a permission is named, these methods apply no explicit check of their own; the document reads they make follow the standard Frappe rules.

| Method | Arguments | Returns |
|---|---|---|
| `findings...audit_finding.make_corrective_action_plan` | `source_name`, `target_doc=None` | An unsaved [Corrective Action Plan](../reference/corrective-action-plan.md) mapped from the finding. |
| `findings...audit_finding.get_finding_summary` | `engagement=None` | `{total, by_status, by_risk, by_category}`; an empty object without an engagement. |
| `findings...corrective_action_plan.get_plan_summary` | `finding=None` | `{total, by_status, by_priority, avg_completion}`. |
| `findings...finding_template.apply_finding_template` | `template_name`, `finding_doc=None` | The finding with the template text applied; not inserted. A missing template raises the usual not-found error. |
| `findings...finding_template.get_template_suggestions` | `finding_category=None`, `risk_category=None` | Up to 10 active templates, by usage. |
| `findings...finding_template.create_common_finding_templates` | none | Names of the starter templates created. |
| `findings...follow_up_tracker.create_follow_up_tracker` | `finding_name` | An unsaved [Follow-up Tracker](../reference/follow-up-tracker.md) for the finding (type Corrective Action Monitoring, frequency from the finding or Quarterly, status Active). Error `Follow-up tracker already exists for this finding`. |
| `findings...follow_up_tracker.get_overdue_trackers` | none | Active trackers whose next due date is before today: `name`, `tracker_id`, `audit_finding`, `finding_title`, `next_due_date`, `responsible_person`. Uses `frappe.get_all`, which does not apply user permissions. |
| `findings...follow_up_tracker.get_tracker_summary` | none | `{total, by_status, by_type, by_current_status, overdue}`. |
| `audit...audit_report.refresh_findings` | `report_name` | `{key_findings, detailed_findings}` row counts. |
| `audit...audit_report.create_audit_report` | `engagement_name`, `report_type='Full Audit Report'` | An unsaved Draft [Audit Report](../reference/audit-report.md). |
| `audit...audit_report.get_report_summary` | `report_name` | Summary object. |
| `audit...audit_report.generate_report_pdf` | `report_name` | Sets the report to Finalized; no file is created. |
| `reporting...board_report.create_quarterly_board_report` | `quarter=None`, `year=None` | An unsaved Draft [Board Report](../reference/board-report.md). |
| `reporting...board_report.get_board_report_summary` | `report_name` | Summary object. |
| `reporting...board_report.generate_board_presentation` | `report_name` | A message only. |
| `reporting...board_report.get_quarterly_trends` | none | Q1 to Q4 series for the current year. |
| `reporting...report_template.get_default_template` | `template_type` | `{name, template_name}` or nothing. |
| `reporting...report_template.get_template_config` | `template_name` | Nested settings object. |
| `reporting...report_template.create_default_templates` | none | Creates the missing default templates. |
| `reporting...management_dashboard.get_dashboard_data` | `dashboard_name` | KPIs, charts and `last_updated`. |
| `reporting...management_dashboard.generate_chart_data` | `dashboard` (a [Management Dashboard](../reference/management-dashboard.md) document) | Chart data keyed `chart1`, `chart2` and so on. `get_dashboard_data` calls it with the loaded document; the method reads attributes of the document it receives. |
| `reporting...management_dashboard.refresh_dashboard` | `dashboard_name` | `{message, last_updated}`. |
| `reporting...management_dashboard.create_default_dashboards` | none | Creates the missing default dashboards. |
| `reporting...advanced_reporting_engine.execute_report_on_demand` | `report_id`, `filters=None`, `output_format='json'` | Formatted result or `{error}`. |
| `reporting...advanced_reporting_engine.execute_scheduled_report` | `report_id` | `{success, message}` or `{success: false, error}`. |
| `reporting...advanced_reporting_engine.create_standard_reports` | none | `{success, reports}`. |

In this table `findings...` stands for `mkaguzi.findings.doctype.<doctype>`, `audit...` for `mkaguzi.audit.doctype.<doctype>` and `reporting...` for `mkaguzi.reporting.doctype.<doctype>`; the `<doctype>` folder is the name before the method.

**Notes.** `generate_report_pdf` sets the status; attach the PDF to **Report File** yourself. `generate_board_presentation` returns a message; attach the slides to **Presentation Slides** yourself. The Finding Overdue and CAP Overdue emails come from the daily processing of the Notifications ([Hooks and events](./hooks-and-events.md)); findings, corrective action plans and follow-ups are handled there rather than by a scheduled job of the app.

## Risk and monitoring

The workflow side is in [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md), [Risk appetite and indicators](../workflows/risk-appetite-and-indicators.md) and [Continuous monitoring](../workflows/continuous-monitoring.md).

### `mkaguzi.api.risk`

Impact values are Low 1, Medium 2, High 3, Critical 4. Likelihood values are Low 1, Medium 2, High 3, Very High 4. Ratings are mapped to the document scale by turning Critical into Very High.

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `calculate_risk_score` | `entity_id`, `risk_factors` (JSON string or list of `{name, impact, likelihood, weight}`; defaults Medium, Medium, 1.0; an unknown label counts as 2) | read on Risk Assessment | `{entity_id, overall_score, risk_rating, risk_color, factor_scores, total_factors}`. Factor score = impact x likelihood x weight. Overall score = sum of factor scores / sum of (16 x weight) x 100, two decimals. Rating: 75 or more Critical, 50 or more High, 25 or more Medium, otherwise Low. Changes nothing. |
| `get_risk_matrix` | none | none inside | `{likelihood_levels, impact_levels, matrix}`. Likelihood Very Low to Very High; impact Insignificant to Catastrophic; each cell has a score of 1 to 25 and a rating (20 or more Critical, 12 or more High, 6 or more Medium, otherwise Low). |
| `aggregate_risks_by_entity` | `auditable_entity=None` | read on Risk Assessment | Register rows grouped by auditable entity (`Unassigned` when blank), with total, critical, high, medium and low counts, the average `residual_risk_score` and a summary. |
| `get_risk_trends` | `period_days=90` | read on Risk Assessment | `{trends, period_days}`; each entry groups assessments by date with the average overall score and counts per bucket (`critical`, `high`, `medium`, `low`). |
| `get_top_risks` | `limit=10` | read on Risk Assessment | Risk Register rows by `residual_risk_score` descending: `assessment`, `risk_title`, `auditable_entity`, `residual_risk_score`, `residual_risk_rating`, `risk_owner`. |
| `create_risk_assessment` | `assessment_name`, `risk_factors`, `assessment_type='Traditional'`, `assessment_period='Ad-hoc'`, `fiscal_year=None` (default: the fiscal year of today) | create on Risk Assessment | `{success, message: "Risk Assessment created successfully", name, risk_score}`. Inserts one register row per factor (`risk_id` R1, R2, ..., `risk_category` default Operational). |
| `update_risk_assessment` | `assessment_id`, `risk_factors=None`, other fields as keyword arguments (set only when the field exists on the DocType) | write on Risk Assessment | `{success, message: "Risk Assessment updated successfully", name}`. Passing `risk_factors` replaces the overall fields and the register rows. |
| `get_risk_assessment_summary` | none | read on Risk Assessment | `total_assessments`, `critical_count`, `high_count`, `medium_count`, `low_count`, `average_score`. |
| `get_appetite_status` | none | none inside | `{framework_status, overall_appetite, summary {Within Appetite, Approaching Limit, Breached}, statements[], total_statements}`. Each statement has `category`, `appetite_level`, `statement`, `threshold`, `current`, `breach_status`, `owner`. |
| `update_current_exposure` | `category`, `exposure` | write on Risk Appetite Framework | `updated` or `not_found`. Error `category is required`. Updates the first statement of the category and saves the framework, which recalculates the breach status. |
| `get_heatmap_data` | `fiscal_year=None` | none inside | `{grid, likelihood_levels, impact_levels, total, skipped, summary}`. Places Risk Register rows of Risk Assessments that are not cancelled on a 5 by 5 grid by `likelihood_score` and `impact_score`; rows outside 1 to 5 are counted as `skipped`. Severity per item uses the product: 16 or more critical, 9 or more high, 4 or more medium, otherwise low. Used by the [Risk Heatmap](../reports/risk-heatmap.md) page. |
| `get_audit_candidates` | `min_score=0.0`, `limit=50`, `fiscal_year=None` | none inside | List of `{name, auditable_entity, entity_type, inherent_risk_rating, residual_risk_rating, control_environment_rating, last_audit_date, audit_frequency, months_since_last_audit, anomaly_count, composite_score, audit_priority}`. The score is described on [Risk-based audit candidates](../reports/risk-based-audit-candidates.md). |
| `suggest_annual_plan_items` | `fiscal_year`, `target_count=20` | none inside | The first `target_count` of the top 200 candidates, after removing entities already on Annual Audit Plan Item rows whose parent name contains the fiscal year. Same row format as above. |

> **Unverified:** `get_audit_candidates` accepts `fiscal_year` and does not use it in the calculation.

### `mkaguzi.api.continuous_monitoring` and `mkaguzi.api.audit_universe_refresh`

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `continuous_monitoring.run_all_due_rules` | none | write on Continuous Monitoring Rule (the scheduler runs as Administrator) | `{rules_run, exceptions_created, errors}`. Runs every enabled rule whose `next_run` is due or blank. A failing rule is logged as `CMR run failed: {0}` and counted; the others still run. Scheduled hourly. |
| `continuous_monitoring.run_rule` | `rule_name` | write on Continuous Monitoring Rule | `{rule, exceptions_created}`. Errors `rule_name must be a non-empty string`, `Rule {0} is disabled`. Creates a [Monitoring Exception](../reference/monitoring-exception.md) for each flagged record that has no open exception (New, Under Review or Confirmed) from the same rule, raises an [Anomaly Alert](../reference/anomaly-alert.md) for each when `auto_create_anomaly_alert` is on, then sets `last_run`, `last_exception_count` and `next_run`. |
| `continuous_monitoring.get_rule_status` | `rule_name` | none inside | `{name, rule_name, enabled, last_run, next_run, last_exception_count}`. Errors `rule_name must be a non-empty string`, `Rule {0} not found`. |
| `audit_universe_refresh.refresh_all_universe_records` | none | write on Audit Universe | `{total, updated, errors}`. Refreshes every active [Audit Universe](../reference/audit-universe.md) record with direct database writes (validation and hooks are skipped). Scheduled daily at 02:00. |
| `audit_universe_refresh.refresh_universe_record` | `name` | write on Audit Universe | `{changed: bool}`. The same updates for one record. |

Next run after `run_rule`: Hourly +1 hour, Daily +1 day, Weekly +7 days, Monthly +1 month, On Demand cleared, anything else +1 day. The refresh sets `last_audit_date` from the latest completed engagement of the entity, `next_scheduled_audit` from the audit frequency (3, 6, 12, 24 or 36 months), `control_environment_rating` from the count of High and Critical, non-false-positive alerts in the last 12 months (0 Strong, 1 to 5 Adequate, more than 5 Weak) and `inherent_risk_rating` from the highest inherent rating among the entity's Risk Register rows. It does not recalculate the residual risk fields.

Rule types, evaluated by `run_rule` (not whitelisted):

| Rule type | Selection | Exception details |
|---|---|---|
| Query Filter | Records matching `filter_json`, limit 500 | `matched_filters` |
| Threshold | Records where `threshold_field` compares true with the value, limit 500. Operators `==`, `!=`, `>`, `>=`, `<`, `<=`, `between` (JSON `[low, high]`), `in` (JSON list). `filter_json` is not applied. | `field`, `operator`, `threshold`, `actual_value` |
| Duplicate | `filter_json` applied, newest 2000 records, grouped by the combined `duplicate_fields`; every record in a group larger than one is flagged | `duplicate_fields`, `duplicate_key`, `duplicate_group` |
| Missing Value | Records where `threshold_field` is null or empty, `filter_json` applied, limit 500 | `missing_field` |
| Date Range | `threshold_field` is the date column. Default operator `between` with JSON `[start, end]`; otherwise `<`, `<=`, `>` or `>=` against one date. Limit 500. | `date_field`, `operator`, `range`, `actual_value` |
| Custom Method | Calls the function in `custom_method` with `rule=<rule>`; it must return a list of dictionaries with `source_doctype` (default the target DocType), `source_record` and `details`. A path outside `mkaguzi.` is rejected with `Custom Method '{0}' must start with '{1}' for security reasons`. | as returned |

Each exception is titled `<rule name> — <record>` (140 characters at most) with the rule's severity and status New. The alert description is `Auto-generated by Continuous Monitoring Rule {0}. Exception: {1}`. The alert type follows the rule's risk category: Financial to Financial Anomaly, Operational to Volume Anomaly, Compliance to Pattern Anomaly, IT to Access Anomaly, Fraud to Pattern Anomaly, Strategic to Predictive Alert, otherwise Pattern Anomaly.

### Anomaly detection and risk synchronisation

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `mkaguzi.risk.anomaly_detection_engine.detect_anomalies_api` | `data_source` (JSON string or object), `detection_method='statistical'` (`statistical`, `pattern_recognition`, `machine_learning`, `rule_based`), keyword options | none inside | `{success: true, anomalies, count, detection_method}` or `{success: false, error}`. An unknown method is reported as `Unknown detection method: {0}`. Defaults: `z_threshold` 3.0, `modified_z_threshold` 3.5, `ml_threshold` 0.6, `min_confidence` 60, `max_anomalies` 10. |
| `mkaguzi.risk.anomaly_detection_engine.analyze_audit_trail_anomalies` | `doctype=None`, `docname=None`, `time_window=30` | none inside | `{success, anomalies, alerts_created, analyzed_records}`. Reads up to 1000 recent Audit Trail Entry rows, runs `pattern_recognition` on their risk levels and calls `create_anomaly_alert` for each anomaly of confidence 70 or more. With no data: `{anomalies: [], message: 'No audit trail data found'}`. |
| `mkaguzi.risk.anomaly_detection_engine.create_anomaly_alert` | `alert_data` (JSON object) | as the DocType method below | Delegates to `anomaly_alert.create_anomaly_alert`. On failure the error is logged and nothing is returned. |
| `mkaguzi.risk.sync.process_audit_trail_event` | `docname` (an Audit Trail Entry), `event_type`, `event_data=None` | none inside | `{success: true}` or `{success: false, error}`. |
| `mkaguzi.risk.sync.get_monitoring_status` | none | none inside | Active monitors, registered controllers and indicators, `system_health`, `last_batch_update`, `total_indicators`, `active_indicators`, `total_alerts_today`. |
| `mkaguzi.risk.sync.trigger_batch_updates` | none | none inside | `{success: true, message: 'Batch updates completed successfully'}` or `{success: false, error}`. Recalculates indicator values and re-triggers real-time assessments, then records the time in System Settings. |
| `mkaguzi.risk.sync.analyze_system_anomalies` | `time_window=7` | none inside | `{success, summary {total_anomalies, total_alerts_created, time_window_days, analyzed_doctypes}, details}`. Runs `analyze_audit_trail_anomalies` for Journal Entry, Stock Entry, User and Employee. |

The four detection methods: `statistical` (z-score and modified z-score; needs 5 or more values), `pattern_recognition` (moving average and standard deviation; needs 10 or more points), `machine_learning` (a simplified isolation-style score; needs 10 or more features) and `rule_based` (default rules High Value Transaction `amount > 10000`, Unusual Frequency `frequency > 100`, Negative Value `value < 0`). Duplicates by index are dropped, results below `min_confidence` are removed and at most `max_anomalies` are returned. Any exception is logged and the method returns an empty list.

> **Unverified:** `analyze_audit_trail_anomalies` ignores `time_window`, and creates alerts with the type `Audit Trail Anomaly`, which is not an option of Anomaly Alert; the response lists only the alerts actually created.

**Notes.** `process_event` acts once your own code calls `start_monitoring` and registers controllers on the risk synchroniser; the app does not do this itself. The batch routine reads a source DocType, filter criteria and value field from Count, Sum and Average indicators; add those fields to [Risk Indicator](../reference/risk-indicator.md) for it to find indicators.

### Methods on the risk DocTypes

Prefix `mkaguzi.risk.doctype.<doctype>.<doctype>`, where `<doctype>` is the snake-case name before the method.

| Method | Arguments | Permission | Returns |
|---|---|---|---|
| `anomaly_alert.create_anomaly_alert` | `alert_data` (JSON) | create on Anomaly Alert | `{success, name, alert_id}` or `{success: false, error}`. |
| `anomaly_alert.get_alerts_summary` | `filters=None` | none inside | Totals, by type, the 10 most recent. |
| `anomaly_alert.bulk_resolve_alerts` | `alert_ids`, `resolution_notes` | none inside | Throws `Failed to resolve alerts` on failure. |
| `anomaly_alert.get_alert_effectiveness` | none | none inside | False-positive percentage, resolution percentage, average resolution hours. |
| `audit_universe.get_audit_universe_summary` | none | none inside | Counts by entity type and residual rating. |
| `risk_assessment.get_risk_heat_map` | `assessment_id` | none inside | The stored `risk_heat_map_data` JSON. |
| `risk_assessment.get_risk_trends` | `limit=12` | none inside | Date, overall score, overall rating, real-time score and trend direction of Approved assessments, newest first. |
| `risk_assessment.get_ml_insights` | `assessment_id` | none inside | The stored `ml_insights` JSON. |
| `risk_assessment.get_risk_forecasting` | `assessment_id` | none inside | The stored `risk_forecasting` JSON. |
| `risk_assessment.trigger_real_time_assessment` | `assessment_id` | none inside | `{success, real_time_score, trend_direction}` or `{success: false, error}`. Recalculates the real-time score, trend, linked alerts and ML insights, then saves. |
| `risk_assessment.get_assessment_dashboard_data` | `assessment_id` | none inside | `{assessment_info, risk_indicators, anomaly_alerts, ml_insights, forecasting}`. |
| `risk_indicator.calculate_indicator_value` | `indicator_name`, `data_source` | none inside | `{success, value, status}` or `{success: false, error}`. The built-in calculators return 0 until you extend them with your own calculation; see [Extending Mkaguzi](./extending-mkaguzi.md). |
| `risk_indicator.get_risk_dashboard_data` | `module=None` | none inside | Indicators, status summary, module summary, total. |
| `risk_indicator.bulk_update_indicators` | `indicator_ids` (JSON list), `updates` (JSON object keyed by indicator name) | none inside | `{success, updated_count}`; failure throws `Failed to update indicators`. |

The Financial Agent calls three analytics functions in `mkaguzi.api.analytics` that are not whitelisted: `duplicate_payment_detection(params)`, `benfords_law_analysis(params)` and `journal_entry_analysis(params)`. They take a `params` dictionary with `period` (a Data Period name) and optionally `company`.

## Planning and execution

The workflow side is in [Annual audit plan and calendar](../workflows/annual-audit-plan-and-calendar.md), [Engagement lifecycle](../workflows/engagement-lifecycle.md), [Audit programs and working papers](../workflows/audit-programs-and-working-papers.md), [Time tracking and utilization](../workflows/time-tracking-and-utilization.md) and [Testing and sampling](../workflows/testing-and-sampling.md).

### `mkaguzi.api.plan_variance`, `workpaper_templates` and `gl_sampling`

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `plan_variance.get_variance_report` | `plan_year=None` (empty: all plan years) | none inside; reads with `frappe.get_all`, which does not apply role permissions | List of rows with `status`, `audit_universe`, `audit_type`, `priority`, `planned_start_date`, `planned_end_date`, `planned_days`, `actual_start_date`, `actual_completion_date`, `budgeted_hours`, `actual_hours`, `hours_variance`, `day_delay`, `engagement`, `engagement_status`, `lead_auditor`, `annual_audit_plan`. Matches up to 500 planned audits to up to 1,000 engagements; a plan row matches the engagement whose Planned Audit Reference equals the plan row name, otherwise the first engagement with the same Audit Universe. Row status: Executed, In Progress, Cancelled, Delayed, Planned (no engagement) or Unplanned (no plan row). Errors are shown as `Failed to generate variance report: <reason>`. |
| `workpaper_templates.list_templates` | `audit_category=None` (Financial, HR, Inventory, Procurement, Access, General), `template_type=None` (Compliance Test, Substantive Test, Controls Test, Risk Assessment, Full Audit Program) | none inside | `name`, `template_name`, `template_type`, `audit_category`, `description` of Audit Test Templates with **Is Active** ticked, by template name. |
| `workpaper_templates.instantiate_workpaper` | `template_name`, `engagement_reference`, `title_suffix=None`, `assigned_to=None` | create on Working Paper | The name of the new [Working Paper](../reference/working-paper.md). Errors `Template {0} does not exist`, `Audit Engagement {0} does not exist`, `Template {0} is not active`. The title is the template name (plus ` — <suffix>`); the type is mapped (Substantive Test to Substantive Test, Compliance Test and Controls Test to Test of Controls, Risk Assessment to Risk Assessment, otherwise Other); the reference number is `WP-` plus eight random upper-case characters; Prepared By is `assigned_to` or the current user. |
| `gl_sampling.list_sampling_pools` | `engagement_reference`, `company=None`, `accounts=None` | none inside | `{total_entries, sampled_size, stats {max, mean, count_over_1m, count_over_100k}}`. The pool is the GL Entries between the engagement's Period Start and Period End that are not cancelled; statistics read at most 10,000 rows. |
| `gl_sampling.draw_sample` | `engagement_reference`, `strategy`, `sample_size=25`, `materiality_threshold=None`, `accounts=None`, `company=None`, `seed=None` (repeatable random draws), `analyzed_by=None` (an Agent Configuration) | create on Audit GL Entry | `{strategy, sample_size_requested, samples_created, engagement}`. Errors `Unknown sampling strategy: {0}`, `Agent Configuration '{0}' does not exist.`, `No Agent Configuration records found. Create an Agent Configuration before drawing GL samples.` Inserts one [Audit GL Entry](../reference/audit-gl-entry.md) per drawn GL Entry (Status Pending, Risk Score 0); a GL Entry already sampled for the same engagement is skipped. |
| `gl_sampling.clear_sample` | `engagement_reference`, `strategy=None` (all strategies) | delete on Audit GL Entry | The number of Audit GL Entry documents deleted. |

Strategies for `draw_sample`: `Random` (a random choice from up to 20,000 pool entries), `Stratified` (debit buckets 0 to 10,000, 10,000 to 100,000, 100,000 to 1,000,000 and 1,000,000 to 999,999,999, with `max(sample_size // 4, 1)` entries per bucket), `Judgmental` (debit above `materiality_threshold`, largest first), `High-Risk Account` (use `accounts` to name them) and `Period End` (the last 14 days before Period End, newest first). If the engagement and strategy fields are not available on Audit GL Entry, they are stored as the tag `ENG:<engagement>|STRAT:<strategy>` in Audit Remarks.

### Methods on the planning DocTypes

Prefix `mkaguzi.audit.doctype.<doctype>.<doctype>`, where `<doctype>` is the snake-case name before the method. None applies an explicit permission check unless stated.

| Method | Arguments | Returns and behaviour |
|---|---|---|
| `annual_audit_plan.create_engagements_from_plan` | `plan_name` | `{created: [names], skipped: [...]}`. Creates draft engagements from an Approved [Annual Audit Plan](../reference/annual-audit-plan.md) and emails the lead auditor of each. Errors `Engagements can only be created from an Approved plan`, `This plan has no planned audits to create engagements from`. |
| `annual_audit_plan.get_plan_summary` | `year=None` (current year) | Rows of `status`, `count`, `total_days`, `avg_utilization`. |
| `annual_audit_plan.get_resource_utilization` | `plan_id` | `{resources: [{name, available_days, allocated_days, utilization}], audits: [{universe, days, type, priority}]}`. |
| `audit_calendar.get_calendar_conflicts` | `start_date`, `end_date`, `auditor=None` | Calendar entries not Completed or Cancelled that overlap the range. |
| `audit_calendar.get_auditor_schedule` | `auditor`, `month=None`, `year=None` | The auditor's non-cancelled entries that start and end inside the month. |
| `audit_charter.get_active_charter` | none | The values of the Active [Audit Charter](../reference/audit-charter.md). |
| `audit_charter.amend_charter` | `source_name` | Creates the next charter version, marks the source Superseded and returns the new name. |
| `audit_engagement.get_engagement_summary` | none | Per Status of submitted engagements: `count`, `total_findings`, `high_risk_findings`, `avg_quality_score`. |
| `audit_engagement.get_team_utilization` | `engagement_id` | `{team_members: [{name, role, budgeted_hours, actual_hours, variance}], total_budgeted, total_actual}`. |
| `audit_program.create_program_from_template` | `template_name`, `engagement_name` | Copies a template program for the engagement. Error `Selected program is not a template`. |
| `audit_program.create_default_program_templates` | none | Creates the ten default templates; `{message: "Default templates created successfully"}`. |
| `audit_program.get_program_progress` | `program_id` | Progress counts of a program. |
| `audit_program.duplicate_program` | `source_program_id`, `new_name=None` (`<name> (Copy)`) | Copies a program as a non-template. |
| `audit_procedure.get_procedure_findings` | `procedure_id` | Findings linked to the procedure. |
| `audit_procedure.update_procedure_status` | `procedure_id`, `status`, `notes=None` | Changes the status with allowed moves. Error `Invalid status transition from {0} to {1}`. |
| `working_paper.get_working_papers_by_engagement` | `engagement_name` | Working papers of the engagement, newest first. |
| `working_paper.get_working_papers_by_procedure` | `procedure_name` | Working papers linked to the procedure, newest first. |
| `working_paper.create_working_paper_from_procedure` | `procedure_name` | Creates a working paper for the procedure's engagement and returns its name. |
| `working_paper.promote_findings_to_audit_finding` | `working_paper_name` | The list of new Audit Finding names. Error `This working paper has no inline findings to promote`. |
| `audit_time_log.get_engagement_time_summary` | `engagement_reference` | `total_hours`, `billable_hours`, `non_billable_hours`, `by_phase`, `by_auditor`, `log_count`. Error `Engagement Reference is required`. |
| `auditor_competency_profile.get_cpe_summary` | none | `total_auditors`, `compliant`, `deficit`, `approaching`, `profiles`. |

Prefix `mkaguzi.audit.doctype.audit_gl_entry.audit_gl_entry`:

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `get_gl_entry_details` | `gl_entry_name` | read on GL Entry | Posting date, account, debit and credit, voucher type and number, party, cost center, reference type and name. |
| `analyze_gl_entry` | `gl_entry_name`, `agent_config`, `anomaly_type=None` | create on Audit GL Entry | Creates an Audit GL Entry with Status Pending and Risk Score 50. `{success: true, message: "Audit GL Entry created successfully", audit_entry}`, or `{success: false, message: "Audit GL Entry already exists for this GL Entry", audit_entry}`. Error `GL Entry {0} does not exist`. |
| `bulk_analyze_gl_entries` | `gl_entries` (list), `agent_config` | create on Audit GL Entry | A list of `{gl_entry, success, message, audit_entry}`; failures are reported per entry. |
| `get_high_risk_audit_entries` | `threshold=70` | read on Audit GL Entry | Non-cancelled records with Risk Score at or above the threshold, highest first. |
| `get_audit_summary_by_account` | `from_date=None`, `to_date=None` | read on Audit GL Entry | Per account: `account`, `total_entries`, `total_risk_score`, `avg_risk_score`, `total_debit`, `total_credit`. |
| `update_audit_status` | `audit_entry_name`, `status` (Pending, Reviewed or Acknowledged; otherwise `Invalid status`), `remarks=None` | write on Audit GL Entry | `{success: true, message: "Audit status updated successfully"}`. |

## Governance and compliance

The workflow side is in [Compliance management](../workflows/compliance-management.md), [Committee, quality and external audit](../workflows/committee-quality-and-external-audit.md) and [Whistleblower and stakeholder feedback](../workflows/whistleblower-and-stakeholder-feedback.md). Arguments sent over HTTP arrive as strings, so send lists and objects as JSON.

### `mkaguzi.api.compliance` and the Compliance Check controller

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `mkaguzi.api.compliance.get_compliance_checks` | `filters=None` (JSON or dict; only `status`, `severity`, `compliance_requirement` are used), `page=1`, `page_size=50` (clamped to 1 to 500) | read on Compliance Check; the list uses `frappe.get_list`, so role and user permissions apply to the rows | `{checks, total_count, page, page_size, total_pages}`. Each row has `name`, `compliance_requirement`, `requirement_name`, `compliance_category`, `frequency`, `check_date`, `status`, `severity`, `due_date`, `completed_date`, `verified_by` and `days_until_due` (negative when past, `null` without a due date). Ordered by `due_date`; draft, submitted and cancelled checks are included. |
| `...compliance_check.get_compliance_requirement_details` | `requirement_name` | read on Compliance Requirement | `{description, control_reference, compliance_framework, compliance_frequency}`, taken from Description, Regulation Reference, Regulatory Body and Frequency. |
| `...compliance_check.create_compliance_check` | `compliance_requirement`, `agent_config` (an Agent Configuration name, stored in Verified By), `due_date=None` (today plus 30 days) | create on Compliance Check | `{success: true, message: "Compliance Check created successfully", check_name}`. The check has Check Date today, Status `Not Applicable` and Severity `Medium`. Error `Compliance Requirement {0} does not exist`. |
| `...compliance_check.get_pending_compliance_checks` | none | read on Compliance Check | `{name, compliance_requirement, check_date, due_date, status, severity}` for checks that are Non-Compliant, Partially Compliant or Not Applicable and not cancelled, by due date. |
| `...compliance_check.get_overdue_compliance_checks` | none | read on Compliance Check | The same shape and statuses, limited to checks whose due date is before today. |
| `...compliance_check.get_compliance_summary_by_framework` | none | read on Compliance Check | One object per framework (`Unassigned` when empty): `{framework, total_checks, compliant, non_compliant, partially_compliant, not_applicable, high_severity, medium_severity, low_severity}`. Cancelled checks are excluded. |
| `...compliance_check.update_compliance_status` | `check_name`, `status` (Compliant, Non-Compliant, Partially Compliant, Not Applicable), `findings=None`, `evidence=None`, `severity=None` (High, Medium, Low) | write on Compliance Check | `{success: true, message: "Compliance status updated successfully"}`. Sets Completed Date to today for Compliant or Partially Compliant when it is empty, then saves, so the DocType validations apply. Error `Invalid status`. |
| `...compliance_check.schedule_compliance_checks` | `requirement_names` (list), `agent_config`, `due_days=30` | create on Compliance Check | A list of `{requirement, success, message, check_name}`. A failure on one requirement is reported in its entry; the message goes through the sanitiser described under [Agents and AI review](#agents-and-ai-review). |

`...compliance_check` stands for `mkaguzi.audit.doctype.compliance_check.compliance_check`. See [Compliance Check](../reference/compliance-check.md).

### Compliance DocType modules

Prefix `mkaguzi.compliance.doctype.<doctype>.<doctype>`.

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `compliance_requirement.get_compliance_requirements_by_category` | `category=None`, `regulatory_body=None` | none inside; `frappe.get_all` does not apply user permissions | Active [Compliance Requirement](../reference/compliance-requirement.md) rows `{name, requirement_id, requirement_name, regulatory_body, compliance_category, frequency, responsible_person, responsible_department}`, ordered by regulatory body then category. |
| `compliance_requirement.get_upcoming_due_dates` | `days_ahead=30` (accepted, not used) | none inside | Every active requirement as `{name, requirement_id, requirement_name, frequency, due_date_calculation, fixed_due_day, due_days_after_period}`. It does not calculate calendar due dates. |
| `compliance_requirement.create_standard_kenya_requirements` | none | none inside; the save needs create on Compliance Requirement | The names of the ten requirements created (VAT Returns, PAYE Returns, Withholding Tax Returns, NSSF Returns, NHIF Returns, Annual Income Tax Returns, County Business Permits, Fire Certificate, NEMA Environmental Audit, Financial Statements Filing); those that already exist are skipped. |
| `compliance_checklist.create_monthly_checklist` | `period_month` (`YYYY-MM`), `fiscal_year=None` | none inside; permission is enforced on save | The saved Monthly [Compliance Checklist](../reference/compliance-checklist.md); the save fills the items from the active requirements and calculates due dates and alerts. |
| `compliance_checklist.get_checklist_summary` | `checklist_name` | none inside | `{checklist_id, period_type, total_requirements, completed_requirements, overdue_requirements, completion_percent, alerts_count, by_status, by_regulatory_body}`. |
| `compliance_checklist.update_item_status` | `checklist_name`, `item_name` (the item row name), `status`, `notes=None` | none inside; permission is enforced on save | The saved checklist. Stamps Completion Date and Completed By for Completed or Filed. The document is saved even when no row matched. |
| `tax_compliance_tracker.create_tax_tracker_for_period` | `period_name` (a Data Period) | none inside; permission is enforced on save | The saved [Tax Compliance Tracker](../reference/tax-compliance-tracker.md). Error `Tax Compliance Tracker already exists for this period`. |
| `tax_compliance_tracker.get_compliance_summary_by_period` | `period_name=None` | none inside | `{total_trackers: 0, avg_compliance_score: 0}` when none match; otherwise `{total_trackers, avg_compliance_score, filings {vat_returns, paye_returns, wht_returns, nssf_returns, nhif_returns}}`. |
| `tax_compliance_tracker.generate_compliance_report` | `tracker_name` | none inside | `{tracker_id, tax_period, compliance_score, sections {vat, paye, wht, nssf, nhif}, issues}`; each section has `return_filed`, `payment_made` and `amount`. |
| `regulatory_framework_manager.get_framework_templates` | none | none inside | `{templates: [{name, type, description}]}` for GDPR Compliance, SOX Compliance, ISO 27001 and PCI DSS. Template content exists only for GDPR Compliance and SOX Compliance. |
| `regulatory_framework_manager.create_framework_from_template` | `template_name`, `customizations=None` (JSON merged over the template) | none inside | The name of the new [Regulatory Framework Manager](../reference/regulatory-framework-manager.md) record. For a template name without content, `customizations` must supply the mandatory fields (Framework Name, Framework Type, Effective Date). |
| `regulatory_framework_manager.bulk_update_compliance_status` | `framework_names` (list), `status` (an Implementation Status) | none inside | `{success: true, updated, count}`. If one save fails the call returns `{success: false, error}` and the frameworks already saved keep the new status. |
| `regulatory_framework_manager.generate_compliance_report` | `framework_name`, `report_type='summary'` (`summary`, `detailed`, `trends`) | none inside | `summary` stores the gap analysis in the framework and returns `{framework_name, total_requirements, compliant_requirements, gaps_identified, gap_details, generated_on}`; `detailed` returns the framework export as JSON text; `trends` returns `{framework, period_months: 12, trends: [{month, avg_score, assessments_count}]}`. Any other value: `{error: "Invalid report type"}`. |

The Regulatory Framework Manager functions log errors and return them as `{error: "<sanitised message>"}` instead of raising.

> **Unverified:** `get_upcoming_due_dates` ignores `days_ahead`; this is stated from the source and was not run.

### Governance functions in the Audit module

Prefix `mkaguzi.audit.doctype.<doctype>.<doctype>`.

| Method | Arguments | Permission | Returns and behaviour |
|---|---|---|---|
| `audit_committee_briefing.create_quarterly_briefing` | `fiscal_year=None` (the user's default fiscal year, else the one that contains today) | the insert uses normal permissions, so create on [Audit Committee Briefing](../reference/audit-committee-briefing.md); the scheduler runs it as the system user | The name of the new or existing briefing. Creates a Draft titled `Q<n> <year> Audit Committee Briefing` for the current calendar quarter; if a briefing with that title exists, its name is returned and nothing is created. Scheduled at 06:00 on the 1st of January, April, July and October. It sends no email and does not fill the distribution list, narrative or assurance opinion. |
| `whistleblower_report.create_finding_from_report` | `report_name`, `engagement_reference=None` (the report's Linked Engagement) | write on [Whistleblower Report](../reference/whistleblower-report.md); create on Audit Finding for the insert | The finding name. Error `Cannot create a finding for a report that is not substantiated.` (the Outcome must be Substantiated or Partially Substantiated). Returns the existing name when the report already has a Linked Audit Finding. The finding has category `Fraud Indicator` for Fraud, Theft / Asset Misappropriation or Bribery / Corruption and `Non-Compliance` otherwise; no reporter name, email or persons-involved text is copied. |
| `environmental_audit.get_esg_summary` | `year=None` (current year; audits are selected by the year of Start Date) | none inside | `{total_audits, by_type, by_status, by_compliance, average_esg_score, risk_distribution}`. See [Environmental Audit](../reference/environmental-audit.md). |
| `environmental_audit.get_carbon_footprint_summary` | `year=None` | none inside | `{total_carbon_emissions, total_energy_consumption, total_water_usage, total_waste_generation, audit_count}` for audits of that year with Carbon Emissions above 0. |
| `external_auditor_coordination.get_active_coordinations` | `fiscal_year=None` | none inside | `{name, coordination_title, external_firm, audit_type, status, engagement_period_end, internal_lead}` for coordinations not Completed or Cancelled. See [External Auditor Coordination](../reference/external-auditor-coordination.md). |
| `quality_assessment.get_latest_assessment` | none | none inside | `{name, assessment_title, overall_conformance_rating, attribute_score, performance_score, report_date}` of the latest [Quality Assessment](../reference/quality-assessment.md) that is Final Report, Approved or Completed, or `null`. |
| `stakeholder_survey.get_survey_summary` | `engagement_reference=None` | none inside | `{count, mean_overall, mean_average, escalated}`; means to two decimals, all zero when nothing matches. See [Stakeholder Survey](../reference/stakeholder-survey.md). |

## Related pages

- [Architecture](./architecture.md) for the module layout and data flows.
- [Hooks and events](./hooks-and-events.md) for the document events and scheduler jobs that call these methods.
- [Extending Mkaguzi](./extending-mkaguzi.md) for recipes that build on them.
- [Mkaguzi Settings](../getting-started/mkaguzi-settings.md) for the switches that govern the AI methods.
- [Troubleshooting](../administration/troubleshooting.md) for failures seen in production.
