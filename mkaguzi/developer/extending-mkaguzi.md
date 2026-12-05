---
title: Extending Mkaguzi
order: 40
---

This page gives recipes for the common extensions: auditing another DocType, adding a monitoring rule, adding an agent type, adding or changing a report, changing notifications and seeding data. Each recipe says where the code lives, what you change, and what to know before you rely on the result. Read [Architecture](./architecture.md) and [Hooks and events](./hooks-and-events.md) first. Work in a custom app where you can; the recipes say when a change has to be made inside the `mkaguzi` app.

## Record another DocType in the audit trail

The trail is written by document events. `hooks.py` binds the handlers to a fixed list of ERPNext DocTypes, and the handlers create an [Audit Trail Entry](../reference/audit-trail-entry.md) only when the DocType maps to Financial, HR, Payroll, Inventory or Access.

**In your own app.** Bind your own handler and call the same entry builder. The **Module** field of an Audit Trail Entry also accepts `Other`.

```python
# hooks.py of your app
doc_events = {
    "Asset": {
        "after_insert": "my_app.audit.record_create",
        "on_submit": "my_app.audit.record_submit",
        "on_cancel": "my_app.audit.record_cancel",
    },
}

# my_app/audit.py
from mkaguzi.api.audit_api import audit_api

def record_create(doc, method=None):
    audit_api._create_audit_entry(doc, "CREATE", "Other")

def record_submit(doc, method=None):
    audit_api._create_audit_entry(doc, "SUBMIT", "Other")

def record_cancel(doc, method=None):
    audit_api._create_audit_entry(doc, "CANCEL", "Other")
```

The valid **Operation** values are `CREATE`, `UPDATE`, `DELETE`, `SUBMIT`, `CANCEL` and `RENAME`; any other value fails with `Invalid operation: <value>`. The valid **Module** values are Financial, HR, Payroll, Inventory, Access and Other.

**Inside the `mkaguzi` app.** Add the DocType to the `doc_events` lists in `hooks.py` and to the mapping in `get_module_for_doctype` in `integration/sync.py`. To change how it is rated, edit `assess_risk_level` and `requires_manual_review` in the same file.

**Notes.**
- `_create_audit_entry` starts with an underscore: it is internal to Mkaguzi and its signature can change between releases.
- The entry is inserted only when the user who saves the document has create permission on Audit Trail Entry. Otherwise the error is caught, logged under the title `Audit Entry`, and the source document is saved without an entry.
- The risk level and review flag of the entry come from `_assess_operation_risk` and `_requires_review` (see [Hooks and events](./hooks-and-events.md)). They do not read `assess_risk_level`.
- The [Audit Doctype Catalog](../reference/audit-doctype-catalog.md) is a separate record of discovered DocTypes. Adding a DocType to it does not add a hook.

## Add a continuous monitoring rule

A rule is a record, not code. Create it in the Desk or seed it. See [Continuous monitoring](../workflows/continuous-monitoring.md) for the form and [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) for the fields.

| Rule type | Fields it reads | Result |
|---|---|---|
| Query Filter | `target_doctype`, `filter_json` | Every record that matches the filters (up to 500). |
| Threshold | `threshold_field`, `threshold_operator` (`==`, `!=`, `>`, `>=`, `<`, `<=`, `between`, `in`), `threshold_value` | Records where the field breaches the value (up to 500). `between` and `in` take a JSON array. |
| Duplicate | `duplicate_fields` (comma-separated), `filter_json` | Every record that shares the combined values with another record; blank values do not count as duplicates (looks at the newest 2000). |
| Missing Value | `threshold_field` as the field to check, `filter_json` | Records where the field is empty or null (up to 500). |
| Date Range | `threshold_field` as the date field, `threshold_operator`, `threshold_value` | With `between` (the default), records whose date lies between the `[start, end]` pair; otherwise records whose date satisfies the single comparison (`<`, `<=`, `>`, `>=`) against the value. |
| Custom Method | `custom_method` | Records returned by your function. |

