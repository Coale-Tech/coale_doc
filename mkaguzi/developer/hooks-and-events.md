---
title: Hooks and events
order: 20
---

This page lists every hook that `mkaguzi/hooks.py` registers, what each handler does, and what runs on install and on `bench migrate`. Use it to find out which document event produces an [Audit Trail Entry](../reference/audit-trail-entry.md), a status comment or an archive record, and which scheduler entry runs which job. The administrator's view of the same schedule is [Scheduled jobs](../administration/scheduled-jobs.md).

## App metadata and client assets

| Hook | Value |
|---|---|
| `required_apps` | `["erpnext"]` |
| `app_include_js` | `/assets/mkaguzi/js/finding_assistant_dialog.js`: loaded on every Desk page; defines `window.mkaguzi.show_finding_assistant_dialog`. |
| `doctype_js` | `{"Audit Finding": "public/js/audit_finding_list.js"}`: sets `frappe.listview_settings["Audit Finding"]` and adds an **AI Draft** button under **Actions** in the Audit Finding list. It opens the dialog described in [AI finding assistant](../workflows/ai-finding-assistant.md). |
| `importable_doctypes` | `["Workflow"]`: `bench migrate` imports `<module>/workflow/<name>/<name>.json` from the app. |

## Document events

All handlers receive `(doc, method)`. They run in the transaction of the user who saved the document.

### Audit trail capture (ERPNext documents)

`after_insert` runs `mkaguzi.integration.sync.create_audit_trail_entry` on these 21 DocTypes: GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Employee, Salary Slip, Salary Structure, Leave Application, Attendance, Expense Claim, Stock Entry, Stock Reconciliation, Item, User, Role, User Permission.

`on_submit` and `on_cancel` run `mkaguzi.integration.sync.create_submit_cancel_trail_entry` on these 14 DocTypes: Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Salary Slip, Leave Application, Attendance, Expense Claim, Stock Entry, Stock Reconciliation.

What the handlers do:

1. `get_module_for_doctype(doctype)` maps the DocType to a module.

   | Module | DocTypes |
   |---|---|
   | Financial | GL Entry, Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order |
   | HR | Employee, Leave Application, Attendance, Expense Claim |
   | Payroll | Salary Slip, Salary Structure |
   | Inventory | Stock Entry, Stock Reconciliation, Item, Delivery Note, Purchase Receipt |
   | Access | User, Role, User Permission |
   | General | any other DocType |

2. For Financial, HR, Payroll, Inventory and Access, the handler calls `AuditAPI._create_audit_entry(doc, 'CREATE' | 'SUBMIT' | 'CANCEL', module)`. For `General` it creates no entry.
3. `_create_audit_entry` builds an Audit Trail Entry with `source_doctype`, `source_document`, `operation`, `user` (the session user), `timestamp`, `module`, a `changes` text (`<DocType> <operation>: <name>`), `risk_level` and `requires_review`. It inserts the entry only when the session user has create permission on Audit Trail Entry; otherwise the error is caught and logged under the title `Audit Entry`, and the ERPNext document is saved normally.
4. The risk level in the entry comes from `_assess_operation_risk`: High for `DELETE` and `CANCEL`; Medium for User, Role, Salary Slip and Payment Entry, or when `total`, `grand_total`, `paid_amount`, `received_amount`, `debit`, `credit` or `amount` (first one set) is above 100000; otherwise Low. `requires_review` is true for High and Medium. The Audit Trail Entry controller raises a Low or Medium entry to High when `requires_review` is set.
5. Separately, `sync.py` classifies the document with `assess_risk_level` (HIGH for Journal Entry, Payment Entry, Salary Slip, User, Role; MEDIUM for GL Entry, Sales Invoice, Purchase Invoice, Employee; otherwise LOW) and `requires_manual_review`. It is true for HIGH, for User, Role and User Permission, and for a Payment Entry, Journal Entry, Sales Invoice or Purchase Invoice whose `total`, `grand_total`, `paid_amount` or `received_amount` is above 10000. In that case it adds a comment `Audit Tracking: <doctype> <name> was created by <user>. Risk Level: <level>` through `safe_insert`.
6. Errors are logged, not raised: `Audit Trail Error: ...` under the title `Audit Trail`, and comment errors under `Audit Trail Comment`.

