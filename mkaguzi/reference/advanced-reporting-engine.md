---
title: Advanced Reporting Engine
order: 270
---

The Advanced Reporting Engine stores a configurable data report: which DocTypes or SQL queries to read, filters, grouping and aggregation, an export format and an optional delivery schedule with recipients. Administrators define a report as JSON configuration and then run it on demand or on a schedule. Three starter reports (compliance overview, risk assessment, audit findings) can be created automatically.

**Module:** Reporting. **Kind:** tracks changes.

![Advanced Reporting Engine list view with a sample record](../images/advanced-reporting-engine-01-list.png)

![Advanced Reporting Engine form, Details tab with sample data](../images/advanced-reporting-engine-02-form.png)

## Naming

Named by the value of the `report_id` field.

Title field: `report_name`.

Search fields: `report_name,report_type,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Report ID** | `report_id` | Data | v |  |  | Becomes the document name; auto-filled as ARE-<type>-<random> only when empty at validation. Unique. List view. |
| **Report Name** | `report_name` | Data | v |  |  | List view. |
| **Report Type** | `report_type` | Select | v |  | `Compliance Report`, `Audit Report`, `Risk Report`, `Performance Report`, `Executive Summary`, `Custom Report`, `Dashboard Export` | List view. |
| **Report Category** | `report_category` | Select |  | `Operational` | `Operational`, `Strategic`, `Regulatory`, `Financial`, `Technical`, `Custom` |  |
| **Description** | `description` | Text |  |  |  |  |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Inactive`, `Archived` | List view. |
| **Is Scheduled** | `is_scheduled` | Check |  |  |  | With Status Active, saving the report queues one run. |
| **Is Template** | `is_template` | Check |  |  |  |  |
| **Version** | `version` | Data |  | `1.0` |  |  |

### Data - Data Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Data Sources** | `data_sources` | JSON |  |  |  | JSON object of named sources, each with type doctype or sql; see the behaviour list for the keys. |
| **Query Configuration** | `query_config` | JSON |  |  |  |  |
| **Filters Configuration** | `filters_config` | JSON |  |  |  | JSON merged with run-time filters; supports date_range plus status, priority, severity and category. |
| **Aggregation Configuration** | `aggregation_config` | JSON |  |  |  | JSON keyed by source name with group_by and aggregations. |
| **Visualization Configuration** | `visualization_config` | JSON |  |  |  |  |
| **Export Configuration** | `export_config` | JSON |  |  |  | JSON with format, file_path, api_url, api_key and ftp_config used by delivery. |

### Data - Report Structure

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Report Columns** | `report_columns` | Table |  |  | -> `Report Column` (child table) |  |

### Scheduling - Scheduling

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Schedule Configuration** | `schedule_config` | JSON |  |  |  | JSON; only the frequency key (hourly, daily or weekly) is read, defaulting to daily. |
| **Recipients** | `recipients` | Table |  |  | -> `Report Recipient` (child table) |  |
| **Delivery Method** | `delivery_method` | Select |  | `Email` | `Email`, `File System`, `FTP`, `API`, `Print` | Selects how a scheduled run is delivered; Print has no handler. |
| **Last Run** | `last_run` | Datetime |  |  |  | Set after each successful run. Read-only. |
| **Next Run** | `next_run` | Datetime |  |  |  | Not set by the controller. Read-only. |
| **Execution History** | `execution_history` | JSON |  |  |  | JSON list of the last 100 runs, written by the controller. |

### Configuration - Advanced Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Permissions Configuration** | `permissions_config` | JSON |  |  |  |  |
| **Alerts Configuration** | `alerts_config` | JSON |  |  |  |  |
| **Performance Configuration** | `performance_config` | JSON |  |  |  |  |
| **Custom Logic** | `custom_logic` | Code |  |  | Python | Stored Python text; not executed by the controller. |
| **Template Configuration** | `template_config` | JSON |  |  |  |  |
| **Attachments** | `attachments` | Attach |  |  |  |  |

### Audit - Audit Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only. |
| **Created On** | `created_on` | Datetime |  |  |  | Read-only. |
| **Modified By** | `modified_by` | Link |  |  | -> `User` | Read-only. |
| **Modified On** | `modified_on` | Datetime |  |  |  | Read-only. |
| **Execution Count** | `execution_count` | Int |  |  |  | Increases by 1 after each successful run. Read-only. |
| **Average Runtime (seconds)** | `average_runtime` | Float |  |  |  | Running average of run time in seconds, halving the previous average with each new run. Read-only. |
| **Performance Metrics** | `performance_metrics` | JSON |  |  |  | JSON written after each successful run with last, average and total execution values. |

## Child tables

### Report Recipient

Child table in field `recipients` (**Recipients**).

