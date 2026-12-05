---
title: Agents and Ollama
order: 10
---

Mkaguzi ships three analysis agents (Financial, Risk and Compliance). An agent reads data that already exists on your site, applies fixed rules, and records what it found as [Audit Finding](../reference/audit-finding.md) records. Every run is written to an [Agent Execution Log](../reference/agent-execution-log.md). When AI review is switched on, each finding an agent raises is also sent to an Ollama model for a second opinion. This page covers the whole chain: the AI settings, the [Ollama Model](../reference/ollama-model.md) list, [Agent Configuration](../reference/agent-configuration.md), the quarterly run, the manual run buttons, what the agents create, the execution log, and the AI review of findings.

## Goal

By the end of this page you can:

- connect Mkaguzi to Ollama Cloud or to an Ollama server you run;
- keep one active agent configuration per agent type;
- run the agents on demand and understand the quarterly schedule;
- read an Agent Execution Log and trace a finding back to the run that raised it;
- read the AI review that is attached to an auto-created finding, and re-run it.

## Prerequisites

- The roles **System Manager** or **Audit Manager** to configure and run agents (see [Roles and permissions](../getting-started/roles-and-permissions.md)). **Auditor** can read execution logs; the role **Internal Auditor** can read configurations and read, write, create and delete logs.
- A **Default Company** in [Mkaguzi Settings](../getting-started/mkaguzi-settings.md), or a default company set for the site. Agents use it for the financial tasks. When both are empty the first Company on the site is used.
- For AI review: an Ollama Cloud API key, or the address of an Ollama server that is reachable from the site's server.
- The site scheduler must be running if you rely on the quarterly run (see [Scheduled jobs](../administration/scheduled-jobs.md)).

## How the pieces fit

| Piece | What it is | Where it lives |
|---|---|---|
| Agent | Code that runs one task type and returns a result | Financial, Risk, Compliance |
| Agent Configuration | Editable parameters and switches for one agent type | **Internal Audit** workspace > **Settings** > **Agent Configuration** |
| Agent Execution Log | One record per task that ran | **Internal Audit** workspace > **Audit Execution** > **Agent Execution Log** |
| Ollama Model | The list of model names you can pick for AI review | Search for **Ollama Model** in the awesome bar |
| AI settings | Provider, address, key, model, limits, prompt, notifications | [Mkaguzi Settings](../getting-started/mkaguzi-settings.md), tab **AI Review** |
| AI reviewer | Background job that reviews findings an agent raised | Runs automatically after an agent run |

## 1. Connect an AI provider

1. Open **Internal Audit** > **Settings** > **Mkaguzi Settings** and select the **AI Review** tab. Only a System Manager or an Audit Administrator can open this record.
2. Fill the fields below, then tick **Enable AI Review** and **Save**.

| Field label | Default | What it controls |
|---|---|---|
| **Enable AI Review** | off | Master switch. When off, no review is queued or run. |
| **AI Provider** | `ollama_cloud` | `ollama_cloud` is the hosted service and needs an API key. `ollama` is a server you run and needs no key. Any other stored value is treated as `ollama_cloud`. |
| **Ollama Base URL** | `https://ollama.com` | Address of the service. If you clear it, `https://ollama.com` is used for the cloud provider and `http://localhost:11434` for the local one. The environment variable `OLLAMA_BASE_URL` is read before those defaults. |
| **Ollama API Key** | blank | Password field, cloud provider only. May also come from the environment variable `OLLAMA_API_KEY`. It is sent only as a bearer token to the cloud address. |
| **Ollama Model** | `kimi-k2` after installation | The primary model. Link to the [Ollama Model](../reference/ollama-model.md) list. |
| **Ollama Fallback Models** | `minimax-m3`, `glm-5.1` after installation | Ordered list, tried one by one when the previous model fails. |
| **Max Tokens** | 1024 | Maximum length of each model reply. Must be greater than 0. |
| **Temperature** | 0.3 | Sampling temperature. Must be between 0 and 2. |
| **Max Findings per Agent Run** | 20 | Highest number of findings reviewed for one agent run. Must be greater than 0. |
| **Minimum Severity for Review** | All | `All`, `Critical`, `High` or `Medium`. Findings below the chosen level are not reviewed. Higher levels are included. |
| **Review Prompt Template** | blank | Optional custom prompt. Blank uses the built-in prompt. |
| **Notify on Severity Mismatch** | on | Send a notification when the AI severity differs from the agent severity. |
| **Notification Roles (comma-separated)** | `Audit Manager,System Manager` | Roles whose enabled users receive the mismatch notification. |

