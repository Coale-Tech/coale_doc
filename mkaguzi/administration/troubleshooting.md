---
title: Troubleshooting
order: 60
---

This page lists the messages Mkaguzi shows when it refuses to save or run something, and the common symptoms where nothing is shown at all. Each entry gives the exact text, the cause and the fix. Messages are grouped by area; use the browser search to find an exact message. Messages that contain `{0}`, `{1}` or `<name>` show the value of the document or field in place of the placeholder.

## First checks

Work through these before looking for a specific message.

1. Open **Error Log** (awesome bar). Server-side failures that did not stop the page, such as a failed email, an audit trail write or a scheduled job, are recorded there with the full error.
2. Open **Scheduled Job Log** and **Email Queue** for anything that should have happened on a timer or by email.
3. Check that the user has the role the action needs (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
4. Check that the scheduler is enabled and that workers are running (see [Scheduled jobs](scheduled-jobs.md)).

## General symptoms

| Symptom | Cause | Fix |
|---|---|---|
| No Audit Trail Entry for a document | The DocType is not one of the 21 watched on creation, the event was an edit or deletion (not recorded), or the user lacks create permission on Audit Trail Entry. | See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md). Check the Error Log for the failed write. |
| A scheduled job never ran | The scheduler is off, or no worker handles the queue. | Enable the scheduler and start the workers. Read the **Scheduled Job Log**. |
| No emails are sent | No default outgoing Email Account, or the recipient has no address. | See [Notifications and emails](notifications-and-emails.md). |
| Anomaly Alert email not received | The role `Internal Auditor` does not exist or has no enabled users. | Create the role and assign it. |
| `Not permitted` | You called a catalog, sync or integrity method without the permission it checks. | Use a user with write (or read) permission on the DocType. |
| `Error: Sensitive information redacted` | An API error text contained a word such as password, token, secret, key, credential, ssn, credit_card, bank_account or pin, so the API hides it. | Read the full text in the **Error Log**. |
| `An error occurred. Please contact support if the problem persists.` | The API replaced an unexpected error with this text. | Read the **Error Log**. Messages over 200 characters are cut to 200 characters followed by `...`. |
| An agent run shows **Completed** but nothing was created | The agent returned its own error result, which is still logged as Completed. | Open **Output Data** on the [Agent Execution Log](../reference/agent-execution-log.md). |
| A report or card shows nothing | There are no matching records, or the filters exclude them. A report with no rows shows an empty table without a message. | Widen the filters. |

## Mkaguzi Settings and AI review

| Message | Cause | Fix |
|---|---|---|
| `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` | The address has no scheme. | Enter the full address. |
| `Ollama API Key is required when AI Review is enabled with Ollama Cloud` | **Enable AI Review** is on, the provider is `ollama_cloud` and the key is empty. | Enter the key, or choose provider `ollama`. |
| `Ollama Model is required when AI Review is enabled` | No primary model is chosen. | Pick an [Ollama Model](../reference/ollama-model.md). |
| `Temperature must be between 0 and 2` | **Temperature** is out of range. | Correct it. |
| `Max Tokens must be greater than 0` | **Max Tokens** is zero or negative. | Enter a positive number. |
| `Max Findings per Run must be greater than 0` | **Max Findings per Agent Run** is zero or negative. | Enter a positive number. |
| `Risk thresholds must be in order: High > Medium > Low` | The three risk thresholds are not in descending order. | Make **High Risk Threshold** the largest and **Low Risk Threshold** the smallest. |
| `Risk Threshold Sensitivity must be between 0 and 1` | The sensitivity value is outside 0 to 1. | Correct it. |
| `<label> must be between 0 and 1` | A Benford or duplicate-detection threshold in the settings is outside 0 to 1. The label names the field. | Enter a value from 0 to 1. |
| `Default Cache TTL cannot be negative` | **Default Cache TTL** is below zero. | Enter zero or a positive value. |
| `Default Rate Limit must be greater than 0`, `Default Rate Window must be greater than 0` | The rate-limit fields are zero or negative. | Enter a positive value. |
| `Token Bucket Capacity must be greater than 0`, `Token Refill Rate must be greater than 0` | The token bucket fields are zero or negative. | Enter a positive value. |
| `Connection Failed` | **Test AI Connection** could not reach the provider or the provider refused. The dialog shows the reason. | Check address, key and model; see the provider messages below. |
| `Failed to reach the AI provider.` | The test call itself failed. | Check outbound network access from the server. |
| `Not enough permissions to trigger AI review` | You lack write permission on [Audit Finding](../reference/audit-finding.md). | Use a user with write access. |
| `AI review queued for finding <name>` | Information: the review was queued by the server method. | None. |

