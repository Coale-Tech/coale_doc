---
title: Sheria
order: 10
---

Sheria (app `sheria`, publisher CoaleTech) is a Frappe application for running a law practice: matters and court cases, hearings and reminders, attendance fee notes, trust accounting, billing through ERPNext, client intake, contracts and e-signature, an AI case reviewer and a WhatsApp voice assistant. It requires `frappe`, `erpnext`, `hrms` and `drive`, and gives staff two interfaces: the Frappe Desk (workspaces, lists, forms and reports) and a Vue web app at `/sheria` (see [Frontend access](getting-started/frontend-access.md)).

![The Sheria workspace](images/dashboards-and-number-cards-01-workspace.png)

## Who uses it

| Role | Typical work |
|---|---|
| Legal Admin | Runs the practice: assigns cases, approves fee notes, manages trust accounts and settings. |
| Lawyer | Works the matters assigned to them: hearings, fees, time, client updates. |
| Legal Assistant | Supports lawyers, handles IP registrations and invitations. |
| Client | Sees their own matters, requests, documents and invoices through the portal. |
| System Manager | Installs and configures the application. |

The full matrix is in [Roles and permissions](getting-started/roles-and-permissions.md).

## Module map

| Area | Records | Page |
|---|---|---|
| Matters | Legal Case, Case Hearing, Court, Judge, Case Type | [Matter lifecycle](workflows/matter-lifecycle.md), [Hearings and reminders](workflows/hearings-and-reminders.md) |
| Fees | Legal Fee, Attendance Fee Note and Rate, Sales Order and Invoice | [Billing and invoicing](workflows/billing-and-invoicing.md), [Attendance fee notes](workflows/attendance-fee-notes.md) |
| Client money | Trust Account Transaction and Ledger | [Trust accounting](workflows/trust-accounting.md) |
| Client intake | Legal Service, Service Request, Consultation, Client Feedback, Legal Resource | [Client intake and services](workflows/client-intake-and-services.md) |
| Investigations and IP | Investigation, IP Registration | [Investigations and IP](workflows/investigations-and-ip.md) |
| Contracts | Contract, versions, clauses, signature requests | [Contracts](workflows/contracts.md), [E-signature](workflows/e-signature.md) |
| Advisory | Conveyancing, Legal Opinion, Legislative Draft | [Legal advisory](workflows/legal-advisory.md) |
| Portal | Portal grants, external counsel | [Client portal and external counsel](workflows/client-portal-and-external-counsel.md) |
| AI and voice | Case reviewer, Sheria Voice, daily brief | [AI case reviewer](workflows/ai-case-reviewer.md), [Sheria Voice and WhatsApp](workflows/sheria-voice-whatsapp.md) |
| Documents | Drive folders, OCR index, cloud sync | [Document intelligence and Drive](workflows/document-intelligence-and-drive.md), [Cloud sync](workflows/cloud-sync.md) |

## How the documentation is organised

| Section | Use it to |
|---|---|
| [Getting started](getting-started/README.md) | Install, configure and give people access. |
| [Workflows](workflows/README.md) | Follow a task from start to finish. |
| [Reference](reference/README.md) | Look up every field of every record. |
| [Reports](reports/README.md) | Understand the reports and dashboards. |
| [Administration](administration/README.md) | Run notifications, scheduled jobs, providers and the API. |
| [Developer](developer/README.md) | Extend the app or work on its code. |

Sheria produces drafts and reminders; legal judgement stays with your lawyers. The AI features are advisory and off until you enable them.
