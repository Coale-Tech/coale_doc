---
title: Agent Execution Log
order: 460
---

One record for each task an audit agent ran: what was run, by whom, how long it took, the findings it raised and the full output or error. Audit managers and auditors use it to review agent activity and trace findings back to a run, and the Agent Executions and Failed Agent Runs number cards count its records.

**Module:** Audit. **Kind:** tracks changes, import allowed.

![Agent Execution Log list view with a sample record](../images/agent-execution-log-01-list.png)

![Agent Execution Log form, Details tab with sample data](../images/agent-execution-log-02-form.png)

## Naming

Naming rule `default`.

Title field: `agent_id`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Agent Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Agent ID** | `agent_id` | Data | v |  |  | Generated per run as <agent type lower case>_<10 character hash>. List view. List filter. |
| **Agent Type** | `agent_type` | Select | v |  | `Financial`, `Risk`, `Compliance`, `Unknown` | Financial, Risk, Compliance or Unknown (unknown agent types are logged as Unknown). List view. List filter. |
| **Agent Name** | `agent_name` | Data |  |  |  | Defaulted from agent_type on save when blank. Read-only. |
| **Agent Version** | `agent_version` | Data |  | `1.0.0` |  |  |
| **Execution Mode** | `execution_mode` | Select |  |  | `Synchronous`, `Background`, `Scheduled` | Always Synchronous for logs written by the executor, including scheduled runs. List filter. |
| **Priority** | `priority` | Select |  | `Medium` | `Low`, `Medium`, `High`, `Critical` | List filter. |