To seed rules from code, add a dictionary to `DEFAULT_MONITORING_RULES` in `install.py` (keys are the field names above plus `rule_code`, `rule_name`, `severity`, `risk_category`, `control_objective`) and add a patch that calls `seed_monitoring_rules()`. The seeder skips a rule whose `rule_code` already exists, sets `run_frequency` to Daily, `enabled` to 1 and `auto_create_anomaly_alert` to 1 unless the dictionary says otherwise.

### Custom Method rules

The path in **Custom Method** is called as `fn(rule=<rule document>)` and must return a list of dictionaries. Each item may contain `source_doctype` (default: the rule's target DocType), `source_record` and `details` (default: the item itself). Non-dictionary items are ignored; a return value that is not a list is logged and produces no exceptions.

```python
# mkaguzi/custom/rules.py  (inside the mkaguzi package)
import frappe

def unapproved_large_payments(rule):
    rows = frappe.get_all(
        "Payment Entry",
        filters={"docstatus": 1, "paid_amount": [">", 500000]},
        fields=["name", "paid_amount", "party"],
        limit=200,
    )
    return [
        {"source_doctype": "Payment Entry", "source_record": r.name,
         "details": {"party": r.party, "paid_amount": r.paid_amount}}
        for r in rows
    ]
```

Set **Custom Method** to `mkaguzi.custom.rules.unapproved_large_payments`.

**Notes.**
- The path has to start with `mkaguzi.`. The form refuses anything else with `Custom Method must start with 'mkaguzi.' for security reasons`, and the engine with `Custom Method '<path>' must start with 'mkaguzi.' for security reasons`. Place the function inside the `mkaguzi` package so that a rule can call it.
- The same exception is not created twice while an earlier one for the same rule and record is New, Under Review or Confirmed.
- The fields **Auto-Create Finding**, **Notify Role** and **Notify User** are reference settings that no automatic action depends on. **Auto-Create Anomaly Alert** is read.
- Rule types and **Run Frequency** are fixed by the Select options.

> **Unverified:** With **Run Frequency** `On Demand` the engine stores an empty **Next Run**, and the hourly job also selects rules with an empty **Next Run**. Read from the code, an enabled On Demand rule runs on every hourly pass. Not run.

## Add an agent type

An agent is a subclass of `AuditAgent`. Create it in your own app:

```python
# my_app/agents/inventory_agent.py
from mkaguzi.agents.agent_base import AuditAgent

class InventoryAgent(AuditAgent):
    def execute_task(self, task_data):
        task_type = task_data.get("task_type")
        if task_type == "count_variance":
            finding = self.create_audit_finding(
                finding_title="Stock count variance above tolerance",
                finding_type="Control Deficiency",
                severity="Medium",
                condition="Variance of more than 5 percent on three items.",
                criteria="Counts agree with the stock ledger within tolerance.",
            )
            return {"status": "success", "findings": [finding]}
        return {"status": "error", "error": f"Unknown task type: {task_type}"}
```

The result dictionary decides what the executor records. A `findings` list whose items carry `name` and `severity` fills `total_findings`, `critical_findings`, `high_severity_findings` and `finding_ids` of the [Agent Execution Log](../reference/agent-execution-log.md) and queues the AI review of those findings. `create_audit_finding` returns that item.

Register the type with the registry before it is used:

```python
from mkaguzi.agents.agent_registry import AgentRegistry

AgentRegistry.register(
    "inventory",
    "my_app.agents.inventory_agent.InventoryAgent",
    "Stock count analysis",
    "audit",
    {"log_level": "INFO"},
)
```

Run an agent with `mkaguzi.agents.scheduler.run_agent_manually` (arguments `agent_type`, `task_type`, `task_data`). It accepts the type in any letter case, routes through `AgentExecutor`, writes the log and queues the AI review. See the [API reference](./api-reference.md).

**Notes.**
- `register` changes a dictionary in the memory of the current process. Nothing in the app calls it for a third-party type, so it has to run in every process that uses the type (web, background worker, scheduler) before the type is used. To make the type permanent for the whole app, add the entry to `AgentRegistry._registry` in `agents/agent_registry.py`.
- **Agent Type** on [Agent Configuration](../reference/agent-configuration.md) offers Financial, Risk and Compliance, and on the Agent Execution Log Financial, Risk, Compliance and Unknown. The executor writes `Unknown` in the log for any other type. To store a configuration for a new type, add the option to the Select field first (Customize Form), because the configuration is validated against the registry with the type in lower case.
- The quarterly job (`run_quarterly_agents`) and `DEFAULT_TASKS` in `agents/scheduler.py` define tasks for Financial, Risk and Compliance only. A new type runs only when you call it with an explicit `task_type`.
- `mkaguzi.agents.get_agent_tasks` returns a fixed list of task descriptions for the three built-in types.
- Agents keep no state between runs: a new object is created for each call.

> **Unverified:** `mkaguzi.agents.execute_agent` compares `agent_type.title()` (for example `Financial`) with the lowercase registry keys. Read from the code, it rejects every type with `Unknown agent type: <type>. Available: <list>`. Use `mkaguzi.agents.scheduler.run_agent_manually` instead. Not run.

## Add or change a report

Script Reports in Mkaguzi follow the standard Frappe layout: a folder `<module>/report/<report_name>/` with three files.

| File | Content |
|---|---|
| `<report_name>.json` | The Report record: `report_type` `Script Report`, `is_standard` `Yes`, `ref_doctype`, `module` and a `roles` list that decides who can run it. |
| `<report_name>.py` | `execute(filters=None)` returning `columns, data`. |
| `<report_name>.js` | `frappe.query_reports["<Report Name>"] = { filters: [...] }` with the filter definitions. |

The CAP Aging Report is a compact example: `execute` calls `get_columns()` and `get_data(filters)`, and each column is a dictionary:

```python
def get_columns():
    return [
        {"label": _("CAP ID"), "fieldname": "name", "fieldtype": "Link",
         "options": "Corrective Action Plan", "width": 160},
        {"label": _("Days Overdue"), "fieldname": "days_overdue",
         "fieldtype": "Int", "width": 110},
    ]
```

To add a column to an existing report, add an entry to `get_columns()` in its `.py` file and put the matching `fieldname` in each row that `get_data` returns. To add a filter, add it to the `filters` list in the `.js` file and read it from `filters` in `get_data`. In your own app, create the same three files in a module of your app. After you add a report folder, run `bench migrate` so that the Report record is imported. The shipped reports are described under [Reports](../reports/cap-aging-report.md).

**Notes.** Number cards that call a method (`mkaguzi.api.audit_kpis.*`, `mkaguzi.api.auditor_utilization.*`) are listed in [Number cards and charts](../administration/number-cards-and-charts.md).

## Change notifications and email templates

The seven Notifications and ten Email Templates ship in `mkaguzi/fixtures/` and are imported, overwriting existing records of the same name, on every `bench migrate`. See [Hooks and events](./hooks-and-events.md) for the list.

- To change recipients, condition or message permanently, edit the record in `fixtures/notification.json` (or `email_template.json`) in the app, so that migrate does not undo the change.
- To keep your own variant without editing the app, create a Notification with a different name (not starting with `Mkaguzi`) and disable the shipped one. The shipped record is imported again on each migrate, so check its **Enabled** setting after you migrate.
- Outgoing mail from code (`frappe.sendmail`) is sent by the weekly digest, the AI severity-mismatch alert, the Annual Audit Plan, the Audit Engagement and Audit Finding controllers, and several DocType controllers. Those messages are built in code, not from the Email Template records.

**Notes.** The anomaly alert Notification addresses the role `Internal Auditor`, which `seed_audit_roles` does not create ([Roles and permissions](../getting-started/roles-and-permissions.md)). Create that role, or change the recipient, so that the notification reaches someone. Each Notification carries its own message; the Email Template records are for messages you send by hand.

## Seed data with a patch

Add a module `my_app/patches/seed_things.py` with `execute()` and list it under `[post_model_sync]` in your `patches.txt`. Follow the Mkaguzi pattern: check whether the record exists first, so that the patch is safe to run again, and call `insert(ignore_permissions=True)`. `seed_monitoring_rules` in `install.py` is a short example. Existing patch modules are listed in [Hooks and events](./hooks-and-events.md).

## Related pages

- [Architecture](./architecture.md)
- [Hooks and events](./hooks-and-events.md)
- [API reference](./api-reference.md)
- [Agents and Ollama](../workflows/agents-and-ollama.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