One row in the Recipients table of an Advanced Reporting Engine report: a user who receives the report by email.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Recipient** | `recipient` | Link | v |  | -> `User` | List view. |
| **Recipient Name** | `recipient_name` | Data |  |  |  | Read-only. Fetched from `recipient.full_name`. List view. |
| **Email** | `email` | Data |  |  | Email | Read-only. Fetched from `recipient.email`. List view. |
| **Send Report** | `send_report` | Check |  | `1` |  | List view. |

- `recipient_name` and `email` are fetched from the selected user. Email delivery sends to every row that has an email address; the `send_report` checkbox is not read.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Compliance Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `created_by`, `modified_by`, `Report Recipient.recipient`

## Behaviour

- Naming: the document name is the value of `report_id` (`autoname` is `field:report_id`), so enter a Report ID when you create the record. When `report_id` is empty during validation the controller fills `ARE-<first three letters of Report Type in capitals>-<six random hex characters>`.
- Defaults on save: `created_by` and `created_on` once; `modified_by` and `modified_on` each time; `status` Draft and `version` 1.0 when empty.
- JSON validation: when any of `data_sources`, `query_config`, `filters_config`, `aggregation_config`, `visualization_config`, `export_config`, `schedule_config`, `permissions_config`, `alerts_config`, `performance_config`, `template_config`, `execution_history` or `performance_metrics` has a value that is not valid JSON, saving fails with `<Field Name> must be valid JSON` (for example `Data Sources must be valid JSON`).
- Data sources (`data_sources`, a JSON object keyed by a source name): each source has `type` `doctype` (default) or `sql`. A `doctype` source reads `doctype`, `fields` (default `['name']`) and `conditions`, and runs `frappe.get_all` ordered by `creation desc`. A `sql` source runs `query` with `params` after `{start_date}` and `{end_date}` are replaced. Any other type returns an empty list.
- Filters: `filters_config` is merged with the filters passed at run time. When no `date_range` is present it defaults to the last 30 days (`start`, `end`). For `doctype` sources the date range filters `creation` between start and end, and the keys `status`, `priority`, `severity` and `category` are applied to the field of the same name. Other keys are ignored.
- Aggregation: `aggregation_config` is keyed by source name with `group_by` (list of fields) and `aggregations` (field to function, as used by pandas, for example `count` or `mean`). Sources without an entry, or without both settings, are returned unchanged. An empty source returns an empty list.
- Output formats: `json` (default; text with two-space indentation), `csv` (one block per source headed `Source: <name>`) and `excel` (one worksheet per source, sheet name cut to 31 characters). Any other value returns the raw data.
- Run bookkeeping: after a successful run `execution_count` increases by 1, `last_run` is set, `average_runtime` is updated as (previous average + this run) / 2 (the first run sets it directly), `performance_metrics` is updated and the document is saved. Each run, successful or not, is appended to `execution_history` with timestamp, status, run time, user and any error; only the latest 100 entries are kept.
- Errors during a run are not raised: the result is `{error: <message>}`. Query errors are logged and produce empty data for that run.
- Scheduling: on every save, when `is_scheduled` is checked and `status` is Active, one run is queued (queue `default` for `hourly`, `long` for `daily` or `weekly`; the frequency comes from `schedule_config` and defaults to `daily`). The queued job runs `execute_scheduled_report`. Other frequencies queue nothing. The app has no recurring scheduler entry for these reports, and `next_run` is not set by the controller.
- Delivery (`delivery_method` or the method passed in): Email sends the report to the addresses in Recipients as an attachment named `<report name>.json`, `.csv` or `.txt` (from `export_config.format`; default json), with subject `Report: <report name>`. File System writes to `export_config.file_path` (default `/tmp/<report name>`) and rejects any resolved path outside `/tmp` with `Invalid export file path: outside permitted directory`. API posts the JSON to `export_config.api_url` with an optional bearer token `export_config.api_key`. FTP uploads `<report name>.json` using `export_config.ftp_config` (`host`, `user`, `password`). Print delivers nothing. Delivery errors are logged and not shown.
- Whitelisted `execute_report_on_demand(report_id, filters=None, output_format='json')` runs the report and returns the formatted result or `{error}`.
- Whitelisted `execute_scheduled_report(report_id)` runs the report, delivers it and returns `{success: true, message: ...}` or `{success: false, error: ...}`.
- Whitelisted `create_standard_reports()` creates three Active reports and returns `{success: true, reports: [names]}`: Compliance Overview Report (Compliance Check grouped by status over the last 90 days, plus Regulatory Requirement), Risk Assessment Report (Risk Assessment grouped by type and rating with mean score) and Audit Findings Report (Audit Finding grouped by severity and finding status with mean overdue days).
- The fields `visualization_config`, `query_config`, `permissions_config`, `alerts_config`, `performance_config`, `template_config`, `custom_logic`, `report_columns`, `report_category`, `is_template` and `attachments` are stored and checked for valid JSON only where marked above; no controller reads them to change a run. `custom_logic` is not executed.
- Report Recipient rows: Email delivery uses the `email` of every row that has one; the `send_report` checkbox is not read.

## Related pages

- [Reference index](README.md)