**Notes.** The hooks for Employee, Salary Slip, Salary Structure, Leave Application, Attendance and Expense Claim name DocTypes that come from the HR apps; `required_apps` lists only ERPNext. On a site where those DocTypes do not exist, those hooks have nothing to fire on. The risk levels in steps 4 and 5 come from two separate functions and can differ for the same document.

### Status comments

`on_update` runs `mkaguzi.hooks_handlers.log_status_change` on Audit Finding, Risk Assessment, Audit Engagement, Audit Universe, Audit Report and Agent Execution Log. When the tracked field changes on an existing document it adds an Info comment `<Label> changed from <strong>old</strong> to <strong>new</strong>`.

| DocType | Tracked field |
|---|---|
| Audit Finding | `finding_status` |
| Risk Assessment, Audit Engagement, Agent Execution Log | `status` |
| Audit Universe | `residual_risk_rating` (label **Risk Rating**) |
| Audit Report | `report_status` |

A failure is logged under the title `mkaguzi: log_status_change failed` and does not block the save.

### Archive on delete

`on_trash` runs `mkaguzi.hooks_handlers.archive_on_trash` on Audit Finding, Audit Report, Audit Engagement, Working Paper and Corrective Action Plan. It inserts an [Audit Archive](../reference/audit-archive.md) record with `archive_reason` set to `Deleted` and the full document as JSON, so that a deleted audit record can still be read.

### Agent registry reload

`mkaguzi.agents.agent_registry.reload_agent_registry` runs on `on_update` and `on_trash` of Agent Configuration and on `on_update` of Mkaguzi Settings. It calls `AgentRegistry.load_from_db()`, which is meant to merge the `config_json` of active [Agent Configuration](../reference/agent-configuration.md) records into the registry defaults of the current process.

> **Unverified:** `load_from_db()` compares the stored **Agent Type** (`Financial`, title case) with the lowercase registry keys (`financial`). Read from the code, no entry matches and the defaults are not changed. The scheduler and the manual-run API do not depend on this merge: they read the active Agent Configuration directly. Not run.

### Hook entries that are not used

`override_whitelisted_methods`, `override_doctype_class`, `permission_query_conditions`, `has_permission`, `notification_config`, `before_request`, `after_request`, `auth_hooks` and `user_data_fields` are not set (the file contains them as commented examples). Permissions come from the DocType permission tables and from the checks in each method. `user_data_fields` is left unset on purpose: retention of audit records takes precedence over erasure.

## Scheduler events

| Trigger | Handler | Purpose |
|---|---|---|
| Cron `0 0 1 */3 *` | `mkaguzi.agents.scheduler.run_quarterly_agents` | Runs the first active Agent Configuration of each type with its default task. |
| Cron `0 6 1 1,4,7,10 *` | `mkaguzi.audit.doctype.audit_committee_briefing.audit_committee_briefing.create_quarterly_briefing` | Creates the quarterly [Audit Committee Briefing](../reference/audit-committee-briefing.md). |
| Cron `0 7 * * 1` | `mkaguzi.api.email_digest.send_weekly_digest` | Sends the weekly digest email. |
| Cron `0 2 * * *` | `mkaguzi.api.audit_universe_refresh.refresh_all_universe_records` | Refreshes every [Audit Universe](../reference/audit-universe.md) record. |
| Hourly | `mkaguzi.api.continuous_monitoring.run_all_due_rules` | Runs due [Continuous Monitoring Rules](../reference/continuous-monitoring-rule.md). |
| Hourly | `mkaguzi.security.doctype.security_analytics_engine.security_analytics_engine.run_active_engines` | Runs active [Security Analytics Engines](../reference/security-analytics-engine.md). |
| Daily | `mkaguzi.integration.sync.daily_reconciliation` | Calls `financial_controller.reconcile_gl_entries()`. |

