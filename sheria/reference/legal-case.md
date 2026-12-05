---
title: Legal Case
order: 10
---

The **Legal Case** is the matter file: parties, court, dates, fees, hearings, documents and the AI review of one piece of work. For how it is used day to day, read [Matter lifecycle](../workflows/matter-lifecycle.md).

![Legal Case form](../images/matter-lifecycle-01-case-details.png)

## Behaviour

| Event | What Sheria does |
|---|---|
| Validate | Sets **Case Year** from *Filing Date*. When *Status* changes, appends a row to the **Case Status Table** (status history). Applies the Service Level Agreement, if one is configured. |
| After insert | Creates the case's Drive folder in the background and runs the AI auto-review when **Enable AI Review** is on in [Sheria Settings](../getting-started/sheria-settings.md). Neither runs during an e-filing import. |
| On update | Sends the WhatsApp case notification (when enabled) and refreshes Drive sharing for the lawyers on the case. |
| Statuses | Open, In Progress, Hearing Scheduled, Ready for Review, Pending Judgement, Judgement Delivered, Closed, Archived. |

Other records move the status automatically: a hearing scheduled sets **Hearing Scheduled**; an outcome of Granted or Denied sets **Judgement Delivered**; when every Task on the case is Completed or Cancelled the case moves to **Ready for Review**. See [Hearings and reminders](../workflows/hearings-and-reminders.md).

## Form buttons

| Menu | Buttons |
|---|---|
| Create | Generate Document, Sales Order (only until one exists), Generate Invoice, Add Legal Fee |
| Documents | Upload Document, Open Drive Folder |
| Email | Send Email |
| AI | Run AI Review (Re-run AI Review once a review exists) |
| View | Sales Order (once linked) |

The list view has two bulk actions on the selected rows: **Assign Lawyer** and **Change Status**.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Case Type | `case_type` | Link | Yes | Links to `Case Type`. |
| Case Year | `case_year` | Data |  | Read-only. |
| Status | `status` | Select |  | Options: `Open`, `In Progress`, `Hearing Scheduled`, `Ready for Review`, `Pending Judgement`, `Judgement Delivered`, `Closed`, `Archived`. Default: `Open`. |
| Client | `client` | Link | Yes | Links to `Customer`. |
| Assigned Lawyer | `assigned_lawyer` | Link |  | Links to `Employee`. |
| Practice Area | `practice_area` | Link |  | Links to `Practice Area`. |
| Description | `description` | Text Editor |  |  |
| Legislation | `legislation_table` | Table |  | Links to `Legislation Table`. |
| Case Documents | `case_documents_table` | Table |  | Links to `Case Documents Table`. |
| Drive Folder | `drive_folder` | Link |  | Frappe Drive folder holding this matter's documents. Links to `File`. Read-only. |
| Appellants | `appellant_table` | Table |  | Links to `Appellant Table`. |
| Respondents | `respondent_table` | Table |  | Links to `Respondent Table`. |
| Court | `court` | Link |  | Links to `Court`. |
| Court Case Number | `court_case_number` | Data |  |  |
| E-Filing Tracking No. | `efiling_tracking_no` | Data |  |  |
| E-Filing URL | `efiling_url` | Small Text |  | Read-only. |
| E-Filing Last Synced | `efiling_last_synced` | Datetime |  | Read-only. |
| Judges | `judge_table` | Table |  | Links to `Judge Table`. |
| Our Lawyers | `lawyer_table` | Table |  | Links to `Lawyer Table`. |
| Opposition Lawyers | `opposition_lawyer_table` | Table |  | Links to `Opposition Lawyer Table`. |
| Filing Date | `filing_date` | Date |  |  |
| Opening Date | `opening_date` | Date |  | Default: `Today`. |
| Deadline Date | `deadline_date` | Date |  |  |
| Closed Date | `closed_date` | Date |  |  |
| Outcome | `outcome` | Small Text |  |  |
| Judgement | `judgement` | Text Editor |  |  |
| Judgement Date | `judgement_date` | Date |  |  |
| Result History | `result_history_table` | Table |  | Links to `Result History Table`. |
| Status History | `case_status_table` | Table |  | Links to `Case Status Table`. |
| Expected Fee | `expected_fee` | Currency |  |  |
| Billing Type | `billing_type` | Select |  | Options: `Fixed`, `Hourly`, `Retainer`, `Contingency`, `Pro Bono`. |
| Sales Order | `sales_order` | Link |  | Links to `Sales Order`. Read-only. |
| Opportunity | `opportunity` | Link |  | Links to `Opportunity`. |
| Service Request | `service_request` | Link |  | Links to `Service Request`. |
| AI Review Status | `ai_review_status` | Select |  | Options: `Pending`, `Reviewed`, `Failed`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Read-only. |
| AI Risk Flags | `ai_risk_flags` | Small Text |  | Read-only. |
| AI Suggested Next Steps | `ai_suggested_next_steps` | Small Text |  | Read-only. |
| AI Missing Info | `ai_missing_info` | Small Text |  | Read-only. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Read-only. |
| Emails | `correspondence_html` | HTML |  |  |
| Case Files | `files_browser` | HTML |  |  |

