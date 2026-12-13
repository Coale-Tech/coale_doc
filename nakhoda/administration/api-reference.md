---
title: Whitelisted API catalogue
order: 70
---

Every `@frappe.whitelist` function under `nakhoda/api/` (207 at the time of writing), one table per module. The SPA, the Flow agents and any external client reach Nakhoda through these functions, so this page is the list of what the server will do for a signed-in user and what it checks first.

## How to read the tables

- **Path** is the v1 REST path (the SPA calls the same functions through `/api/v2/method/...`). Call it with `GET` or `POST` unless the **HTTP** column says `POST`; a function registered with `methods=["POST"]` rejects other verbs.
- **No endpoint allows guests.** No function sets `allow_guest=True`, and `NoAllowGuest` in `nakhoda/tests/test_endpoint_guard.py` fails the build if one appears. An anonymous request is rejected by Frappe before the function runs.
- **Permission checks** lists the checks the function itself makes, read from the source:
  - `read: X` / `write: X` / `create: X` means `frappe.has_permission("X", ptype, throw=True)`. "(that record)" means the check names a single document.
  - `read on the loaded record` means the function loads a document and calls its `check_permission("read")`.
  - `dashboard T` means `authorize_dashboard(T)`: the caller must be able to read **every** DocType the dashboard is built from, or the call raises `frappe.PermissionError`. The DocType lists are in [Permissions](../developer/permissions-implementation.md#dashboard-authorisation).
  - `role R` means `frappe.only_for(R)`.
  - *none in the function* means the function makes no check of its own. For `run` that is deliberate: the bridge to stock Insights enforces table and row permission when the pipeline executes. For the two template-library listings it means any signed-in user can call them.
- Under `api/intelligence/` and `api/ai_settings.py`, `test_endpoint_guard.py` requires every whitelisted function to contain at least one guard call. Other modules are not covered by that test.
- The permission checks above do not include row-level filtering. Row and column scoping happens inside the data layer (see [Permission model implementation](../developer/permissions-implementation.md)).

## Response shapes

| Shape | Used by | Contents |
|---|---|---|
| Envelope | most of `api/intelligence/*` | `{"status": "success", "data": ..., "message"?}` on success, `{"status": "error", "message", "timestamp"}` on failure. Built by `nakhoda/api/response.py`. |
| Warming | cached dashboards | `{"status": "warming"}`. The payload is not cached yet and a background job is computing it. See [Caching](caching.md). |
| Flat | `dashboard_chat`, `ai_insights`, `knowledge_base`, `ai.test_connection` | `{"success": true/false, ...}`. These do not use the envelope. |
| Plain | everything else | A dict or list specific to the function. |

A `frappe.PermissionError` is never wrapped: it surfaces as an HTTP 403. Other exceptions inside an envelope function are logged to **Error Log** (title `Nakhoda Intelligence: <label>`, or `Nakhoda API Error` when `error()` is given an exception) and returned as `{"status": "error"}`.

## Core modules

### `nakhoda.api`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `execute_verified` | `/api/method/nakhoda.api.execute_verified` | any | `query`, `limit=None` | read on the loaded record | Result dict of the verified query, with `source: "verified"` |
| `run` | `/api/method/nakhoda.api.run` | any | `operations`, `data_source=None`, `limit=None` | *none in the function* | Pipeline result: `columns`, `rows`, `row_count`, `truncated`, `execution_time`, `sql` (always `null`), `ml_operation`, `notice` |
| `validate` | `/api/method/nakhoda.api.validate` | any | `operations` | *none in the function* | `{valid: bool, error: str or null}` |
| `default_source` | `/api/method/nakhoda.api.default_source` | any | — | *none in the function* | The string `Site DB` |

### `nakhoda.api.agent`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `ask` | `/api/method/nakhoda.api.agent.ask` | POST | `question`, `session=None` | *none in the function* | `{session, run}`; a finished answer for a verified query; or `{error}` |
| `get_answer` | `/api/method/nakhoda.api.agent.get_answer` | any | `session`, `run` | *none in the function* | `{status: "running"}`, `{status: "error", error}` or the finished answer |
| `converse` | `/api/method/nakhoda.api.agent.converse` | any | `question`, `dashboard=None`, `space=None` | read: `Nakhoda Intelligence Template (that record)` | Result of the thread loop (`agent/thread.py`) |
| `get_thread_turn` | `/api/method/nakhoda.api.agent.get_thread_turn` | any | `name` | read on the loaded record | The `Nakhoda Thread Turn` as a dict |
| `run_chart` | `/api/method/nakhoda.api.agent.run_chart` | any | `agent_run`, `limit=None` | read on the loaded record | The run result plus `title` and chart fields |

### `nakhoda.api.agents`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `list_agents` | `/api/method/nakhoda.api.agents.list_agents` | any | — | read: `Nakhoda Settings` | `{model, agents: [...]}` |
| `set_model` | `/api/method/nakhoda.api.agents.set_model` | POST | `model` | write: `Nakhoda Settings` | Count of agents updated |
| `update_agent` | `/api/method/nakhoda.api.agents.update_agent` | POST | `dashboard_type`, `enabled=None`, `model=None`, `guidance=None` | write: `Nakhoda Settings` | Nothing |

### `nakhoda.api.ai`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `status` | `/api/method/nakhoda.api.ai.status` | any | — | read: `Nakhoda Settings` | `enabled`, `configured`, `provider`, `provider_label`, `base_url`, `model`, `fallback_model`, plus the quota fields |
| `test_connection` | `/api/method/nakhoda.api.ai.test_connection` | any | `provider=None` | write: `Nakhoda Settings` | `{success, message, data: {models, model_count}}` or `{success: false, error}` |

### `nakhoda.api.ai_settings`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `start_kimi_login` | `/api/method/nakhoda.api.ai_settings.start_kimi_login` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `poll_kimi_login` | `/api/method/nakhoda.api.ai_settings.poll_kimi_login` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `disconnect_kimi` | `/api/method/nakhoda.api.ai_settings.disconnect_kimi` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `kimi_auth_status` | `/api/method/nakhoda.api.ai_settings.kimi_auth_status` | any | — | read: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `start_chatgpt_login` | `/api/method/nakhoda.api.ai_settings.start_chatgpt_login` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `poll_chatgpt_login` | `/api/method/nakhoda.api.ai_settings.poll_chatgpt_login` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `disconnect_chatgpt` | `/api/method/nakhoda.api.ai_settings.disconnect_chatgpt` | POST | — | write: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `chatgpt_auth_status` | `/api/method/nakhoda.api.ai_settings.chatgpt_auth_status` | any | — | read: `Nakhoda Intelligence Settings` | Login-flow state dict from the auth helper |
| `get_ai_status` | `/api/method/nakhoda.api.ai_settings.get_ai_status` | any | — | read: `Nakhoda Intelligence Settings` · role System Manager | `enabled`, `configured`, `provider`, `primary_model`, `fallback_model`, `daily_quota`, `quota_used`, `quota_remaining`, `last_refresh`, `refresh_schedule` |
| `test_connection` | `/api/method/nakhoda.api.ai_settings.test_connection` | POST | `provider=None` | write: `Nakhoda Intelligence Settings` · role System Manager | The provider client's `test_connection()` dict, or `{success: false, error}` |

### `nakhoda.api.business_settings`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_settings` | `/api/method/nakhoda.api.business_settings.get_settings` | any | — | read: `Nakhoda Intelligence Settings` | Dict of the business-rule fields |
| `save_settings` | `/api/method/nakhoda.api.business_settings.save_settings` | POST | `values` | write: `Nakhoda Intelligence Settings` | The saved values (same shape as `get_settings`) |

### `nakhoda.api.dashboards`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `apply_dashboard_patch` | `/api/method/nakhoda.api.dashboards.apply_dashboard_patch` | any | `dashboard_name`, `ops`, `thread_turn=None` | read on the thread turn (if given) · role `Nakhoda Admin`, `System Manager` (inside `NakhodaIntelligenceTemplate.apply_patch`) | `{diff, version}` |
| `revert_dashboard_patch` | `/api/method/nakhoda.api.dashboards.revert_dashboard_patch` | any | `dashboard_name`, `version_name` | role `Nakhoda Admin`, `System Manager` (inside `NakhodaIntelligenceTemplate.revert`) | Nothing |
| `panel_data` | `/api/method/nakhoda.api.dashboards.panel_data` | any | `dashboard_name`, `panel_id`, `limit=None` | read on the loaded record | `columns`, `rows`, `row_count`, ... |

### `nakhoda.api.notebooks`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `run_cells` | `/api/method/nakhoda.api.notebooks.run_cells` | any | `cells` | role Nakhoda Admin, System Manager | `{session, cells: [...]}` |

### `nakhoda.api.semantic`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `coverage` | `/api/method/nakhoda.api.semantic.coverage` | any | — | read: `Nakhoda Semantic Model` | Dict from `curation.coverage()` |
| `list_models` | `/api/method/nakhoda.api.semantic.list_models` | any | `search=None`, `curated_only=0` | read: `Nakhoda Semantic Model` | List of rows |
| `get_model` | `/api/method/nakhoda.api.semantic.get_model` | any | `name` | read: `Nakhoda Semantic Model` | Dict of the model row (`name`, `doctype_name`, ...) |
| `save_model` | `/api/method/nakhoda.api.semantic.save_model` | any | `name`, `description=None`, `synonyms=None`, `field_synonyms=None` | role Nakhoda Admin, System Manager | The saved model, as `get_model` returns it |
| `regenerate` | `/api/method/nakhoda.api.semantic.regenerate` | any | `seed=0` | role Nakhoda Admin, System Manager | `{queued: true, documents}` or `{queued: false, reason: "in_progress"}` |

### `nakhoda.api.templates`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_intelligence_templates` | `/api/method/nakhoda.api.templates.get_intelligence_templates` | any | — | *none in the function* | List of library entries (`name`, `title`, `version`, `has_data`, `imported_name`, `update_available`, `customized`, ...) |
| `list_dashboards` | `/api/method/nakhoda.api.templates.list_dashboards` | any | — | *none in the function* | List of `name`, `key`, `title`, `icon`, `color`, `from_template`, `modified` |
| `create_intelligence_template` | `/api/method/nakhoda.api.templates.create_intelligence_template` | POST | `template_name` | role Nakhoda Admin, System Manager | `{name}` |
| `get_dashboard_data` | `/api/method/nakhoda.api.templates.get_dashboard_data` | any | `template_name` | read on the loaded record | `{..., metrics, panels, metrics_available, reason}` |
| `update_intelligence_template` | `/api/method/nakhoda.api.templates.update_intelligence_template` | POST | `template_name` | role Nakhoda Admin, System Manager | `{name}` |

### `nakhoda.api.warehouse`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `status` | `/api/method/nakhoda.api.warehouse.status` | any | — | read: `Nakhoda Intelligence Settings` | `engine`, `active`, `reason`, `synced_at`, `age_hours`, `max_age_hours`, `building` |
| `save` | `/api/method/nakhoda.api.warehouse.save` | POST | `query_engine`, `max_age_hours` | write: `Nakhoda Intelligence Settings` | The same dict as `status` |
| `rebuild` | `/api/method/nakhoda.api.warehouse.rebuild` | POST | — | write: `Nakhoda Intelligence Settings` | The `status` dict with `building: true` |

## Intelligence modules

All of these live under `nakhoda.api.intelligence`. Dashboard endpoints take `date_filter`, `company` and similar filters; the defaults shown are the ones in the function signature.

### `nakhoda.api.intelligence.ai_insights`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_ai_insights` | `/api/method/nakhoda.api.intelligence.ai_insights.get_ai_insights` | any | `query`, `context=None`, `complexity='simple'` | create: `Insights AI Query` | Flat `{success, response, ...}` or `{success: false, error}` |

### `nakhoda.api.intelligence.analytics`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_analytics_data` | `/api/method/nakhoda.api.intelligence.analytics.get_analytics_data` | any | `analytics_type`, `filters=None` | dashboard named by the `analytics_type` argument | Plain dict |
| `get_all_analytics_data` | `/api/method/nakhoda.api.intelligence.analytics.get_all_analytics_data` | any | `filters=None` | dashboard named by the `analytics_type` argument | Dict of results per analytics type |
| `get_dashboard` | `/api/method/nakhoda.api.intelligence.analytics.get_dashboard` | any | `dashboard_type`, `filters=None` | dashboard named by the `dashboard_type` argument | Plain dict |

### `nakhoda.api.intelligence.breakeven`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `item_breakeven` | `/api/method/nakhoda.api.intelligence.breakeven.item_breakeven` | any | `period='Quarterly'`, `fiscal_year=None`, `item_group=None` | read: `GL Entry`, `Item`, `Sales Invoice` | `{status, data}` envelope |
| `predict_breakeven_scenario` | `/api/method/nakhoda.api.intelligence.breakeven.predict_breakeven_scenario` | any | `period='Quarterly'`, `fiscal_year=None`, `scenario=None` | read: `GL Entry`, `Item`, `Sales Invoice` | `{status, data}` envelope |
| `employee_breakeven` | `/api/method/nakhoda.api.intelligence.breakeven.employee_breakeven` | any | `period='Quarterly'`, `fiscal_year=None` | read: `GL Entry`, `Salary Slip`, `Sales Order` | `{status, data}` envelope |
| `cash_flow_breakeven` | `/api/method/nakhoda.api.intelligence.breakeven.cash_flow_breakeven` | any | `period='Quarterly'`, `fiscal_year=None` | read: `Payment Entry` | `{status, data}` envelope |
| `capital_efficiency` | `/api/method/nakhoda.api.intelligence.breakeven.capital_efficiency` | any | `period='Quarterly'`, `fiscal_year=None` | read: `GL Entry`, `Payment Entry` | `{status, data}` envelope |
| `breakeven_summary` | `/api/method/nakhoda.api.intelligence.breakeven.breakeven_summary` | any | `period='Quarterly'`, `fiscal_year=None` | read: `GL Entry`, `Item`, `Payment Entry`, `Salary Slip`, `Sales Invoice`, `Sales Order` | `{status, data}` envelope |
| `item_lead_breakeven_ratio` | `/api/method/nakhoda.api.intelligence.breakeven.item_lead_breakeven_ratio` | any | `period='Quarterly'`, `fiscal_year=None` | read: `GL Entry`, `Item`, `Lead`, `Sales Invoice` | `{status, data}` envelope |

### `nakhoda.api.intelligence.customer`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `customer_segmentation` | `/api/method/nakhoda.api.intelligence.customer.customer_segmentation` | any | `refresh=False`, `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `get_segment_summary` | `/api/method/nakhoda.api.intelligence.customer.get_segment_summary` | any | `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope (some branches return a plain dict) |
| `customer_intelligence` | `/api/method/nakhoda.api.intelligence.customer.customer_intelligence` | any | `refresh=False`, `async_mode=False`, `date_filter='12m'`, `company=None` | read: `Customer` · dashboard `customer` · `permitted_company` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `customer_intelligence_status` | `/api/method/nakhoda.api.intelligence.customer.customer_intelligence_status` | any | `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_360` | `/api/method/nakhoda.api.intelligence.customer.customer_360` | any | `customer_id`, `date_filter='12m'` | read: `Customer (that record)` | `{status, data}` envelope |
| `customer_360_detail` | `/api/method/nakhoda.api.intelligence.customer.customer_360_detail` | any | `customer_id`, `include_purchases=True`, `include_recommendations=True`, `company=None`, `date_filter='12m'` | read: `Customer (that record)` | The customer 360 payload, cached when available |
| `purchase_patterns` | `/api/method/nakhoda.api.intelligence.customer.purchase_patterns` | any | `top_percentile=20`, `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `cross_sell_opportunities` | `/api/method/nakhoda.api.intelligence.customer.cross_sell_opportunities` | any | `tier_filter='Diamond,Platinum'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `at_risk_customers` | `/api/method/nakhoda.api.intelligence.customer.at_risk_customers` | any | `company=None` | read: `Customer` | `{status, data}` envelope |
| `geographic_insights` | `/api/method/nakhoda.api.intelligence.customer.geographic_insights` | any | `company=None` | read: `Customer` | `{status, data}` envelope |
| `geography_breakdown` | `/api/method/nakhoda.api.intelligence.customer.geography_breakdown` | any | `dimension='territory'`, `date_filter='12m'`, `company=None`, `territory=None`, `item_group=None`, `sales_person=None` | read: `Sales Invoice` | `{status, data}` envelope |
| `geography_options` | `/api/method/nakhoda.api.intelligence.customer.geography_options` | any | `date_filter='12m'`, `company=None` | read: `Sales Invoice` | `{status, data}` envelope |
| `next_best_actions` | `/api/method/nakhoda.api.intelligence.customer.next_best_actions` | any | `company=None` | read: `Customer` | `{status, data}` envelope |
| `refresh_scores` | `/api/method/nakhoda.api.intelligence.customer.refresh_scores` | POST | `date_filter='12m'`, `company=None` | write: `Customer` · dashboard `customer` · `permitted_company` | `{status, data}` envelope |
| `customer_counts` | `/api/method/nakhoda.api.intelligence.customer.customer_counts` | any | `date_filter='12m'`, `active_cutoff_months=6`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_counts_by_period` | `/api/method/nakhoda.api.intelligence.customer.customer_counts_by_period` | any | `date_filter='12m'`, `granularity='auto'`, `active_cutoff_months=6`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_revenue_split` | `/api/method/nakhoda.api.intelligence.customer.customer_revenue_split` | any | `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_rankings` | `/api/method/nakhoda.api.intelligence.customer.customer_rankings` | any | `date_filter='12m'`, `limit=20`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_scorecard` | `/api/method/nakhoda.api.intelligence.customer.customer_scorecard` | any | `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `customer_variance` | `/api/method/nakhoda.api.intelligence.customer.customer_variance` | any | `date_filter='12m'`, `company=None` | read: `Customer` | `{status, data}` envelope |
| `get_customer_detail` | `/api/method/nakhoda.api.intelligence.customer.get_customer_detail` | any | `metric`, `filters` | read: `Customer`, `Sales Invoice` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.dashboard_chat`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_recent_session` | `/api/method/nakhoda.api.intelligence.dashboard_chat.get_recent_session` | any | `dashboard_type` | chat gate: role `Nakhoda Intelligence` + read Dashboard Chat Session | Flat `{success, ...}` dict (not the envelope) |
| `start_new_session` | `/api/method/nakhoda.api.intelligence.dashboard_chat.start_new_session` | POST | `dashboard_type=None` | chat gate: role `Nakhoda Intelligence` + create Dashboard Chat Session · `frappe.get_list` (applies the caller's permissions) | Flat `{success, ...}` dict (not the envelope) |
| `send_message` | `/api/method/nakhoda.api.intelligence.dashboard_chat.send_message` | POST | `session_id=None`, `query=None`, `context=None` | chat gate: role `Nakhoda Intelligence` + write Dashboard Chat Session · session must belong to caller · chat gate: role `Nakhoda Intelligence` + read Dashboard Chat Session | Flat `{success, ...}` dict (not the envelope) |
| `get_session` | `/api/method/nakhoda.api.intelligence.dashboard_chat.get_session` | any | `session_id` | chat gate: role `Nakhoda Intelligence` + read Dashboard Chat Session · session must belong to caller | Flat `{success, ...}` dict (not the envelope) |
| `list_sessions` | `/api/method/nakhoda.api.intelligence.dashboard_chat.list_sessions` | any | `dashboard_type`, `limit=10` | chat gate: role `Nakhoda Intelligence` + read Dashboard Chat Session | Flat `{success, ...}` dict (not the envelope) |
| `get_quick_actions` | `/api/method/nakhoda.api.intelligence.dashboard_chat.get_quick_actions` | any | `dashboard_type` | chat gate: role `Nakhoda Intelligence` + read Dashboard Chat Session | Flat `{success, ...}` dict (not the envelope) |
| `update_session_context` | `/api/method/nakhoda.api.intelligence.dashboard_chat.update_session_context` | POST | `session_id`, `context` | chat gate: role `Nakhoda Intelligence` + write Dashboard Chat Session · session must belong to caller | Flat `{success, ...}` dict (not the envelope) |

### `nakhoda.api.intelligence.esg`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_esg_overview` | `/api/method/nakhoda.api.intelligence.esg.get_esg_overview` | any | `period='YTD'` | read: `Employee` | `{status: "success", data: {status: "not_implemented", message}}` |
| `export_esg_report` | `/api/method/nakhoda.api.intelligence.esg.export_esg_report` | any | `format='pdf'` | read: `Employee` | `{status: "success", data: {status: "not_implemented", message}}` |

### `nakhoda.api.intelligence.executive`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_executive_summary` | `/api/method/nakhoda.api.intelligence.executive.get_executive_summary` | any | `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_deck_period` | `/api/method/nakhoda.api.intelligence.executive.get_deck_period` | any | `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_business_health_score` | `/api/method/nakhoda.api.intelligence.executive.get_business_health_score` | any | `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_executive_kpis` | `/api/method/nakhoda.api.intelligence.executive.get_executive_kpis` | any | `department=None`, `period='YTD'` | read: `Sales Invoice`, the department's DocType (`Sales Invoice` by default) | `{status, data}` envelope |
| `get_executive_alerts` | `/api/method/nakhoda.api.intelligence.executive.get_executive_alerts` | any | `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_executive_trends` | `/api/method/nakhoda.api.intelligence.executive.get_executive_trends` | any | `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_executive_insights` | `/api/method/nakhoda.api.intelligence.executive.get_executive_insights` | any | `query`, `complexity='Medium'`, `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_department_insights` | `/api/method/nakhoda.api.intelligence.executive.get_department_insights` | any | `department`, `query=None`, `period='YTD'` | read: `department_doctype` | `{status, data}` envelope |
| `get_strategic_recommendations` | `/api/method/nakhoda.api.intelligence.executive.get_strategic_recommendations` | any | `focus_area='overall'`, `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `analyze_executive_query` | `/api/method/nakhoda.api.intelligence.executive.analyze_executive_query` | any | `query`, `period='YTD'` | read: `Sales Invoice` | `{status, data}` envelope |
| `generate_executive_report` | `/api/method/nakhoda.api.intelligence.executive.generate_executive_report` | POST | `report_type='daily'` | read: `Executive Report` | `{status, data}` envelope |
| `send_executive_report` | `/api/method/nakhoda.api.intelligence.executive.send_executive_report` | POST | `report_type='daily'` | read: `Executive Report` | `{status, data}` envelope |
| `get_executive_reports_status` | `/api/method/nakhoda.api.intelligence.executive.get_executive_reports_status` | any | — | read: `Executive Report` | `{status, data}` envelope |
| `get_recent_executive_reports` | `/api/method/nakhoda.api.intelligence.executive.get_recent_executive_reports` | any | `limit=10` | read: `Executive Report` · `frappe.get_list` (applies the caller's permissions) | `{status, data}` envelope |
| `download_executive_report` | `/api/method/nakhoda.api.intelligence.executive.download_executive_report` | any | `report_id` | read: `Executive Report`, `Executive Report (that record)` | `{status, data}` envelope |
| `preview_executive_report_data` | `/api/method/nakhoda.api.intelligence.executive.preview_executive_report_data` | any | `report_type='daily'`, `report_id=None` | read: `Executive Report`, `Executive Report (that record)` · `frappe.get_list` (applies the caller's permissions) · `permitted_company` | `{status, data}` envelope |
| `get_executive_detail` | `/api/method/nakhoda.api.intelligence.executive.get_executive_detail` | any | `metric`, `filters` | read: `Employee`, `Purchase Order`, `Sales Invoice`, `Sales Order`, `detail_doctype` · `permitted_company` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.financial`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `financial_intelligence` | `/api/method/nakhoda.api.intelligence.financial.financial_intelligence` | any | `refresh=False`, `date_filter='12m'` | read: `GL Entry` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `train_financial_intelligence` | `/api/method/nakhoda.api.intelligence.financial.train_financial_intelligence` | any | — | read: `GL Entry` | `{status, data}` envelope |
| `get_financial_overview` | `/api/method/nakhoda.api.intelligence.financial.get_financial_overview` | any | — | read: `GL Entry` | `{status, data}` envelope |
| `get_cash_flow_analysis` | `/api/method/nakhoda.api.intelligence.financial.get_cash_flow_analysis` | any | — | read: `GL Entry` | `{status, data}` envelope |
| `get_receivables_analysis` | `/api/method/nakhoda.api.intelligence.financial.get_receivables_analysis` | any | — | read: `Sales Invoice` | `{status, data}` envelope |
| `get_payables_analysis` | `/api/method/nakhoda.api.intelligence.financial.get_payables_analysis` | any | — | read: `Purchase Invoice` | `{status, data}` envelope |
| `get_forex_exposure` | `/api/method/nakhoda.api.intelligence.financial.get_forex_exposure` | any | — | read: `GL Entry` | `{status, data}` envelope |
| `get_finance_detail` | `/api/method/nakhoda.api.intelligence.financial.get_finance_detail` | any | `metric`, `filters` | read: `Account`, `Company (that record)`, `GL Entry`, `Purchase Invoice`, `Sales Invoice` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.general`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_ml_status` | `/api/method/nakhoda.api.intelligence.general.get_ml_status` | any | — | read: `Sales Invoice` | `{status, data}` envelope |
| `run_all_models` | `/api/method/nakhoda.api.intelligence.general.run_all_models` | any | — | write: `Sales Invoice` | `{status, data}` envelope |
| `payment_risk_analysis` | `/api/method/nakhoda.api.intelligence.general.payment_risk_analysis` | any | `refresh=False` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_high_risk_invoices` | `/api/method/nakhoda.api.intelligence.general.get_high_risk_invoices` | any | — | read: `Sales Invoice` | `{status, data}` envelope |
| `demand_forecast` | `/api/method/nakhoda.api.intelligence.general.demand_forecast` | any | `periods=4`, `top_items=100`, `refresh=False` | read: `Item` | `{status, data}` envelope |
| `get_reorder_alerts` | `/api/method/nakhoda.api.intelligence.general.get_reorder_alerts` | any | — | read: `Item` | `{status, data}` envelope |
| `product_recommendations` | `/api/method/nakhoda.api.intelligence.general.product_recommendations` | any | `refresh=False` | read: `Item` | `{status, data}` envelope |
| `recommend_for_item` | `/api/method/nakhoda.api.intelligence.general.recommend_for_item` | any | `item_code` | read: `Item` | `{status, data}` envelope |
| `recommend_for_customer` | `/api/method/nakhoda.api.intelligence.general.recommend_for_customer` | any | `customer` | read: `Customer` | `{status, data}` envelope |
| `recommend_for_cart` | `/api/method/nakhoda.api.intelligence.general.recommend_for_cart` | any | `items` | read: `Item` | `{status, data}` envelope |
| `get_dashboard_data` | `/api/method/nakhoda.api.intelligence.general.get_dashboard_data` | any | `dashboard_type` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_ml_insights_summary` | `/api/method/nakhoda.api.intelligence.general.get_ml_insights_summary` | any | — | read: `Sales Invoice` | `{status, data}` envelope |
| `generate_presentation_data` | `/api/method/nakhoda.api.intelligence.general.generate_presentation_data` | any | `dashboard_type`, `dashboard_data=None`, `presentation_type='executive'` | read: `Sales Invoice` | `{status, data}` envelope |
| `export_presentation_powerpoint` | `/api/method/nakhoda.api.intelligence.general.export_presentation_powerpoint` | any | `presentation_data`, `export_options=None` | read: `Sales Invoice` | `{status, data}` envelope (some branches return a plain dict) |
| `export_presentation_pdf` | `/api/method/nakhoda.api.intelligence.general.export_presentation_pdf` | any | `presentation_data`, `export_options=None` | read: `Sales Invoice` | `{status, data}` envelope (some branches return a plain dict) |

### `nakhoda.api.intelligence.hr`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_hr_overview` | `/api/method/nakhoda.api.intelligence.hr.get_hr_overview` | any | `period='YTD'` | read: `Employee`, `Salary Slip` · `_require_hr_role` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `get_headcount_analytics` | `/api/method/nakhoda.api.intelligence.hr.get_headcount_analytics` | any | `period='YTD'` | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `get_attrition_analytics` | `/api/method/nakhoda.api.intelligence.hr.get_attrition_analytics` | any | `period='YTD'` | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `get_payroll_analytics` | `/api/method/nakhoda.api.intelligence.hr.get_payroll_analytics` | any | `period='YTD'` | read: `Salary Slip` · `_require_hr_role` | `{status, data}` envelope |
| `get_workforce_planning` | `/api/method/nakhoda.api.intelligence.hr.get_workforce_planning` | any | — | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `get_hr_insights` | `/api/method/nakhoda.api.intelligence.hr.get_hr_insights` | any | `query`, `complexity='Medium'` | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `get_talent_analytics` | `/api/method/nakhoda.api.intelligence.hr.get_talent_analytics` | any | `focus_area='retention'` | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `analyze_hr_query` | `/api/method/nakhoda.api.intelligence.hr.analyze_hr_query` | any | `query` | read: `Employee` · `_require_hr_role` | `{status, data}` envelope |
| `get_hr_detail` | `/api/method/nakhoda.api.intelligence.hr.get_hr_detail` | any | `metric`, `filters` | read: `Employee` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.inventory`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `inventory_intelligence` | `/api/method/nakhoda.api.intelligence.inventory.inventory_intelligence` | any | `date_filter='12m'`, `refresh=False` | read: `Item` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `train_inventory_intelligence` | `/api/method/nakhoda.api.intelligence.inventory.train_inventory_intelligence` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_stock_overview` | `/api/method/nakhoda.api.intelligence.inventory.get_stock_overview` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_turnover_analysis` | `/api/method/nakhoda.api.intelligence.inventory.get_turnover_analysis` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_aging_analysis` | `/api/method/nakhoda.api.intelligence.inventory.get_aging_analysis` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_warehouse_analysis` | `/api/method/nakhoda.api.intelligence.inventory.get_warehouse_analysis` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_transfer_recommendations` | `/api/method/nakhoda.api.intelligence.inventory.get_transfer_recommendations` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_dead_stock` | `/api/method/nakhoda.api.intelligence.inventory.get_dead_stock` | any | `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `inventory_classification` | `/api/method/nakhoda.api.intelligence.inventory.inventory_classification` | any | `refresh=False`, `date_filter='12m'` | read: `Item` | `{status, data}` envelope |
| `get_inventory_recommendations` | `/api/method/nakhoda.api.intelligence.inventory.get_inventory_recommendations` | any | — | read: `Item` | `{status, data}` envelope |
| `item_breakeven` | `/api/method/nakhoda.api.intelligence.inventory.item_breakeven` | any | `period='Quarterly'`, `fiscal_year=None`, `item_group=None` | read: `GL Entry`, `Item`, `Sales Invoice` | `{status, data}` envelope |
| `get_inventory_detail` | `/api/method/nakhoda.api.intelligence.inventory.get_inventory_detail` | any | `metric`, `filters` | read: `Bin`, `Item`, `Purchase Order`, `Sales Invoice`, `Supplier` | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.knowledge_base`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `reindex_knowledge_base` | `/api/method/nakhoda.api.intelligence.knowledge_base.reindex_knowledge_base` | POST | `kb_name` | write: `AI Knowledge Base` | Flat `{success, ...}` dict |

### `nakhoda.api.intelligence.manufacturing`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `get_manufacturing_overview` | `/api/method/nakhoda.api.intelligence.manufacturing.get_manufacturing_overview` | any | `period='YTD'` | read: `Work Order` | `{status, data}` envelope (some branches return a plain dict) |
| `get_oee_analysis` | `/api/method/nakhoda.api.intelligence.manufacturing.get_oee_analysis` | any | `period='YTD'` | read: `Work Order` | `{status, data}` envelope |
| `get_capacity_analysis` | `/api/method/nakhoda.api.intelligence.manufacturing.get_capacity_analysis` | any | — | read: `Work Order` | `{status, data}` envelope |
| `get_production_forecast` | `/api/method/nakhoda.api.intelligence.manufacturing.get_production_forecast` | any | — | read: `Work Order` | `{status, data}` envelope |
| `get_manufacturing_recommendations` | `/api/method/nakhoda.api.intelligence.manufacturing.get_manufacturing_recommendations` | any | — | read: `Work Order` | `{status, data}` envelope |
| `get_manufacturing_detail` | `/api/method/nakhoda.api.intelligence.manufacturing.get_manufacturing_detail` | any | `metric`, `filters` | read: `Material Request`, `Work Order` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.marketing`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `source_metrics` | `/api/method/nakhoda.api.intelligence.marketing.source_metrics` | any | `period='YTD'` | read: `GL Entry`, `Lead` | `{status, data}` envelope |
| `cost_per_lead` | `/api/method/nakhoda.api.intelligence.marketing.cost_per_lead` | any | `period='YTD'` | read: `GL Entry`, `Lead` | `{status, data}` envelope |
| `territory_leads` | `/api/method/nakhoda.api.intelligence.marketing.territory_leads` | any | `period='YTD'` | read: `Lead` | `{status, data}` envelope |
| `get_marketing_overview` | `/api/method/nakhoda.api.intelligence.marketing.get_marketing_overview` | any | `period='YTD'` | read: `Lead`, `Quotation` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `get_crm_detail` | `/api/method/nakhoda.api.intelligence.marketing.get_crm_detail` | any | `metric`, `filters` | read: `Lead`, `Opportunity`, `Quotation` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.model_ops`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `model_health` | `/api/method/nakhoda.api.intelligence.model_ops.model_health` | any | — | read: `Nakhoda Intelligence Settings` | `{status, data}` envelope |
| `retrain` | `/api/method/nakhoda.api.intelligence.model_ops.retrain` | any | `model` | write: `Nakhoda Intelligence Settings` | `{status, data}` envelope (some branches return a plain dict) |
| `lead_conversion` | `/api/method/nakhoda.api.intelligence.model_ops.lead_conversion` | any | `refresh=False` | read: `Lead` | `{status, data}` envelope |
| `gl_anomalies` | `/api/method/nakhoda.api.intelligence.model_ops.gl_anomalies` | any | `refresh=False` | read: `GL Entry` | `{status, data}` envelope |
| `get_ml_detail` | `/api/method/nakhoda.api.intelligence.model_ops.get_ml_detail` | any | `metric`, `filters` | read: `Nakhoda Intelligence Settings` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.price`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `price_forecast` | `/api/method/nakhoda.api.intelligence.price.price_forecast` | any | `item_code`, `horizon_days=30` | read: `Item (that record)`, `Sales Invoice` | `{status, data}` envelope |
| `get_selling_price_intelligence` | `/api/method/nakhoda.api.intelligence.price.get_selling_price_intelligence` | any | — | read: `Sales Invoice` | `{status, data}` envelope; `{status: "warming"}` while computing |

### `nakhoda.api.intelligence.procurement`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `procurement_intelligence` | `/api/method/nakhoda.api.intelligence.procurement.procurement_intelligence` | any | `date_filter='12m'`, `refresh=False` | read: `Purchase Order` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `train_procurement_intelligence` | `/api/method/nakhoda.api.intelligence.procurement.train_procurement_intelligence` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_procurement_insights` | `/api/method/nakhoda.api.intelligence.procurement.get_procurement_insights` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_spend_overview` | `/api/method/nakhoda.api.intelligence.procurement.get_spend_overview` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_supplier_performance` | `/api/method/nakhoda.api.intelligence.procurement.get_supplier_performance` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_purchase_analytics` | `/api/method/nakhoda.api.intelligence.procurement.get_purchase_analytics` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_price_intelligence` | `/api/method/nakhoda.api.intelligence.procurement.get_price_intelligence` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_procurement_risks` | `/api/method/nakhoda.api.intelligence.procurement.get_procurement_risks` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_procurement_forecast` | `/api/method/nakhoda.api.intelligence.procurement.get_procurement_forecast` | any | `date_filter='12m'` | read: `Purchase Order` | `{status, data}` envelope |
| `get_procurement_detail` | `/api/method/nakhoda.api.intelligence.procurement.get_procurement_detail` | any | `metric`, `filters` | read: `Purchase Invoice`, `Purchase Order` | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.risk`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `risk_intelligence` | `/api/method/nakhoda.api.intelligence.risk.risk_intelligence` | any | `refresh=False`, `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `get_risk_detail` | `/api/method/nakhoda.api.intelligence.risk.get_risk_detail` | any | `metric`, `filters` | read: `Purchase Invoice`, `Sales Invoice` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.sales`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `sales_forecast` | `/api/method/nakhoda.api.intelligence.sales.sales_forecast` | any | `periods=30`, `refresh=False` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_forecast_chart_data` | `/api/method/nakhoda.api.intelligence.sales.get_forecast_chart_data` | any | — | read: `Sales Invoice` | `{status, data}` envelope |
| `sales_intelligence` | `/api/method/nakhoda.api.intelligence.sales.sales_intelligence` | any | `refresh=False`, `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `payment_mix` | `/api/method/nakhoda.api.intelligence.sales.payment_mix` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `sales_rep_performance` | `/api/method/nakhoda.api.intelligence.sales.sales_rep_performance` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `revenue_breakdown` | `/api/method/nakhoda.api.intelligence.sales.revenue_breakdown` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `margin_analysis` | `/api/method/nakhoda.api.intelligence.sales.margin_analysis` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `sales_comparisons` | `/api/method/nakhoda.api.intelligence.sales.sales_comparisons` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `train_forecast_models` | `/api/method/nakhoda.api.intelligence.sales.train_forecast_models` | any | `model_type='all'` | read: `Sales Invoice` | `{status, data}` envelope |
| `get_historical_and_forecast_by_dimension` | `/api/method/nakhoda.api.intelligence.sales.get_historical_and_forecast_by_dimension` | any | `dimension='product_group'`, `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `source_attributed_sales` | `/api/method/nakhoda.api.intelligence.sales.source_attributed_sales` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `quotation_analytics` | `/api/method/nakhoda.api.intelligence.sales.quotation_analytics` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `territory_sales_performance` | `/api/method/nakhoda.api.intelligence.sales.territory_sales_performance` | any | `date_filter='12m'` | read: `Sales Invoice` | `{status, data}` envelope |
| `territory_performance` | `/api/method/nakhoda.api.intelligence.sales.territory_performance` | any | `date_filter='12m'` | read: `Sales Invoice` | Plain dict |
| `get_sales_detail` | `/api/method/nakhoda.api.intelligence.sales.get_sales_detail` | any | `metric`, `filters` | read: `Quotation`, `Sales Invoice`, `Sales Order` · `frappe.get_list` (applies the caller's permissions) | Drill-down table: `columns` and `rows` |

### `nakhoda.api.intelligence.search`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `perform_cross_dashboard_search` | `/api/method/nakhoda.api.intelligence.search.perform_cross_dashboard_search` | any | `query`, `filters=None`, `context=None` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `get_search_suggestions` | `/api/method/nakhoda.api.intelligence.search.get_search_suggestions` | any | `partial_query`, `context=None` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `get_search_history` | `/api/method/nakhoda.api.intelligence.search.get_search_history` | any | `limit=20` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `save_search_favorite` | `/api/method/nakhoda.api.intelligence.search.save_search_favorite` | POST | `query`, `title=None` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `get_cross_dashboard_navigation` | `/api/method/nakhoda.api.intelligence.search.get_cross_dashboard_navigation` | any | `current_context`, `target_query` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `get_search_help` | `/api/method/nakhoda.api.intelligence.search.get_search_help` | any | — | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `search_domain_data` | `/api/method/nakhoda.api.intelligence.search.search_domain_data` | any | `domain_id`, `query`, `filters=None` | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |
| `get_available_search_filters` | `/api/method/nakhoda.api.intelligence.search.get_available_search_filters` | any | — | `CrossDashboardSearchService.check_permission()` | `{status, data}` envelope |

### `nakhoda.api.intelligence.strategic_finance`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `strategic_finance_intelligence` | `/api/method/nakhoda.api.intelligence.strategic_finance.strategic_finance_intelligence` | any | `refresh=False` | read: `GL Entry` · dashboard `strategic_finance` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `strategic_finance_period` | `/api/method/nakhoda.api.intelligence.strategic_finance.strategic_finance_period` | any | `refresh=False`, `date_filter='fy'` | read: `GL Entry` · dashboard `strategic_finance` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `get_budget_variance_overview` | `/api/method/nakhoda.api.intelligence.strategic_finance.get_budget_variance_overview` | any | `company=None`, `fiscal_year=None` | read: `GL Entry` · dashboard `budget_variance` | `{status, data}` envelope |

### `nakhoda.api.intelligence.tax`

| Function | Path | HTTP | Arguments | Permission checks | Returns |
|---|---|---|---|---|---|
| `tax_intelligence` | `/api/method/nakhoda.api.intelligence.tax.tax_intelligence` | any | `refresh=False`, `period='fy'`, `company=None` | read: `GL Entry` | `{status, data}` envelope; `{status: "warming"}` while computing |
| `gst_summary` | `/api/method/nakhoda.api.intelligence.tax.gst_summary` | any | `period='fy'`, `company=None` | read: `GL Entry` | `{status, data}` envelope |
| `itc_health` | `/api/method/nakhoda.api.intelligence.tax.itc_health` | any | `period='fy'`, `company=None` | read: `GL Entry` | `{status, data}` envelope |
| `tds_summary` | `/api/method/nakhoda.api.intelligence.tax.tds_summary` | any | `period='fy'`, `company=None` | read: `GL Entry` | `{status, data}` envelope |
| `get_tax_detail` | `/api/method/nakhoda.api.intelligence.tax.get_tax_detail` | any | `metric`, `filters` | read: `detail_doctype` | Drill-down table: `columns` and `rows` |

## Endpoints that return no figures

- `esg.get_esg_overview` and `esg.export_esg_report` return `{"status": "not_implemented", "message": "ESG intelligence is not yet backed by real data"}` inside a success envelope (`tests/test_esg_not_implemented.py`).
- `general.get_dashboard_data`, `general.get_ml_insights_summary` and `general.get_ml_status` carry a `not_implemented` status in the restricted-reader registry (`tests/restricted_reader_registry.py`). Treat their payload as a placeholder.

> **Unverified:** the `Returns` column for functions marked *Plain dict* or *Envelope (some branches return a plain dict)* summarises the return statements, not the keys inside the payload. The payload keys are defined by the `intelligence/` compute modules and are not catalogued here.