The scheduler runs these jobs as the Administrator user. `run_quarterly_agents` takes its limits from Mkaguzi Settings through `get_scheduling_config` (defaults 1000, 500, 100 and 30). Both `run_all_due_rules` and `run_rule` are also whitelisted and check write permission on Continuous Monitoring Rule when a user calls them.

## Install, migrate and patches

| Hook | Handler | What it does |
|---|---|---|
| `before_install` | `mkaguzi.install.before_install` | Runs `heal_core_dashboard_chart`. |
| `after_install` | `mkaguzi.install.after_install` | Runs the seeders below. |
| `before_migrate` | `mkaguzi.install.before_migrate` | Runs `heal_core_dashboard_chart`, `seed_workflow_states` and `seed_audit_roles`. |

Seeders run by `after_install`, in order:

| Seeder | Result |
|---|---|
| `seed_workflow_states` | Adds 28 workflow states used by the app workflows (for example Planning, Fieldwork, Quality Review, Action in Progress, Pending Verification, Review Complete). A state is skipped when it exists. |
| `seed_audit_roles` | Inserts the nine roles with desk access: Audit Manager, Auditor, Audit Reviewer, Quality Reviewer, Audit Committee Member, Compliance Officer, Risk Manager, Chief Audit Executive, Management. |
| `seed_finding_templates`, `seed_common_finding_templates` | Finding templates for common audit issues. |
| `seed_audit_test_templates` | [Audit Test Template](../reference/audit-test-template.md) records. |
| `seed_report_templates` | Six [Report Templates](../reference/report-template.md). |
| `seed_compliance_requirements` | Ten frameworks: ISO 19011, 27001, 31000, SOX, GDPR, COSO ERM, COSO ICIF, PCI-DSS, NIST CSF, IIA IPPF. |
| `seed_ollama_models` | [Ollama Model](../reference/ollama-model.md) masters (kimi-k2, minimax-m3, glm-5.1, gpt-oss:120b, gpt-oss:20b, deepseek-v3.1, qwen3-coder:480b, qwen3:235b, llama3.1:70b, mistral) and sets the default model to `kimi-k2`. |
| `seed_agent_configurations` | `Default Financial`, `Default Risk` and `Default Compliance`: priority Medium, active, logging on, level INFO. |
| `seed_monitoring_rules` | `PI-DUP-BILL`, `PE-DUP-REF` and `JE-NO-REMARK` (disabled). |
| `seed_assignment_rules` | Assignment Rules `Audit Finding to Responsible Person`, `Corrective Action Plan to Responsible Person` and `Anomaly Alert to Audit Managers` (load balancing; created only when users with the Audit Manager role exist). |

`patches.txt` lists these one-off steps. The seeding patches call the same seeder functions, so a site that was installed before a seeder existed receives its data on the next migrate.