Provider messages (they appear in **AI Review Notes** as `AI Review failed: <message>`, or in the connection dialog):

| Message | Cause | Fix |
|---|---|---|
| `Model '<model>' not found at <url>.` | The model name is not offered by the server. | Correct the name in [Ollama Model](../reference/ollama-model.md) and in the settings. |
| `Ollama error (HTTP <code>): <detail>` | The provider answered with an error, for example 401 for a wrong key. | Read the detail; correct the key or the request. |
| `Cannot connect to Ollama at <url>.` | The address is wrong, the server is down, or the network blocks it. | Check the address and firewall. |
| `Ollama timeout for model <model>.` | The model did not answer within 180 seconds. | Choose a smaller or faster model. The fallback models are tried next. |
| `[AI_ERROR] Ollama is not enabled. Please configure it in Mkaguzi Settings.` | **Enable AI Review** is off. | Enable it. |
| `[AI_ERROR] No AI models are configured.` | No primary or fallback model is set. | Choose a model. |
| `AI Review is disabled` / `Ollama Cloud API key not configured` | The review job found the switch off or the key missing. | Enable AI review or enter the key. |

See [Agents and Ollama](../workflows/agents-and-ollama.md).

## Agents

| Message | Cause | Fix |
|---|---|---|
| `Configuration JSON must be an object/dictionary` | The text is valid JSON but not an object. | Use `{ ... }`. |
| `Invalid JSON format in Configuration` | The text does not parse. | Correct the JSON. |
| `Unknown agent type: <type>` | The type is not Financial, Risk or Compliance (API only). | Use one of the three. |
| `Timeout must be greater than 0 seconds` | **Timeout (Seconds)** is negative. | Enter a positive value, or leave blank. |
| `Max Memory must be greater than 0 MB` | **Max Memory (MB)** is negative. | Same. |
| `Max CPU must be between 0 and 100 percent` | **Max CPU (%)** is out of range. | Same. |
| `Max Concurrent Tasks must be greater than 0` | **Max Concurrent Tasks** is negative. | Same. |
| `Missing Agent Type` | The run button was used on a record with no **Agent Type**. | Choose the type and save. |
| `No default task defined for <type> agent` | The type has no default task for the button. | Use the API with a task name. |
| `Missing required parameters: from_date, to_date, company` | No company could be determined for a financial task. | Create a Company, or set **Default Company** in Mkaguzi Settings. |
| `A Data Period ('period', or start_date/end_date matching one) is required` | A journal, duplicate payment or Benford task ran without a matching [Data Period](../reference/data-period.md). | Create one that covers the dates. |
| `Unknown task type: <task>` | The task name is not one the agent offers. | Use a listed task. |
| `No risk indicators found for this module` | The module has no active [Risk Indicator](../reference/risk-indicator.md). | Create indicators. |
| `Insufficient historical data for prediction` | Fewer findings in the last 90 days than `min_data_points`. | Wait for more data, or lower the key in **Configuration JSON**. |
| `Failed to generate compliance report` | The compliance report task raised an error. | Read the **Error Log**. |
| `End Time cannot be before Start Time` | Times on an [Agent Execution Log](../reference/agent-execution-log.md) are reversed. | Correct them. |
| `Retry count cannot exceed max retries` | **Retry Count** is above **Max Retries**. | Correct it. |
| `Invalid Status. Must be one of: Pending, Running, Completed, Failed, Cancelled, Timeout` | A status outside the list was set through the API. | Use one of the six. |
| `Only failed executions can be retried` | Retry on a log that is not Failed. | None. |
| `Maximum retry attempts reached` | **Retry Count** has reached **Max Retries**. | Start a new run. |
| `Only Pending or Running executions can be cancelled` | Cancel on a finished log. | None. |
| **Retry Execution** or **Cancel Execution** does nothing | The two buttons call server methods that the app does not provide. | Start a new run with **Run This Agent Now** from the configuration. |