3. Press **Test AI Connection**. A dialog reports **Connection Successful** (and lists model names when the provider returns them) or **Connection Failed** with the reason. The button needs read permission on Mkaguzi Settings. The test sends one tiny message (8 tokens) to the first configured model; a successful result reads `Ollama connected at <base_url> (model: <model>)`.

Save refuses the form in these cases:

| Message | Cause | Fix |
|---|---|---|
| `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` | The address has no scheme, for example `ollama.com`. | Enter the full address. |
| `Ollama API Key is required when AI Review is enabled with Ollama Cloud` | **Enable AI Review** is on, the provider is `ollama_cloud` and the key is empty. | Paste the key, or switch the provider to `ollama`. |
| `Ollama Model is required when AI Review is enabled` | **Enable AI Review** is on and **Ollama Model** is empty. | Choose a model. |
| `Temperature must be between 0 and 2` | Value outside 0 to 2. | Correct the value. |
| `Max Tokens must be greater than 0` | Zero or negative. | Enter a positive number. |
| `Max Findings per Run must be greater than 0` | Zero or negative. | Enter a positive number. |

Saving Mkaguzi Settings also clears the cached `mkaguzi:` keys and reloads the agent registry, so agent defaults taken from the settings reach new runs. Worker processes that are already running can keep older defaults until they restart.

### What leaves your system

For each finding that is reviewed, only these fields are sent: title, finding category, risk rating, condition, criteria, cause, consequence, recommendation and financial impact. HTML is removed and each text field is cut to 2,000 characters; if the combined size is over 10,240 characters, each field is cut to 500. The destination is the address in **Ollama Base URL**: `https://ollama.com` for the cloud provider, or your own server for the local provider, in which case the data stays on that server. Ledger lines, journal lines and user data are not sent. Nothing is sent while **Enable AI Review** is off.

## 2. Maintain the Ollama Model list

1. Open **Ollama Model** (awesome bar) and press **New**.
2. Enter **Model Name** exactly as the provider publishes the tag, for example `gpt-oss:20b`. The name becomes the record name.
3. Leave **Cloud Model** ticked for hosted models. It is informational: the provider choice is made in Mkaguzi Settings, not here.
4. Optionally add a **Description** and save.

Installation creates ten models, all with **Cloud Model** ticked: `kimi-k2`, `minimax-m3`, `glm-5.1`, `gpt-oss:120b`, `gpt-oss:20b`, `deepseek-v3.1`, `qwen3-coder:480b`, `qwen3:235b`, `llama3.1:70b` and `mistral`. System Manager has full rights on the list; Audit Manager can read, write and create.

With the local provider, the models installed on your Ollama server (read from its `/api/tags` list, 5 second timeout) are tried after the configured ones. With the cloud provider only the configured models are used.

## 3. Review Agent Configuration

Installation creates three active configurations: **Default Financial**, **Default Risk** and **Default Compliance** (priority Medium, logging on, level INFO, notify on failure on). Each holds the registry defaults for its agent type as JSON.

1. Open **Internal Audit** > **Settings** > **Agent Configuration**.
2. Open a record, or press **New** and choose **Agent Type** (`Financial`, `Risk` or `Compliance`) and enter a **Configuration Name**.
3. Edit **Configuration JSON**. It must be a JSON object. Keys you set override the defaults for that agent type on every run.
4. Keep **Is Active** ticked on exactly one configuration per type (see the note below).
5. Save.

Fields on the **Configuration** tab:

| Field label | Used by the system |
|---|---|
| **Agent Type** | Required. Selects which agent the record belongs to. |
| **Configuration Name** | Required. Title shown in lists. |
| **Is Active** | Only active records are picked up by the quarterly run, **Run All Agents Now** and registry reloads. |
| **Priority** | Low, Medium, High, Critical. Used only as a text sort key when the manual run picks a record (see section 5). |
| **Configuration JSON** | Parameters merged over the defaults (below). |
| **Execution Schedule (Cron)**, **Timeout (Seconds)** | Timeout is copied into a manual run's parameters. |
| **Max Memory (MB)**, **Max CPU (%)**, **Max Concurrent Tasks**, **Enable Logging**, **Log Level**, **Notify on Failure** | Stored preferences. |