| Phase | Patch | Purpose |
|---|---|---|
| `[pre_model_sync]` | `mkaguzi.patches.v1_1.merge_audit_settings` | Copies the old Audit Settings values into Mkaguzi Settings before that DocType is removed. |
| `[post_model_sync]` | `mkaguzi.patches.setup_role_permissions` | Rebuilds the Custom DocPerm rows of the listed roles on eleven DocTypes. |
| | `mkaguzi.patches.create_sample_agent_configurations` | Calls `seed_agent_configurations`, which creates one active `Default <Type>` configuration per type. |
| | `mkaguzi.patches.v1_0.migrate_to_mkaguzi_settings` | Moves OpenRouter Settings values into Mkaguzi Settings and deletes that DocType. |
| | `mkaguzi.patches.v1_1.seed_extended_workpaper_templates` | Seeds 24 extra Audit Test Templates. |
| | `mkaguzi.patches.v1_1.set_ollama_cloud_provider` | Repoints a legacy `ai_provider` value to `ollama_cloud`. |
| | `mkaguzi.patches.v1_1.setup_ollama_model_master` | Seeds the Ollama Model master and converts the old fallback list into child rows. |
| | `mkaguzi.patches.v1_1.seed_default_agent_configurations` | Replaces the earlier demo configurations with one `Default <Type>` configuration per type. User-created configurations stay. |
| | `mkaguzi.patches.v1_1.merge_common_finding_template` | Copies Common Finding Template rows into Finding Template. |
| | `mkaguzi.patches.v1_1.seed_default_monitoring_rules` | Calls `seed_monitoring_rules`. |
| | `mkaguzi.patches.v1_1.seed_default_assignment_rules` | Calls `seed_assignment_rules`. |
| | `mkaguzi.patches.v1_1.remove_retired_agent_configurations` | Deletes Agent Configurations of the retired Discovery, Notification and Asset agent types. Logs, alerts and findings stay. |

## Fixtures

`bench migrate` imports every JSON file in `mkaguzi/fixtures/` and overwrites matching records. The folder holds three files:

| File | Contents |
|---|---|
| `custom_field.json` | Custom Fields `Audit GL Entry-engagement_reference` and `Audit GL Entry-sampling_strategy`. |
| `email_template.json` | Ten Email Templates named `Mkaguzi - ...`: Finding Assigned, Finding Overdue, CAP Status Update, Engagement Status Change, Engagement Quality Review Required, Report Issued, CAP Overdue, Anomaly Alert, Follow-up Due, Audit Committee Briefing. |
| `notification.json` | Seven Notifications, listed below. |

The `fixtures` entry in `hooks.py` filters what `bench export-fixtures` writes: Custom Field and Number Card with module Mkaguzi, six Workspaces, Email Template and Notification named like `Mkaguzi%`, a list of workflow states, and the nine roles. Only the three files above exist in `fixtures/`; the number cards, workspaces and workflows ship from their module folders.

| Notification | DocType | Event | Recipients |
|---|---|---|---|
| Mkaguzi - Finding Assigned | Audit Finding | Value Change on `responsible_person` | Responsible person |
| Mkaguzi - Finding Overdue | Audit Finding | Days After (1) the target date, while Open, Action in Progress or Pending Verification | Responsible person |
| Mkaguzi - CAP Status Update | Corrective Action Plan | Value Change on `status` | Responsible and accountable person |
| Mkaguzi - Engagement Quality Review | Audit Engagement | Value Change on `status`, when the status is Quality Review and a quality reviewer is set | Quality reviewer |
| Mkaguzi - Audit Report Issued | Audit Report | Submit, when `report_status` is Issued | Prepared by, reviewed by, approved by |
| Mkaguzi - CAP Overdue | Corrective Action Plan | Days After (1) the target date, while not Completed or Cancelled | Responsible and accountable person |
| Mkaguzi - Anomaly Alert High Severity | Anomaly Alert | New, when severity is High or Critical | Role Internal Auditor |

## Add your own hooks

Another app can react to the same events with its own `hooks.py`. Frappe merges `doc_events` across apps, so your handler runs in addition to the Mkaguzi handler:

```python
# hooks.py of your app
doc_events = {
    "Audit Finding": {"on_update": "my_app.audit.notify_on_critical"},
}

# my_app/audit.py
import frappe

def notify_on_critical(doc, method=None):
    if doc.risk_rating == "Critical":
        frappe.publish_realtime("critical_finding", {"name": doc.name})
```

Recipes that need a change inside Mkaguzi itself (adding a DocType to the audit trail, adding an agent type) are in [Extending Mkaguzi](./extending-mkaguzi.md).