## Audit trail, catalog, integrity and sync

| Message | Cause | Fix |
|---|---|---|
| `Warning: Source document {0} {1} may not exist` | A trail entry points to a document that cannot be found. | Check **Source Document**; the entry is still saved. |
| `Invalid operation: {0}` | **Operation** is not CREATE, UPDATE, DELETE, SUBMIT, CANCEL or RENAME. | Choose a valid one. |
| `Only System Manager can delete Audit Trail Entries` | Delete by another role. | Ask a System Manager, or review instead. |
| `You don't have permission to update Audit Trail Entries` | `mark_as_reviewed` without write permission. | Use Audit Manager or Quality Reviewer. |
| `Audit Archive records cannot be edited.` / `Audit Archive records cannot be deleted.` | Archive records are read-only. | None. |
| `DocType '{0}' does not exist` | Catalog entry names an unknown DocType. | Pick an installed DocType. |
| `At least one audit trigger must be defined` | Empty trigger table on a catalog entry. | Add a row. |
| `All audit rules must have a type and condition` | An audit rule row is incomplete. | Complete or remove it. |
| `Audit period must be in format 'Start - End'` (shown as `Invalid audit period format`) | **Audit Period** on an Audit Integrity Report is not two dates joined by ` - `. | Enter for example `2026-01-01 - 2026-03-31`. |
| `Report generation failed: {0}` | `generate_integrity_report` raised an error. | Read the reason; data and full-audit types are not supported in this release. |
| `Query '{key}' is not whitelisted for execution` | An integrity check name is not one of the fixed five. | Use `data`, `config` or `full`. |
| `Unknown sync type: {0}` | `run_module_sync` was called with another type. | Use `Doctype Catalog`. |
| `Sync failed: {0}` | An error during discovery. | Read the reason and **Error Log**. |
| `End Date must be after Start Date` | A [Data Period](../reference/data-period.md) or Period Type date range is reversed. | Correct the dates. |
| `This period overlaps with existing period {0}` | The Data Period overlaps another. | Change the dates or close the other. |

See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md) and [DocType catalog and module sync](doctype-catalog-and-module-sync.md).

## Security and privacy frameworks

