---
title: Architecture
order: 10
---

Sheria is a standard Frappe app (`sheria`) for Frappe v16 and Python 3.14 or later. It requires `frappe`, `erpnext`, `hrms` and `drive`. It adds DocTypes and reports in ten modules, a Vue web app served at `/sheria`, and an Android wrapper.

## Modules

| Module | Holds |
|---|---|
| Legal Practice | Legal Case, Case Hearing, Legal Fee, Attendance Fee Note and Rate, Court, Judge, Case Type, Court Type, Practice Area, Specialization, Investigation, IP Registration, Sheria Invitation, the three reports and the number cards. Also the CRM, Task, Timesheet and WhatsApp hooks, Drive integration and e-filing import. |
| Client Services | Service Request, Consultation, Client Feedback, Legal Service, Service Category, Legal Resource, Legal Document Template, and the trust accounting pair (Trust Account Transaction and Trust Account Ledger). |
| Sheria | Sheria Settings and the web-app support records (views, dashboards, layouts, notes, tasks). |
| Voice Assistant | Sheria Voice over WhatsApp, the daily brief and staff instructions. |
| Contracts, Esignature | Contract lifecycle and signature requests with providers. |
| Document Intelligence, Cloud Sync | OCR and search for Drive files; cloud storage connections. |
| Client Portal | Portal access grants and external-counsel records. |
| Legal Advisory | Conveyancing, legal opinions and legislative drafts. |

The AI code lives in the `ai` package and is called from the doctype controllers, hooks and the API.

## Layers

```text
Desk forms (public/js/*.js)        Web app (frontend/ -> public/frontend)
        |                                   |
        +--------------+--------------------+
                       v
        Whitelisted methods  (api.py, api_*.py, <module>/api.py)
                       v
        Billing and payments (billing.py, payment_hooks.py)
        Doctype controllers   (validate, on_submit, autoname)
                       v
                  ERPNext / HRMS / Drive documents
```

- **Controllers** hold the rules (status transitions, trust balances, fee-note approval).
- **`billing.py`** is the single place that creates Sales Orders and Sales Invoices; the API methods, the case buttons and the web app all call it.
- **Hooks** (see [Hooks and configuration](hooks-and-configuration.md)) connect Sheria to ERPNext documents: Timesheet pricing, Payment Entry sync, Lead validation.
- **Permissions** are role-based on each DocType, with extra *query conditions* and `has_permission` hooks that scope lawyers to their cases and clients to their own records.

## Integration points with ERPNext

| ERPNext document | How Sheria uses it |
|---|---|
| Customer | The client of a case. Gains the **Trust Balance** field. |
| Employee | The lawyer. Gains lawyer, billing-rate and metrics fields. |
| Sales Order, Sales Invoice, Payment Entry | Fee agreement, billing and payment tracking. |
| Purchase Invoice | Created when an Attendance Fee Note is approved. |
| Timesheet, Task | Linked to a case; priced from the Employee's hourly rate. |
| Lead, Opportunity | Gain legal intake fields; an Opportunity can create a case. |
| Drive (app) | One folder per case, kept in step with the case's permissions. |

## Trust accounting is separate from the ledger

Trust Account Transactions are submittable documents that update a Trust Account Ledger and the Customer's trust balance. They do not create ERPNext journal or payment entries, so the firm's general ledger and the client money ledger are kept apart on purpose.

## Install and migrate

`after_install` creates the roles, reference data, settings defaults, custom fields, notifications, letter head, print formats, templates and Ollama model records, and provisions the firm's Drive team. Patches listed in `patches.txt` run after model sync and seed or refresh templates, print formats, Ollama models and the workspace. `before_uninstall` removes the app's Custom Fields and Notifications only; your cases, customers and other data stay.

## Tests

Python tests sit in `sheria/tests` and next to the code (`test_*.py`). The web app uses Vitest and Playwright (`frontend/package.json`). Run the Python tests on a development site, never on a live one.
