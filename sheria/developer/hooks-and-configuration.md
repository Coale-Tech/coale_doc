---
title: Hooks and configuration
order: 20
---

Everything Sheria wires into Frappe is declared in `sheria/hooks.py`. This page lists it.

## Application metadata

| Key | Value |
|---|---|
| `app_name`, `app_title` | `sheria`, Sheria |
| `app_publisher`, `app_license` | CoaleTech, MIT |
| `required_apps` | frappe, erpnext, hrms, drive |
| `add_to_apps_screen` | Sheria, route `/app/sheria` |
| `after_install`, `before_uninstall` | `sheria.install.after_install`, `sheria.uninstall.before_uninstall` |

## Document events

| DocType | Event | Handler |
|---|---|---|
| Lead | validate | `crm_hooks.validate_lead` (KRA PIN format and uniqueness, name by client type) |
| Opportunity | validate, on_update | `crm_hooks.validate_opportunity`, `crm_hooks.on_opportunity_update` (can create a case) |
| Task | on_update | `task_hooks.on_task_update` |
| Timesheet | before_save | `timesheet_hooks.set_billing_rate` |
| Case Hearing | on_update | `case_hearing.on_hearing_update`, `ai.auto_review.on_case_hearing_update` |
| Legal Case | validate | ERPNext Service Level Agreement `apply` |
| Legal Case | after_insert | `ai.auto_review.on_legal_case_insert` |
| Legal Case | on_update | `whatsapp_hooks.on_legal_case_update`, `drive_integration.sync_case_access` |
| Service Request | on_update | `service_request.on_request_update` |
| WhatsApp Message | after_insert | `voice_assistant.webhook.on_whatsapp_message` |
| Payment Entry | on_submit, on_cancel | `payment_hooks.on_payment_entry_submit`, `on_payment_entry_cancel` |
| Drive File | after_insert | `document_intelligence.hooks_impl.on_drive_file_created` |

Trust Account Transaction is deliberately **not** here: its controller methods (`validate`, `on_submit`, `on_cancel`) do all the work, and a second registration would run them twice.

## Permissions

`permission_query_conditions` and `has_permission` hooks scope list and document access for Legal Case, Service Request, Consultation, Client Feedback, Case Hearing, Legal Fee, Attendance Fee Note, Investigation, IP Registration, External Counsel Engagement and Invoice, External Counsel (document check only) and Contract. Trust Account Transaction and Ledger have none; access is by role. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Scheduler

See [Scheduled jobs](../administration/scheduled-jobs.md) for the full list: hourly (daily brief), daily (hearing reminders, instructions, invitations, IP renewals), weekly (metrics, client updates, fee reminders), monthly (archive) and `daily_long` (log cleanup).

## Fixtures

Exported on `bench export-fixtures`: Notifications, Custom Fields and Property Setters whose module is *Legal Practice*, and Custom DocPerms for the Legal Admin and Lawyer roles. They live in `sheria/fixtures/`.

## Client scripts and assets

| Key | Files |
|---|---|
| `doctype_js` | Customer (`customer_trust.js`), Legal Case, Case Hearing, Service Request, Consultation, Client Feedback, Legal Document Template |
| `doctype_list_js` | Legal Case list |
| `app_include_js` | `sheria_desk.bundle.js` |
| `web_include_css`, `web_include_js` | `sheria_web.bundle.css`, `sheria_web.bundle.js` |
| `website_route_rules` | `/sheria/<path:app_path>` serves the web app |
| `jinja.methods` | `sheria.theme.case_status_color`, `sheria.theme.service_request_status_color` |

## Configuration reference

| Where | What |
|---|---|
| **Sheria Settings** | Every runtime option; see [Sheria Settings](../reference/sheria-settings.md). |
| `site_config.json` | No Sheria-specific keys are needed. Secrets (AI, WhatsApp, e-signature) are stored in settings records as Password fields. |
| `pyproject.toml` | Python dependencies: `google-genai`, `google-cloud-texttospeech`, `pytesseract`, `PyMuPDF`. OCR also needs the Tesseract program installed on the server. |

> **Unverified:** the exact system packages required by OCR on your host depend on its operating system; see [Document intelligence](../workflows/document-intelligence-and-drive.md).
