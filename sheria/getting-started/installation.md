---
title: Installation
order: 10
---

Sheria is a Frappe application (app name `sheria`, publisher CoaleTech, licence MIT). This page lists what it needs and what installing it sets up. Everything on it is taken from the app's `pyproject.toml`, `hooks.py` and `install.py`.

## Requirements

| Requirement | Detail |
|---|---|
| Frappe Framework | Version 16 (`pyproject.toml` leaves the Frappe pin to bench). |
| Python | 3.14 or later (`requires-python = ">=3.14"`). |
| Required apps | `frappe`, `erpnext`, `hrms`, `drive` (the `required_apps` list in `hooks.py`). Bench refuses to install Sheria on a site that lacks any of them. |
| Python packages | `google-genai`, `google-cloud-texttospeech`, `pytesseract` and `PyMuPDF`. Bench installs them with the app. They support the Voice assistant and the document OCR features. |
| Optional apps | `frappe_whatsapp` (the default WhatsApp provider, see [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)). Nothing else is needed for matters, hearings, billing and trust accounting. |

Sheria bills through ERPNext (Sales Order, Sales Invoice, Payment Entry, Purchase Invoice) and uses HR records as lawyers (Employee, Timesheet), so the site needs a Company, a Chart of Accounts and at least one Employee before you use the billing workflows.

## Install on a bench

```bash
bench get-app <repository-url-supplied-by-CoaleTech>
bench --site yoursite.example.com install-app sheria
bench --site yoursite.example.com migrate
```

On Frappe Cloud, add the app to the bench group and install it on the site from the dashboard.

## What the install creates

The `after_install` hook (`sheria.install.after_install`) runs once and creates the following. Every step skips records that already exist, so running it again does not overwrite your data.

| Created | Detail |
|---|---|
| Roles | Legal Admin, Lawyer, Legal Assistant, Client. |
| Practice Areas (10) | Corporate Law, Criminal Law, Family Law, Constitutional Law, Property Law, Tax Law, Employment Law, Immigration Law, Environmental Law, Commercial Law. |
| Case Types (10) | Civil Suit, Criminal Case, Constitutional Petition, Judicial Review, Appeal, Commercial Dispute, Land Case, Family Matter, Succession, Employment Dispute. |
| Court Types (4) | High Court, Court of Appeal, Supreme Court, Magistrate Court. |
| Courts (6) | High Court - Nairobi, Court of Appeal - Nairobi, Supreme Court, Magistrate Court - Nairobi, Magistrate Court - Mombasa, Magistrate Court - Kisumu. |
| Sheria Settings defaults | Currency `KES`, case number prefix `CASE`, hearing reminder days 7, case timeline on, client portal on, online booking on, default billing type Hourly, archive after 2 years. See [Sheria Settings](sheria-settings.md). |
| Custom fields | 53 fields on Employee, Lead, Opportunity, Task, Timesheet, Timesheet Detail and Customer. See [Custom fields](../reference/custom-fields.md). |
| Notifications | Eight email notifications. See [Notifications](../administration/notifications.md). |
| Letter Head | A default letter head built from your default Company, created only if the site has no default letter head. |
| Print formats | Legal Case - Standard, Service Request - Standard, Case Hearing - Client Update Letter. |
| Document templates | Standard Engagement Letter and General Power of Attorney. See [Legal Document Template](../reference/legal-document-template.md). |
| Ollama models | A curated list of five model names for the AI features. See [Ollama Model](../reference/ollama-model.md). |
| Drive team | The firm's Frappe Drive team, created on a best-effort basis; it is also created on first use if this step fails. |

## Check the installation

1. Open the Desk and look for the **Legal Practice** workspace in the sidebar app switcher.
2. Open **Legal Practice > Legal Case > New**. The form opens with the tabs Details, Parties & Court, Timeline, Financials, AI Review, Correspondence and Files.
3. Open **Sheria Settings** and continue with the [first run checklist](first-run-checklist.md).

## Related pages

- [First run checklist](first-run-checklist.md)
- [Roles and permissions](roles-and-permissions.md)
- [Frontend access](frontend-access.md)