| Message | Cause | Fix |
|---|---|---|
| `Required key '<key>' missing in <fieldname>` | A layer JSON on an [Advanced Security Framework](../reference/advanced-security-framework.md) lacks a required key. | Add the key, or clear the field to get the default. |
| `<Layer Label> must be valid JSON` | Layer text does not parse. | Correct it. |
| `<Field Name> must be valid JSON` | A [Data Privacy Framework](../reference/data-privacy-framework.md) JSON field does not parse; the name is shown as the fieldname with spaces and capitals, for example `Gdpr Compliance`. | Correct it. |
| `Security Data Sources are required` (and `Real-time Analytics configuration is required`, `Anomaly Detection configuration is required`, `Alert Rules are required`, `Threat Feeds are required`, `Machine Learning Models are required`) | A mandatory JSON field on a [Security Analytics Engine](../reference/security-analytics-engine.md) is empty. | Enter the JSON (see [Security and privacy frameworks](../workflows/security-and-privacy-frameworks.md)). |
| `Missing required field '<name>' in data sources` | A source lacks `type`, `source`, `frequency` or `retention`. | Add it. |
| `Missing required field '<name>' in Anomaly Detection` | `algorithm`, `threshold` or `sensitivity` is missing. | Add it. |
| `Real-time Analytics must specify 'enabled' status` | The JSON has no `enabled`. | Add `"enabled": true`. |
| `Alert rules must have 'condition' and 'severity' fields` | A rule lacks one. | Add it. |
| `Threat feeds must have 'url' and 'format' fields` | A feed lacks one. | Add it. |
| `ML models must have 'name' and 'type' fields` | A model lacks one. | Add it. |
| `Invalid JSON format for Security Data Sources` (also Real-time Analytics, Anomaly Detection, Alert Rules, Threat Feeds, Machine Learning Models) | The text does not parse. | Correct it. |
| `Processing Throughput cannot be negative` | The value is below zero. | Correct it. |
| `Detection Accuracy must be between 0 and 100`, `False Positive Rate must be between 0 and 100`, `Uptime Percentage must be between 0 and 100` | A percentage is out of range. | Correct it. |
| `Personal data collection is not implemented`, `Personal data rectification is not implemented`, `Personal data erasure is not implemented`, `Stopping processing is not implemented`, `Restricting processing is not implemented` | A data subject request of that type was submitted to `handle_data_subject_request`. | Handle the request in your own privacy process and record the outcome in Mkaguzi. |
| `Rectification data is required` | A rectification request has no data. | Include the data. |
| `Unknown request type: <type>` | The request type is not one of the six. | Use access, rectification, erasure, portability, objection or restriction. |
| `Security Analytics Engine started successfully` / `Security Analytics Engine stopped successfully` | Information. | None. |

## Planning

| Message | Cause | Fix |
|---|---|---|
| `Plan year cannot be in the past` | The [Annual Audit Plan](../reference/annual-audit-plan.md) year is before this year. | Use the current or a later year. |
| `Duplicate audit universe '{0}' in planned audits` | The same entity is listed twice in the plan. | Remove one row. |
| `Planned start date for '{0}' is outside the plan year` | A planned audit starts outside the plan year. | Change the date. |
| `Approved By is required when status is Approved` | Plan or risk assessment approved without **Approved By**. | Fill **Approved By**, then approve. |
| `Prepared By is required before submitting for approval` | **Prepared By** is empty. | Fill it. |
| `Engagements can only be created from an Approved plan` | You tried to create engagements from a plan that is not Approved. | Approve the plan first. |
| `Warning: Planned audit days exceed available resource days by {0}%` | The plan needs more days than the resources provide. | Add resources or cut audits; the plan still saves. |
| `Invalid status transition from Planned to Completed` | An audit calendar entry cannot jump from Planned to Completed. | Move through Scheduled and In Progress. |
| `Invalid status transition from {0} to {1}` | The status change is not allowed. | Use an allowed next status. |
| `Actual end date is required when status is Completed` | A calendar entry was completed without **Actual End Date**. | Fill it. |
| `Resource conflicts detected. Please review and resolve.` | The same auditor is booked on overlapping entries. | Adjust the dates or the team. |
| `Version must be in format X.Y (e.g., 1.0, 2.0)` | The version text is not in that form. | Enter for example `1.0`. |
| `Period end date cannot be before period start date` | Dates are reversed. | Correct them. |
| `Cannot create Working Paper for engagement in 'On Hold' status` | The engagement is On Hold. | Resume it first. |
| `Preparation Date cannot be in the future` | A [Working Paper](../reference/working-paper.md) preparation date is after today. | Use today or earlier. |
| `Hours must be greater than zero`, `Hours cannot exceed 24 in a single log entry` | An [Audit Time Log](../reference/audit-time-log.md) entry has invalid hours. | Enter between 0 and 24. |
| `GL Entry {0} does not exist` | An Audit GL Entry names a GL Entry that is not there. | Pick an existing one. |
| `An Audit GL Entry already exists for GL Entry {0}` | The ledger entry is already sampled. | Use the existing record. |
| `Risk Score must be between 0 and 100` | The score is out of range. | Correct it. |
| `This working paper has no inline findings to promote` | The paper has no inline findings. | Add some or use another paper. |
| `Template programs cannot have an engagement reference` | An [Audit Program](../reference/audit-program.md) marked as a template names an engagement. | Clear the engagement or untick Template. |
| `Non-template programs must have an engagement reference` | A normal program has no engagement. | Select the engagement. |
| `Unknown sampling strategy: {0}` | The strategy is not Random, Stratified, Judgmental, High-Risk Account or Period End. | Use one of these. |
| `plan_year must be a valid integer year, e.g. 2025` | The plan year was not a whole number (API). | Pass a number. |
| `All test procedures must have a name and description` | A row of an [Audit Test Template](../reference/audit-test-template.md) is incomplete. | Complete it. |
| `At least one test procedure must be defined` | The template has no procedure rows. | Add one. |