## Naming and type

- DocType: `Legal Case` (module Legal Practice), standard.
- Naming: `CASE-.YYYY.-.#####`.
- Linked DocTypes: `Case Type`, `Customer`, `Employee`, `Practice Area`, `Legislation Table`, `Case Documents Table`, `File`, `Appellant Table`, `Respondent Table`, `Court`, `Judge Table`, `Lawyer Table`, `Opposition Lawyer Table`, `Result History Table`, `Case Status Table`, `Sales Order`, `Opportunity`, `Service Request`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |
| Client | Yes |  |  |  |  |

## Child tables

### Case Status Table

Status history written by the system.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Status | `status` | Data | Yes |  |
| Date | `date` | Date |  | Default: `Today`. Read-only. |
| Changed By | `changed_by` | Link |  | Links to `User`. Read-only. |
| Notes | `notes` | Small Text |  |  |

### Appellant Table and Respondent Table

The parties on each side.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Party Name | `party_name` | Data | Yes |  |
| Party Type | `party_type` | Select |  | Options: `Individual`, `Company`, `Government`, `Other`. |
| Contact Person | `contact_person` | Data |  |  |
| Contact Number | `contact_number` | Data |  | Format: Phone. |
| Email | `email_address` | Data |  | Format: Email. |

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Party Name | `party_name` | Data | Yes |  |
| Party Type | `party_type` | Select |  | Options: `Individual`, `Company`, `Government`, `Other`. |
| Contact Person | `contact_person` | Data |  |  |
| Contact Number | `contact_number` | Data |  | Format: Phone. |
| Email | `email_address` | Data |  | Format: Email. |

### Judge Table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Judge Name | `judge_name` | Data | Yes |  |
| Designation | `designation` | Data |  |  |
| Contact Info | `contact_info` | Data |  |  |

### Lawyer Table and Opposition Lawyer Table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Lawyer | `lawyer` | Link | Yes | Links to `Employee`. |
| Role | `role` | Data |  |  |

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Lawyer Name | `lawyer_name` | Data | Yes |  |
| Firm | `firm` | Data |  |  |
| Phone | `phone` | Data |  | Format: Phone. |
| Email | `email` | Data |  | Format: Email. |

### Legislation Table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Legislation | `legislation_reference` | Data | Yes |  |
| Section | `section` | Data |  |  |
| Description | `description` | Small Text |  |  |

### Case Documents Table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Name | `document_name` | Data | Yes |  |
| Document Type | `document_type` | Select |  | Options: `Pleading`, `Evidence`, `Court Order`, `Correspondence`, `Contract`, `Other`. |
| Drive File | `drive_file` | Link |  | Links to `File`. Read-only. |
| Legacy Attachment (pre-Drive) | `file_attachment` | Attach |  | Read-only. Hidden. |
| Date Uploaded | `date_uploaded` | Date |  | Default: `Today`. |

### Result History Table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Date | `date` | Date |  |  |
| Result | `result` | Data | Yes |  |
| Notes | `notes` | Small Text |  |  |

## See also

[Case Hearing](case-hearing.md), [Legal Fee](legal-fee.md), [Case Status Report](../reports/case-status-report.md), [Case Billing Summary](../reports/case-billing-summary.md)