### Audit Context

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Engagement** | `engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) |  |
| **Working Paper** | `working_paper_reference` | Link |  |  | -> [Working Paper](working-paper.md) |  |

### Task Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Task Type** | `task_type` | Data | v |  |  | The task identifier passed to the agent, such as analyze_transactions. List view. List filter. |
| **Task Name** | `task_name` | Data |  |  |  | Display form of task_type: underscores to spaces, title case. |
| **Task Category** | `task_category` | Data |  |  |  |  |
| **Triggered By** | `triggered_by` | Link |  |  | -> `User` | The session user that ran the task; Administrator when run by the scheduler. |
| **Schedule Info** | `schedule_info` | Data |  |  |  |  |

### Timing Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Start Time** | `start_time` | Datetime | v |  |  | Set to the end time minus the run duration. List view. |
| **End Time** | `end_time` | Datetime |  |  |  |  |
| **Duration (Seconds)** | `duration_seconds` | Float |  |  |  | Measured around the agent call and recalculated from start and end time on save. List view. Precision 2. |
| **Queue Wait (Seconds)** | `queue_wait_seconds` | Float |  |  |  | Precision 2. |

### Status Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Status** | `status` | Select | v |  | `Pending`, `Running`, `Completed`, `Failed`, `Cancelled`, `Timeout` | Completed when the agent returned, Failed when it raised; a result containing status error is still Completed. List view. List filter. |
| **Progress** | `progress_percentage` | Percent |  |  |  |  |
| **Retry Count** | `retry_count` | Int |  | `0` |  | Incremented on the original log each time Retry Execution is used. |
| **Max Retries** | `max_retries` | Int |  | `3` |  | Default 3; retries are blocked at this limit. |

### Execution Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Execution Summary** | `execution_summary` | Text |  |  |  | Not written by the executor; the cancel call in mkaguzi.api.agents writes a JSON summary of who cancelled and when, and mkaguzi.api.agents.execute_agent writes a summary of the run. |
| **Input Data** | `input_data` | Code |  |  | JSON | Contains only the task type; task parameters are not recorded. |
| **Output Data** | `output_data` | Code |  |  | JSON | Full agent result as JSON; same content as result_json. |
| **Result JSON** | `result_json` | Code |  |  | JSON | Full agent result as JSON. |

### Generated Findings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Findings Generated** | `findings_generated` | Check |  | `0` |  |  |
| **Finding IDs** | `finding_ids` | Text |  |  |  | Comma-separated list of Audit Finding IDs Comma-separated Audit Finding names created by the run; it drives the AI review job and the View Findings button. |
| **Total Findings** | `total_findings` | Int |  | `0` |  | Number of findings in the result. |
| **Critical Findings** | `critical_findings` | Int |  | `0` |  | Count of findings with severity Critical. |
| **High Severity Findings** | `high_severity_findings` | Int |  | `0` |  | Count of findings with severity High. |

### Performance Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Records Processed** | `records_processed` | Int |  | `0` |  | Only set when a result reports records_processed. |
| **Records/Second** | `records_per_second` | Float |  |  |  | Records processed divided by duration, 2 decimals. Precision 2. |
| **Memory Usage (MB)** | `memory_usage_mb` | Float |  |  |  | Precision 2. |
| **CPU Usage (%)** | `cpu_usage_percent` | Percent |  |  |  |  |

### Error Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Error Occurred** | `error_occurred` | Check |  | `0` |  |  |
| **Error Message** | `error_message` | Text |  |  |  |  |
| **Error Type** | `error_type` | Data |  |  |  | Set to Exception whenever an error message exists. |
| **Error Traceback** | `error_traceback` | Code |  |  | Python |  |

### Audit Trail

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only. |
| **Creation Date** | `creation_date` | Datetime |  |  |  | Read-only. |
| **Modified By** | `modified_by` | Link |  |  | -> `User` | Read-only. |
| **Modified Date** | `modified_date` | Datetime |  |  |  | Read-only. |

### Test Evidence

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Evidence** | `test_evidence` | Table |  |  | -> `Agent Test Evidence` (child table) | Child table of Agent Test Evidence; no built-in agent writes rows, so it is filled manually. |

### Test Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Tests** | `total_tests` | Int |  | `0` |  | Calculated from test_evidence rows. Read-only. |
| **Passed Tests** | `passed_tests` | Int |  | `0` |  | Count of test_evidence rows with status Pass. Read-only. |
| **Failed Tests** | `failed_tests` | Int |  | `0` |  | Count of test_evidence rows with status Fail. Read-only. |
| **Exception Rate** | `exception_rate` | Percent |  |  |  | Failed tests as a percentage of total tests. Read-only. |

### Additional Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notes** | `notes` | Text |  |  |  |  |
| **Tags** | `tags_field` | Data |  |  |  |  |
| **Custom Variables** | `custom_variables` | Code |  |  | JSON |  |

## Child tables

### Agent Test Evidence

Child table in field `test_evidence` (**Test Evidence**).

A row of the Test Evidence table on an Agent Execution Log. Each row records one test or check performed in a run with its outcome, severity, timing, records processed and result data.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Name** | `test_name` | Data | v |  |  | List view. |
| **Test Status** | `test_status` | Select | v |  | `Pass`, `Fail`, `Warning`, `Error`, `Skipped` | Pass and Fail rows feed the parent's pass count and exception rate; Warning, Error and Skipped only add to the total. List view. |
| **Severity** | `severity` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Optional rating of the result: Low, Medium, High or Critical. List view. |
| **Execution Time (ms)** | `execution_time_ms` | Int |  | `0` |  |  |
| **Records Processed** | `records_processed` | Int |  | `0` |  | List view. |
| **Threshold Breached** | `threshold_breached` | Check |  | `0` |  | Reference information only. |

#### Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Result Data** | `result_data` | Text |  |  |  |  |
| **Error Message** | `error_message` | Text |  |  |  |  |

- The parent counts rows to fill `total_tests`, `passed_tests` (rows with Test Status Pass), `failed_tests` (rows with Fail) and `exception_rate`.
- No built-in agent writes rows to this table; they are entered by users.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Internal Auditor | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Auditor | v |  |  |  | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- [Working Paper](working-paper.md): via `working_paper_reference`
- `User` (stock Frappe/ERPNext DocType): via `triggered_by`, `created_by`, `modified_by`

## Behaviour

- The agent executor writes one log per task after the task finishes, whether it is triggered from the quarterly schedule, the Run Agent buttons or an API call. Status is `Completed` when the agent returned a result and `Failed` when running it raised an exception or the agent type is unknown. An agent that returns a result containing `status: error` (for example a missing parameter or unknown task type) is still logged as `Completed`; read `output_data` to see the agent's own status. The log is inserted with the caller's permissions and committed immediately; if the insert fails the failure is written to the server log and the run result is still returned to the caller.
- Fields written for each run: `agent_id` (`<type>_<10 character hash>`), `agent_type` (Financial, Risk, Compliance or Unknown), `task_type`, `task_name` (the task type with underscores replaced by spaces, in title case), `task_category` `Agent Task`, `execution_mode` `Synchronous`, `priority` `Medium`, `triggered_by` (the user, or Administrator for scheduled runs), `start_time` (end time minus duration), `end_time`, `duration_seconds`, `progress_percentage` (100 on success, 0 on error), `input_data` (only `{task_type}`; task parameters are not stored), `output_data` and `result_json` (the full result as JSON) and, on failure, `error_occurred` 1, `error_message`, `error_traceback` and `error_type` `Exception`.
- Findings: when the result contains findings, `findings_generated` is set to 1, `total_findings` is the count, `critical_findings` and `high_severity_findings` count those severities, and `finding_ids` holds the Audit Finding names separated by commas. The log is committed first, then an AI review job is queued for it (see AI review).
- AI review: when the result has findings that carry an Audit Finding name, a background job `mkaguzi.agents.ai_reviewer.review_agent_findings` is queued after the log commits (long queue, 600 second timeout). The job exits without action when AI Review is disabled in Mkaguzi Settings. Otherwise it keeps the findings that meet `Minimum Severity for Review` (All, or the chosen level and above), limits them to `Max Findings per Agent Run` (default 20) and reviews each one in turn (see the AI reviewer notes). The job tries to append `AI Review: <n>/<m> findings reviewed successfully` to a field called `execution_details`; the log has no such field, so no review summary is stored on the log. The outcome is recorded on each Audit Finding.
- Validation on save: `End Time cannot be before Start Time`; `Invalid Status. Must be one of: Pending, Running, Completed, Failed, Cancelled, Timeout`; `Retry count cannot exceed max retries`.
- On save the controller recalculates `duration_seconds` from the start and end time, fills `agent_name` when blank (Financial Agent, Risk Assessment Agent, Compliance Verification Agent), sets `created_by`, `creation_date`, `modified_by` and `modified_date`, and sets `records_per_second` to records processed divided by duration (2 decimals) when both are above zero.
- Test summary: when `test_evidence` has rows, `total_tests` is the row count, `passed_tests` counts rows with status Pass, `failed_tests` counts Fail, and `exception_rate` is failed divided by total as a percentage (2 decimals). Warning, Error and Skipped rows count only in the total.
- Realtime: after insert it publishes `agent_execution_started`; on update, when `status` is Completed, Failed, Cancelled or Timeout, it publishes `agent_execution_completed`. An open form for the same agent reloads, and a dialog `Agent execution <agent id> completed with status: <status>` is shown.
- A change of `status` on an existing log adds an Info comment `Status changed from <old> to <new>` to the document timeline (hook `log_status_change`).
- Form buttons: `Retry Execution` (group Actions; shown when status is Failed and `retry_count` is below `max_retries`) re-runs the agent type with the stored `input_data`; `Cancel Execution` (group Actions, with the confirmation `Are you sure you want to cancel this execution?`; shown for Pending or Running); `View Findings` (shown when findings exist) navigates to each listed finding in turn, so the last finding stays open; `View Dashboard` (group Navigation) opens the list view filtered to the same agent type. A Running log reloads itself every 5 seconds. Changing `agent_type` on the form fills `agent_name` from the same mapping the controller uses. > **Unverified:** the Retry and Cancel buttons call `mkaguzi.agents.doctype.agent_execution_log.agent_execution_log.<function>`, and no module exists at that path in the app; the same functions are defined at `mkaguzi.audit.doctype.agent_execution_log.agent_execution_log.<function>` and can be called through that path.
- Retry rules: only Failed logs can be retried (`Only failed executions can be retried`) and not beyond the limit (`Maximum retry attempts reached`). A retry increments `retry_count` on the original log and runs the agent type again with the stored `input_data`, which holds the task type only, so default parameters apply. The new run writes its own log.
- Cancel rules: only Pending or Running logs (`Only Pending or Running executions can be cancelled`). It sets status Cancelled and an end time and leaves any running process to finish. The executor writes final statuses only, so logs of normal runs are never Pending or Running.
- Status Timeout is a value you can set by hand; the Failed Agent Runs number card counts logs with status Failed or Timeout.
- Fields `agent_version`, `schedule_info`, `queue_wait_seconds`, `memory_usage_mb`, `cpu_usage_percent`, `engagement_reference`, `working_paper_reference`, `notes`, `tags_field`, `custom_variables` and `execution_summary` are filled by users. `records_processed` is set when a result contains `records_processed`; otherwise enter it yourself.
- Role permissions: System Manager, Internal Auditor and Audit Manager read, write, create and delete; Auditor read.

## Related pages

- [Reference index](README.md)