## Risk

| Message | Cause | Fix |
|---|---|---|
| `Total risk factor weights cannot exceed 100%` | The weights on a risk model add up to more than 100. | Reduce them. |
| `Approved By is required when status is Approved` | See Planning. | Fill **Approved By** first. |
| `Resolution Notes are required when status is 'Resolved'` | An [Anomaly Alert](../reference/anomaly-alert.md) was resolved without notes. | Write the notes. |
| `Threshold Field is required for rule type 'Threshold'` | A [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) of type Threshold has no field. | Choose the field. |
| `Custom Method must start with 'mkaguzi.' for security reasons` | The method path is outside the app. | Use a path starting `mkaguzi.`. |
| `Filter JSON must be a JSON object (dict)` | The filter is JSON but not an object. | Use `{ ... }`. |
| `Filter JSON is not valid JSON: {0}` | The filter text does not parse. | Correct it. |
| `Alert Description is required` | An alert has no description. | Fill it. |
| `Invalid severity level` | The severity is outside the list. | Choose a valid one. |
| `CMR run failed: {0}` (Error Log) | A monitoring rule raised an error. | Read the log for the rule name. |
| `Failed to load heatmap data. Please try again.` / `Network error. Please refresh.` | The [Risk Heatmap](../reports/risk-heatmap.md) page could not load. | Refresh; check the Error Log. |

## Findings, reports and corrective actions

| Message | Cause | Fix |
|---|---|---|
| `Target Completion Date cannot be before Response Date` | Dates on a finding are reversed. | Correct them. |
| `Verification Date cannot be before Closure Date` | Dates are reversed. | Correct them. |
| `Finding closed after target completion date` | Information: the finding closed late. | None. |
| `Only closed findings can be submitted` | You submitted a finding that is not Closed. | Close it first. |
| `Draft Corrective Action Plan {0} created.` | Information: a draft plan was created from the finding. | Open it and complete it. |
| `Start Date cannot be after Target Completion Date` | Dates on a [Corrective Action Plan](../reference/corrective-action-plan.md) are reversed. | Correct them. |
| `Plan completed after target date` | Information: the plan was completed late. | None. |
| `Only completed action plans can be submitted` | The plan is not Completed. | Complete it first. |
| `At least Condition or Criteria template must be provided` | A finding template has neither. | Fill one. |
| `Preparation Date cannot be after Report Date`, `Review Date cannot be after Report Date`, `Approval Date cannot be after Report Date` | Dates on an [Audit Report](../reference/audit-report.md) are out of order. | Correct them. |
| `Audit report already exists for this engagement` | A report was already created. | Open it. |
| `Report has no linked engagement to pull findings from` | The report has no engagement. | Select one. |
| `Prepared Date cannot be after Review Date`, `Review Date cannot be after Approval Date`, `Approval Date cannot be after Board Meeting Date` | Dates on a [Board Report](../reference/board-report.md) are out of order. | Correct them. |
| `Board report for Q{0} {1} already exists` | A board report for that quarter exists. | Open it. |
| `A default template already exists for {0}. Please uncheck 'Is Default Template' for the existing template first.` | Two default report templates for one report type. | Untick the old default. |
| `A default dashboard already exists for {0}. Please uncheck 'Is Default Dashboard' for the existing dashboard first.` | Two default dashboards. | Untick the old default. |
| `Data Sources must be valid JSON` | The data sources text does not parse. | Correct it. |
| `Report ID is required` | A report request has no ID. | Pass it. |
| `Invalid export file path: outside permitted directory` | An export path was outside the allowed folder. | Use a path inside it. |
| `Invalid draft JSON: {0}` | The AI draft reply could not be read. | Retry. |
| `Finding title is required` | A finding was created from a draft without a title. | Enter a title. |
| `Draft Generation Failed`, `Could Not Create Finding` | Dialog titles when the [AI finding assistant](../workflows/ai-finding-assistant.md) could not draft or create. | Read the message in the dialog. |
| `Illegal Document Status for Cancelled` | A document cannot be set to Cancelled in that state. | Use the document's cancel action. |
| `Please select a Fiscal Year filter first.` | [Risk Based Audit Candidates](../reports/risk-based-audit-candidates.md) was opened without a fiscal year. | Choose one. |
| `No additional candidates found for this fiscal year.` | Information: no more candidates. | None. |