**Notes.** Agents start from the quarterly schedule, the buttons and the API; **Execution Schedule (Cron)** is a note field for your own records. **Max CPU (%)**, **Max Concurrent Tasks**, **Enable Logging**, **Log Level** and **Notify on Failure** are reference settings that no automatic action depends on; a log is always written regardless of **Enable Logging**. **Timeout (Seconds)** and **Max Memory (MB)** are passed to the run as reference parameters.

Parameters that the agents read from **Configuration JSON**:

| Agent | Key | Default | Meaning |
|---|---|---|---|
| Financial | `max_batch_size` | 1000 | Default number of records read per task. |
| Financial | `fraud_threshold` | 0.7 | Risk score above which a ledger entry counts as an anomaly. |
| Risk | `prediction_horizon_days` | 30 | Default forecast window for `predict_risks`. |
| Risk | `threshold_sensitivity` | 0.5 | Passed to the agent. |
| Risk | `min_data_points` | 100 | Minimum findings in the last 90 days before a prediction is attempted. |
| Compliance | none | | The Compliance agent reads no configuration keys. |

Other keys in the seeded JSON (for example `timeout_seconds`, `retry_count`, `log_level` or the Benford and duplicate thresholds) are carried to the agent but are not consulted by the current tasks.

Saving checks:

| Message | Cause |
|---|---|
| `Configuration JSON must be an object/dictionary` | The text is valid JSON but not an object, for example `[1, 2]`. |
| `Invalid JSON format in Configuration` | The text does not parse, for example `{bad`. |
| `Timeout must be greater than 0 seconds` | **Timeout (Seconds)** is negative. |
| `Max Memory must be greater than 0 MB` | **Max Memory (MB)** is negative. |
| `Max CPU must be between 0 and 100 percent` | **Max CPU (%)** is outside the range. |
| `Max Concurrent Tasks must be greater than 0` | **Max Concurrent Tasks** is negative. |
| `Unknown agent type: <type>` | Only possible through the API, because **Agent Type** is a selection. |

A value of 0 in a limit field is treated as not set.

**Keep one active configuration per type.** When several are active for one type, the quarterly run and **Run All Agents Now** use the first active record the database returns (no priority ordering); the manual run uses the record with the highest stored **Priority** text in alphabetical order (`Medium` sorts above `Low`, `High` and `Critical`). Having exactly one active record per type avoids both ambiguities.

## 4. The quarterly run

The scheduler runs `mkaguzi.agents.scheduler.run_quarterly_agents` at 00:00 on the 1st of January, April, July and October (cron `0 0 1 */3 *`). For each agent type that has at least one active configuration, it takes the first active record and passes its **Configuration JSON** to the agent.

| Type | Tasks, in order | Limits taken from Mkaguzi Settings |
|---|---|---|
| Financial | `analyze_transactions`, then `detect_fraud` | **Financial Analysis Limit** (default 1000), **Fraud Detection Limit** (default 500) |
| Risk | `assess_financial_risk`, then `predict_risks` | **Risk Assessment Limit** (default 100), **Risk Prediction Days Ahead** (default 30) |
| Compliance | `verify_compliance` | none |

The limits are on the **Scheduling** section of the **System** tab. The job writes one Agent Execution Log per task and finishes with a message such as `3/3 agents executed successfully`.

> **Notes.** The hourly scheduler events run continuous monitoring rules and the security analytics engines, not agents (see [Scheduled jobs](../administration/scheduled-jobs.md)). The `detect_fraud` task works on a list of transactions in its input; the quarterly run passes none, so that task records a result with no patterns. Pass the transactions through the API to analyse them.

## 5. Run agents on demand

1. Open an [Agent Configuration](../reference/agent-configuration.md) record that is already saved. The buttons appear in the **Agents** group for users with the Audit Manager or System Manager role.
2. Press **Run This Agent Now** to run the default task for that record's agent type. The screen freezes with `Running <type> agent...` and the JSON result opens in a dialog.
3. Press **Run All Agents Now** to run every active agent type. Confirm `Run all active agents now?`. The screen freezes with `Running all agents...`.

