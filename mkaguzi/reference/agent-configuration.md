---
title: Agent Configuration
order: 450
---

Defines how an audit agent (Financial, Risk or Compliance) runs: whether it is active, its JSON parameters, and resource and monitoring preferences. The scheduled quarterly run and the Run Agent buttons read the active configuration to decide which agents to run and with which parameters. Audit managers and system managers maintain it; installation creates one active default per agent type.

**Module:** Audit. **Kind:** tracks changes, import allowed.

![Agent Configuration list view with a sample record](../images/agent-configuration-01-list.png)

![Agent Configuration form, Details tab with sample data](../images/agent-configuration-02-form.png)

## Naming

Naming rule `default`.

Title field: `configuration_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Configuration - Agent Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Agent Type** | `agent_type` | Select | v |  | `Financial`, `Risk`, `Compliance` | Select of Financial, Risk, Compliance; must match a registered agent type. |
| **Configuration Name** | `configuration_name` | Data | v |  |  | Title of the record; installation creates Default Financial, Default Risk and Default Compliance. Unique. |
| **Is Active** | `is_active` | Check |  | `1` |  | Only active configurations are picked up by scheduled and run-all executions and by registry reload. |
| **Description** | `description` | Text |  |  |  |  |
| **Priority** | `priority` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Select value used only as a text sort key by the manual run API and get_agent_config. |

### Configuration - Configuration Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Configuration JSON** | `config_json` | Code |  |  | JSON | Agent-specific configuration in JSON format (e.g., {"max_batch_size": 1000}) JSON object merged over the registry defaults for the agent type; installation seeds it with the type's default parameters taken from Mkaguzi Settings. |
| **Execution Schedule (Cron)** | `execution_schedule` | Data |  |  |  | Cron expression for scheduled execution (e.g., '0 2 * * *' for daily at 2 AM) Note field for your own records; agents run from the quarterly schedule, the buttons and the API. |
| **Timeout (Seconds)** | `timeout_seconds` | Int |  | `300` |  | Maximum execution time before timeout Copied into the run parameters by the manual run API as a reference value. |

### Resources - Resource Limits

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Max Memory (MB)** | `max_memory_mb` | Int |  | `512` |  | Maximum memory allocation in megabytes Copied into the run parameters by the manual run API as a reference value. |
| **Max CPU (%)** | `max_cpu_percent` | Int |  | `80` |  | Maximum CPU usage percentage Validated between 1 and 100 when set; reference information only. |
| **Max Concurrent Tasks** | `max_concurrent_tasks` | Int |  | `1` |  | Maximum number of concurrent tasks Validated as positive when set; reference information only. |

### Monitoring - Monitoring

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Logging** | `enable_logging` | Check |  | `1` |  | Reference preference; the executor always writes an Agent Execution Log. |
| **Log Level** | `log_level` | Select |  |  | `DEBUG`, `INFO`, `WARNING`, `ERROR` | Reference information only. |
| **Notify on Failure** | `notification_on_failure` | Check |  | `1` |  | Reference preference (default on); no automatic action depends on it. |

### Audit Trail - Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Link |  |  | -> `User` | Set to the saving user on first save when blank. Read-only. |
| **Modified By** | `modified_by` | Link |  |  | -> `User` | Read-only. |
| **Notes** | `notes` | Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Internal Auditor | v |  |  |  | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `created_by`, `modified_by`

## Behaviour

- Saving validates `config_json` and the resource limits. `Configuration JSON must be an object/dictionary` appears when the JSON is valid but not an object; `Invalid JSON format in Configuration` appears when it does not parse; `Unknown agent type: <type>` appears when the type is not in the agent registry (registered types are financial, risk and compliance).
- Resource limit checks reject negative values: `Timeout must be greater than 0 seconds`, `Max Memory must be greater than 0 MB`, `Max CPU must be between 0 and 100 percent`, `Max Concurrent Tasks must be greater than 0`. A value of 0 is treated as not set.
- On save the controller sets `created_by` (when blank) and the modified-by user, and sets `priority` to `Medium` when blank.
- On update and on delete the controller (and an identical hook in `hooks.py`) calls `AgentRegistry.load_from_db`, as does saving Mkaguzi Settings. That method reads the `config_json` of every active configuration and merges it into the in-process default configuration of the matching registry entry. It looks the entry up using the stored `agent_type` value exactly as written (`Financial`, `Risk`, `Compliance`) while the registry keys are `financial`, `risk` and `compliance`; on a site that stores the standard Select values no registry entry matches, so the registry defaults do not change. Configuration changes take effect through the run-time merge described next. Registry defaults themselves are built from Mkaguzi Settings when the worker process starts.
- A run resolves its parameters in this order: registry defaults for the agent type (built from Mkaguzi Settings), overridden by the keys of the selected configuration's `config_json`. The executor does the merge for every run. The manual run API (`run_agent_manually`, also used by `Run This Agent Now` and `test_agent`) additionally copies `timeout_seconds` and `max_memory_mb` of the configuration into the parameters; the quarterly run and `run_all_agents` use `config_json` only.
- Parameters that the agents read: Financial agent `max_batch_size` (default 1000 records per task) and `fraud_threshold` (default 0.7); Risk agent `prediction_horizon_days` (30), `threshold_sensitivity` (0.5) and `min_data_points` (100). The Compliance agent reads no configuration keys. Other keys (for example `timeout_seconds`, `retry_count`, `log_level`, `benford_deviation_threshold`) are passed along with the run as reference parameters.
- The fields `execution_schedule`, `max_cpu_percent`, `max_concurrent_tasks`, `enable_logging`, `log_level` and `notification_on_failure` are reference settings that no scheduler or executor depends on. Agents are started by the quarterly cron, by the form buttons and by the API.
- Which configuration is used when several are active for one type: the quarterly run and `run_all_agents` take the first active record returned for each type (list order, no priority sort); the manual run API and `get_agent_config` take the first record in descending order of the stored `priority` text value (an alphabetical sort of `Critical`, `High`, `Low`, `Medium`, not a severity ranking). Keeping exactly one active configuration per type avoids ambiguity.
- Form buttons (group `Agents`, shown only on saved records to users with the Audit Manager or System Manager role): `Run This Agent Now` calls `mkaguzi.agents.scheduler.run_agent_manually` with the record's agent type only (the default task for that type; the configuration used is the active one picked by the rules above, not necessarily the open record) and shows the JSON result in a dialog; `Run All Agents Now` asks `Run all active agents now?` and calls `mkaguzi.agents.scheduler.run_all_agents`. Both freeze the screen while the agents run, because execution is synchronous.
- Default tasks: Financial `analyze_transactions` (limit 100), Risk `assess_financial_risk` (limit 100), Compliance `verify_compliance`.
- Helper functions in the controller module (whitelisted): `get_agent_config`, `get_all_agent_configurations`, `get_agent_config_schema`, `test_agent_config` (see the API reference).
- Role permissions: System Manager and Audit Manager read, write, create and delete; Internal Auditor read. The Audit GL Entry field `analyzed_by` and the Compliance Check field `verified_by` link to this DocType.
- Seeding: installation and the patches `create_sample_agent_configurations` and `v1_1.seed_default_agent_configurations` create one active configuration per type named `Default Financial`, `Default Risk` and `Default Compliance` (priority Medium, logging on, log level INFO, notify on failure on) with `config_json` set to the type's registry defaults. The latter patch first deletes the legacy demo configurations by name; `v1_1.remove_retired_agent_configurations` removes configurations of retired agent types.

## Related pages

- [Reference index](README.md)