## Governance and compliance

| Message | Cause | Fix |
|---|---|---|
| `Fixed Due Day is required when Due Date Calculation is 'Fixed Date'` | A [Compliance Requirement](../reference/compliance-requirement.md) uses Fixed Date without the day. | Enter **Fixed Due Day**. |
| `Due Days After Period is required when Due Date Calculation is 'X Days After Period End'` | The day count is empty. | Enter **Due Days After Period**. |
| `Consider specifying penalty amount range for fine penalties` | Warning: the requirement carries a fine but no range. | Fill the range; the record still saves. |
| `Warning: Non-Compliant status typically requires High or Medium severity` | A [Compliance Check](../reference/compliance-check.md) is Non-Compliant with low severity. | Review the severity. |
| `Warning: Due date is in the past` | The check's due date is past. | Review it. |
| `Warning: Completion date is after due date` | The check completed late. | None. |
| `VAT filing date should be before or same as payment date` (and the PAYE and WHT forms) | Dates on a Tax Compliance Tracker are out of order. | Correct them. |
| `Tax Compliance Tracker already exists for this period` | A tracker for that period exists. | Open it. |
| `Monitoring Config must be valid JSON` (also Alerts Config, Integration Config, Change Management, Version History, Performance Metrics) | A JSON field does not parse. | Correct it. |
| `Next Review Date must be after Last Reviewed Date` | Review dates are reversed. | Correct them. |
| `Framework is active but effective date is in the past` | Warning on a compliance framework. | Review the date. |
| `Period End cannot be before Period Start` | Dates are reversed. | Correct them. |
| `No attendees recorded for this meeting.` | An Audit Committee Meeting has no attendees. | Add attendees. |
| `End Date cannot be before Start Date` | Dates on a record are reversed. | Correct them. |
| `Audit completed after target date` | Information: an external audit finished late. | None. |
| `Engagement Period End cannot be before Period Start` | Dates on an external audit engagement are reversed. | Correct them. |
| `Cannot approve reliance without first planning reliance` | Reliance approved before it was planned. | Plan reliance first. |
| `Reliance planned but reliance evaluation is Not Assessed.` | Warning: no evaluation recorded. | Record an evaluation. |
| `Cannot create a finding for a report that is not substantiated.` | A whistleblower report is not substantiated. | Substantiate it first. |
| `Invalid status` | A status is outside the allowed list. | Choose a valid status. |

> **Unverified:** the causes in the Planning, Risk, Findings and Governance tables are taken from the message wording and the field names in the DocType; check the matching workflow page when a message does not match your situation.

## Related pages

- [Scheduled jobs](scheduled-jobs.md)
- [Notifications and emails](notifications-and-emails.md)
- [Agents and Ollama](../workflows/agents-and-ollama.md)
- [Audit trail and integrity](../workflows/audit-trail-and-integrity.md)
- [Security and privacy frameworks](../workflows/security-and-privacy-frameworks.md)