| Agent type | Default task for **Run This Agent Now** |
|---|---|
| Financial | `analyze_transactions` with limit 100 |
| Risk | `assess_financial_risk` with limit 100 |
| Compliance | `verify_compliance` |

The server checks that you have create permission on Agent Execution Log. The run is synchronous: it finishes inside your request, so a large ledger keeps the screen frozen until it is done. **Run This Agent Now** uses the active configuration chosen by the rules in section 3, which is not necessarily the record you have open. If the agent type is empty the message is `Missing Agent Type`; a type with no default task gives `No default task defined for <type> agent`.

## 6. What each agent does and creates

All findings created by agents are inserted with `Open` status, **Source Agent** set to the agent type, **Auto Generated** ticked and **AI Review Status** `Pending`, and the agent severity copied to **Risk Rating**. Finding category is one of Control Deficiency, Non-Compliance, Inefficiency, Error, Fraud Indicator or Best Practice Opportunity; an unmatched type becomes Control Deficiency.

### Financial agent

| Task | What it does | What it creates |
|---|---|---|
| `analyze_transactions` | Scores General Ledger entries for the company between `from_date` and `to_date` (cancelled entries excluded, up to the limit). When you give no company or dates, the Default Company and the last 90 days are used. | One Fraud Indicator finding covering all entries above `fraud_threshold`; severity High when more than 10 entries, otherwise Medium. The first 50 anomalies are in the log result. |
| `detect_fraud` | Looks at a supplied `transactions` list for round numbers (multiples of 1000), the same amount more than 3 times in a day, and weekend or out-of-hours posting (before 06:00 or after 22:00). | Patterns in the result; no input means no patterns. |
| `reconcile_gl` | Needs a `period` with `from_date`, `to_date` and `company`; reports accounts as balanced when the debit/credit difference is below 0.01. | Result only. |
| `analyze_journal_entries`, `duplicate_payment_check`, `benford_analysis` | Run the matching analytics. They need a [Data Period](../reference/data-period.md). | Result; without a Data Period the result error is `A Data Period ('period', or start_date/end_date matching one) is required`. |
| `audit_sales_invoices` | Overdue invoices with an outstanding amount; returns and credit notes. | Medium finding `Overdue Sales Invoices - <n> found`; Low finding `Sales Returns/Credit Notes - <n> found`. |
| `audit_purchase_invoices` | Invoices on hold; invoices that share a supplier and `bill_no`. | Medium finding `On-Hold Purchase Invoices - <n> found`; High finding `Potential Duplicate Bill Numbers - <n> found`. |
| `audit_payment_entries` | Payments above 100,000; round amounts that are multiples of 10,000. | Medium finding `Large Payment Entries - <n> found`; Low finding `Unusual Payment Patterns - <n> found`. |
| `audit_journal_entries` | Totals that are multiples of 1,000; entries posted on a Saturday or Sunday. | Low findings `Round Number Journal Entries - <n> found` and `Weekend Journal Entries - <n> found`. |

Ledger entry risk score for `analyze_transactions`, capped at 1.0: amount above 100,000 adds 0.3 (otherwise above 10,000 adds 0.1); a multiple of 1,000 adds 0.2; weekend posting adds 0.1; a party name containing `Suspense` adds 0.3. The reasons listed per anomaly are Large amount, Round number, Weekend posting and Suspense account used.

The tasks that read the ledger default the company (Default Company, else the site default, else the first Company) and a window of the last 90 days. The result `Missing required parameters: from_date, to_date, company` therefore appears only when no company can be determined, for example on a site with no Company record.

### Risk agent

| Task | What it does |
|---|---|
| `assess_financial_risk`, `assess_hr_risk`, `assess_inventory_risk` | Run `assess_module_risks` for the Financial, HR or Inventory module. |
| `assess_module_risks` | Loads the active [Risk Indicator](../reference/risk-indicator.md) records of the module and scores each as `min(current value / threshold value, 1.0)` (0.5 when the threshold is 0, negative or unreadable). The average sets the level: above 0.7 High, above 0.4 Medium, otherwise Low. With no indicators it returns Low and `No risk indicators found for this module`. |
| `predict_risks` | Uses Audit Findings created in the last 90 days. With fewer than `min_data_points` it returns `Insufficient historical data for prediction`. |
| `adjust_thresholds`, `aggregate_risks` | Helper calculations; the adjusted threshold is kept for the run only. |

A run of `assess_module_risks` that finds indicators also inserts a [Risk Assessment](../reference/risk-assessment.md) named `<module> Risk Assessment <today>` (type Real-time, period Continuous, source agent Risk) with one risk register row per indicator. When the average is above 0.7 it creates a Control Deficiency finding `High Risk Detected in <module> Module` (Critical above 0.8, High above 0.7; risk category Operational).

> **Notes.** The module assessment uses the fixed cut-offs above; the **High Risk Threshold**, **Medium Risk Threshold** and **Low Risk Threshold** fields in Mkaguzi Settings are reference settings. `predict_risks` is run by the quarterly job; read its result in **Output Data** of the log, where an error status can appear instead of predictions.

### Compliance agent

The Compliance agent never certifies compliance. It works from recorded [Compliance Check](../reference/compliance-check.md) records and, for each [Compliance Requirement](../reference/compliance-requirement.md), takes the latest check by check date. Task data may name a `framework` (or `compliance_framework`) to limit the requirements to one regulatory body.

| Task | What it does |
|---|---|
| `get_compliance_status` | Counts Compliant, Partially Compliant, Non-Compliant, Not Applicable and never-checked requirements. `compliance_rate` is (Compliant + 0.5 x Partially Compliant) / (requirements - Not Applicable) x 100, or 0 when nothing applies. |
| `identify_gaps` | A gap is a requirement with no check (`Never checked`), or whose latest check is Non-Compliant or Partially Compliant. Gaps sort High, Medium, Low; unknown severity counts as Medium. |
| `verify_compliance` | Runs `identify_gaps` and creates one Non-Compliance finding per Non-Compliant gap: title `Non-Compliance Identified: <requirement name>`, risk category Compliance. It skips a requirement when a finding with the same title exists whose status is not Closed or Accepted as Risk. |
| `generate_compliance_report` | Combines status and gaps with a report date. |

The `verify_compliance` task works on all requirements; the `severity_filter` value that the quarterly run sends is reference information.

## 7. Read an Agent Execution Log

Open **Internal Audit** > **Audit Execution** > **Agent Execution Log**. The list title is **Agent ID**, which has the form `<type>_<10 character hash>`.

Each log records one task. The fields that the system fills:

| Field label | Meaning |
|---|---|
| **Agent Type** | `Financial`, `Risk`, `Compliance`, or `Unknown` when the type was not recognised. |
| **Task Type**, **Task Name** | Task key such as `analyze_transactions`, and its display form. |
| **Triggered By** | The user who ran it, or Administrator for scheduled runs. |
| **Start Time**, **End Time**, **Duration (Seconds)** | Run window; duration is recalculated on save. |
| **Status** | `Completed` when the agent returned a result, `Failed` when it raised an error or the type was unknown. Other values (`Pending`, `Running`, `Cancelled`, `Timeout`) can be set but are not written by a normal run. |
| **Progress** | 100 on success, 0 on error. |
| **Input Data** | Only `{"task_type": ...}`. Task parameters such as dates and limits are not stored. |
| **Output Data**, **Result JSON** | The full result of the run. |
| **Findings Generated**, **Finding IDs**, **Total Findings**, **Critical Findings**, **High Severity Findings** | The findings the run created, as comma-separated names and counts by severity. |
| **Error Occurred**, **Error Message**, **Error Type**, **Error Traceback** | Filled when the run failed. |
| **Execution Mode**, **Priority**, **Task Category** | Written as `Synchronous`, `Medium` and `Agent Task`. |

An agent that returns its own `status: error` result (a missing parameter, an unknown task, no Data Period) is still logged as **Completed**. Open **Output Data** to read the agent's message.

The **Test Evidence** table (Agent Test Evidence rows, described in [Agent Execution Log](../reference/agent-execution-log.md): **Test Name**, **Test Status** Pass, Fail, Warning, Error or Skipped, **Severity**, timing, records, result data) is filled by hand. **Total Tests**, **Passed Tests**, **Failed Tests** and **Exception Rate** are recalculated on save from those rows; Warning, Error and Skipped rows count only in the total. The built-in agents do not write rows.

Form behaviour and validations:

- A log in status Running reloads itself every 5 seconds, and an open log reloads on the realtime events `agent_execution_started`, `agent_execution_completed` and `agent_execution_cancelled`. The completed event shows `Agent execution <agent id> completed with status: <status>`.
- Status colours: Pending grey, Running blue, Completed green, Failed red, Cancelled grey, Timeout orange.
- A status change on a saved log adds an Info comment `Status changed from <old> to <new>`.
- **View Findings** (shown when findings exist) opens each finding in turn; **View Dashboard** (Navigation group) lists logs of the same agent type.
- Save errors: `End Time cannot be before Start Time`; `Retry count cannot exceed max retries`; `Invalid Status. Must be one of: Pending, Running, Completed, Failed, Cancelled, Timeout` (API only).

**Notes.** The rules behind **Retry Execution** and **Cancel Execution** are `Only failed executions can be retried`, `Maximum retry attempts reached` (default maximum 3) and `Only Pending or Running executions can be cancelled`. To repeat a run, start a new one with **Run This Agent Now**. A Cancel sets the status to Cancelled and leaves any running process to finish. **Execution Summary**, **Agent Version**, **Schedule Info**, **Queue Wait (Seconds)**, **Memory Usage (MB)** and **CPU Usage (%)** are for you to fill in. **Records Processed** is filled when a result reports it; otherwise enter it yourself.

The number cards **Agent Executions** (all logs) and **Failed Agent Runs** (status Failed or Timeout) count these records; see [Number cards and charts](../administration/number-cards-and-charts.md). The `Agent Reports` page in the app is a viewer for the last ten logs; use the **Agent Execution Log** list for the full history.

## 8. AI review of findings

### What happens after a run

1. When a run produces findings, the system commits the log, then queues the background job `mkaguzi.agents.ai_reviewer.review_agent_findings` on the long queue (600 second timeout).
2. The job stops at once if **Enable AI Review** is off or the log has no finding IDs.
3. It keeps the findings that meet **Minimum Severity for Review** (judged on the finding's **Risk Rating**) and stops at **Max Findings per Agent Run**.
4. For each finding it builds the prompt from **Review Prompt Template**, or the built-in prompt when blank. The built-in prompt asks for JSON only, with the keys `severity_assessment` (`rating` and `justification`), `root_cause_analysis`, `recommendation_refinement` and `risk_narrative`.
5. It calls the primary model, then the fallback models in order. Each request is a non-streaming call with a 180 second timeout; an empty reply is retried once on the server's native chat endpoint. When every model fails the review is marked failed.
6. It reads the reply (a JSON block wrapped in code fences is accepted) and writes the result onto the finding.

Placeholders for a custom **Review Prompt Template**: `{finding_title}`, `{finding_type}`, `{severity}`, `{condition}`, `{criteria}`, `{cause}`, `{consequence}`, `{recommendation}`, `{financial_impact}`, plus the aliases `{corrective_action}`, `{current_severity}`, `{risk_score}`, `{finding_description}`, `{impact}` and `{title}`. Unknown placeholders render empty.

### What you see on the finding

Open the [Audit Finding](../reference/audit-finding.md). The form shows the indicator **AI Review: Pending / Reviewed / Failed / Skipped** (orange, green, red, grey) and, once the status is not Pending, the AI sections.

| Field label | Filled with |
|---|---|
| **Source Agent**, **Auto Generated** | The agent type and a tick, set when the agent creates the finding. |
| **AI Review Status** | `Pending` at creation; the reviewer sets `Reviewed` or `Failed`. |
| **AI Severity Suggestion** | The model's rating (Critical, High, Medium or Low). |
| **Severity Mismatch** | Ticked when the suggestion differs, ignoring case, from the finding's **Risk Rating**. A red indicator reads `Severity Mismatch: Agent (<x>) vs AI (<y>)`. |
| **AI Model Used**, **AI Reviewed On** | The configured primary model name and the time of review. |
| **AI Root Cause Analysis**, **AI Recommendation Refinement**, **AI Risk Narrative** | The model's text. |
| **AI Review Notes** | The raw reply; or `AI Review failed: <message>` on failure. |

A free-text reply (not JSON) is saved as notes and narrative (first 2,000 characters); the first of Critical, High, Medium or Low found in the text becomes the severity suggestion.

When **Severity Mismatch** is set and **Notify on Severity Mismatch** is on, the reviewer emails every enabled user who holds a role listed in **Notification Roles (comma-separated)**. Subject: `⚠️ AI Severity Mismatch: <finding id>`; the body shows the title, agent severity, AI severity, source agent and a link. It also sends an SMS to their mobile numbers: `Mkaguzi Alert: Finding <id> severity mismatch - Agent: <x>, AI: <y>. Review required.` A delivery failure is written to the Error Log as `AI Notification Error` and does not stop the review.

### Re-run a review

1. Open the finding. The button **Re-run AI Review** (group **AI Review**) shows when **AI Review Status** is `Reviewed` or `Failed`.
2. Confirm `Are you sure you want to re-run AI review for this finding?`. The alert `AI review queued successfully` appears.

The server requires write permission on Audit Finding; without it the message is `Not enough permissions to trigger AI review`. The review is queued, so reload the finding after a short wait.

The AI Draft assistant on the finding list is a separate feature that uses the same provider settings; see [AI finding assistant](ai-finding-assistant.md).

## Background behaviour

- Seeding: installation sets **Ollama Model** to `kimi-k2` when empty, creates the ten Ollama Model records, and creates the three default Agent Configurations (skipping any that exist).
- Registry reload: saving or deleting an Agent Configuration, and saving Mkaguzi Settings, reloads the agent registry. A reload applies only to the worker that handled the save.
- Every run writes a log and commits it before findings are reviewed, so a failure in the review never removes the log.
- Status changes on an Agent Execution Log add a timeline comment (see [Audit trail and integrity](audit-trail-and-integrity.md)).

## How to verify

1. In **Mkaguzi Settings** press **Test AI Connection** and confirm **Connection Successful**.
2. On a sandbox company open an Agent Configuration and press **Run This Agent Now**. A dialog shows the result.
3. Open **Agent Execution Log** and find the newest record: **Status** `Completed`, **Triggered By** your user, and **Output Data** filled.
4. If **Findings Generated** is ticked, open a finding from **Finding IDs** and confirm **Source Agent** is set. After a minute **AI Review Status** changes from `Pending` to `Reviewed` when AI review is on.

## Common errors

| Symptom or message | Cause | Fix |
|---|---|---|
| Buttons **Run This Agent Now** and **Run All Agents Now** are missing | The record is unsaved, or you lack the Audit Manager or System Manager role. | Save the record; use a user with the role. |
| `Missing required parameters: from_date, to_date, company` in **Output Data** | No company could be determined for a financial task. | Create a Company, or set **Default Company** in Mkaguzi Settings. |
| `A Data Period ('period', or start_date/end_date matching one) is required` | `analyze_journal_entries`, `duplicate_payment_check` or `benford_analysis` ran without a matching Data Period. | Create a [Data Period](../reference/data-period.md) that covers the dates. |
| Log status `Completed` but nothing was created | The agent returned its own error result, or found nothing to report. | Read **Output Data**. |
| `AI Review Status` stays `Pending` | **Enable AI Review** is off, the finding is below **Minimum Severity for Review**, it is beyond **Max Findings per Agent Run**, or the background workers are not running. | Check the settings and that a long-queue worker is running. |
| `AI Review Status` `Failed` with `AI Review failed: ...` | No model replied. The provider messages are `Model '<model>' not found at <url>.`, `Ollama error (HTTP <code>): <detail>`, `Cannot connect to Ollama at <url>.`, `Ollama timeout for model <model>.`, `[AI_ERROR] Ollama is not enabled. Please configure it in Mkaguzi Settings.`, `[AI_ERROR] No AI models are configured.` | Run **Test AI Connection**, correct the address, key or model name, then use **Re-run AI Review**. |
| **Test AI Connection** shows `Failed to reach the AI provider.` | The call itself could not be made. | Check outbound network access from the server. |
| Message `Error: Sensitive information redacted` | The error text contained a word such as `password`, `token`, `secret`, `key` or `pin`, so the API hides it. Messages longer than 200 characters are cut with `...`. | Read the full text in **Error Log**. |

More messages are in [Troubleshooting](../administration/troubleshooting.md).

## Related pages

- [Mkaguzi Settings](../getting-started/mkaguzi-settings.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [AI finding assistant](ai-finding-assistant.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- Reference: [Agent Configuration](../reference/agent-configuration.md), [Agent Execution Log](../reference/agent-execution-log.md), [Ollama Model](../reference/ollama-model.md)
