---
title: Mkaguzi
order: 10
---

Mkaguzi (app `mkaguzi`, publisher Coale Tech) is an internal audit management application for Frappe and ERPNext. It covers the whole life of an internal audit function: the audit charter, the audit universe and risk assessment, the annual audit plan, engagements with programs and working papers, time tracking, findings and corrective actions, audit reports and board reporting, compliance management, continuous monitoring and an audit trail of what users did in ERPNext. It adds optional AI assistance (an AI review of auto-created findings and an AI draft helper for findings) through an Ollama model. The app requires `erpnext` and runs on Frappe version 16.

Mkaguzi uses the IIA International Standards vocabulary (charter, universe, engagement, working paper, finding, criteria-condition-cause-consequence-recommendation) and ships with seed data for it: finding templates, audit test templates, report templates, compliance requirements and role definitions.

## Who it is for

| Role | Typical work |
|------|--------------|
| Chief Audit Executive | Owns the charter, universe and annual plan; reads every report; full access to the audit DocTypes |
| Audit Manager | Prepares plans, runs engagements, reviews working papers and reports, approves corrective actions |
| Auditor | Performs fieldwork, records time and working papers, raises findings |
| Audit Reviewer, Quality Reviewer | Review working papers, reports and engagements before they are finalised |
| Risk Manager | Risk assessments, risk indicators, anomaly alerts, monitoring rules |
| Compliance Officer | Compliance requirements, checklists and checks, whistleblower reports |
| Audit Committee Member | Read access to plans, reports and briefings |
| Management | Responds to findings and works corrective actions |

The permission matrix and the role-gated workflows are in [Roles and permissions](getting-started/roles-and-permissions.md).

## The audit lifecycle

| Stage | What happens | Main DocTypes | Workflow page |
|-------|--------------|---------------|---------------|
| 1. Universe and risk | List everything that can be audited and rate its risk | [Audit Universe](reference/audit-universe.md), [Risk Assessment](reference/risk-assessment.md) | [Audit universe and risk assessment](workflows/audit-universe-and-risk-assessment.md) |
| 2. Plan | Choose what to audit this year and schedule it | [Audit Charter](reference/audit-charter.md), [Annual Audit Plan](reference/annual-audit-plan.md), [Audit Calendar](reference/audit-calendar.md) | [Annual audit plan and calendar](workflows/annual-audit-plan-and-calendar.md) |
| 3. Engagement | Open the engagement and move it from Planning to Issued | [Audit Engagement](reference/audit-engagement.md) | [Engagement lifecycle](workflows/engagement-lifecycle.md) |
| 4. Work papers | Write the audit program and document the tests | [Audit Program](reference/audit-program.md), [Working Paper](reference/working-paper.md), [Audit Time Log](reference/audit-time-log.md) | [Audit programs and working papers](workflows/audit-programs-and-working-papers.md), [Testing and sampling](workflows/testing-and-sampling.md), [Time tracking and utilization](workflows/time-tracking-and-utilization.md) |
| 5. Findings | Record what was found and agree corrective actions | [Audit Finding](reference/audit-finding.md), [Corrective Action Plan](reference/corrective-action-plan.md) | [Findings and corrective actions](workflows/findings-and-corrective-actions.md) |
| 6. Reports | Issue the audit report and report to the board | [Audit Report](reference/audit-report.md), [Board Report](reference/board-report.md) | [Audit reports and board reporting](workflows/audit-reports-and-board-reporting.md) |
| 7. Follow-up | Verify that actions were done and close findings | [Follow-up Tracker](reference/follow-up-tracker.md) | [Follow-up and closure](workflows/follow-up-and-closure.md) |

Continuous monitoring, the AI features, compliance management, governance records and the audit trail run alongside this cycle. They are described in the other [workflow pages](workflows/README.md).

## Modules

The app has eight modules and 128 DocTypes (child tables included). Each module lists its DocTypes in the Desk and in the [reference](reference/README.md) section.

| Module | DocTypes | Content |
|--------|----------|---------|
| Audit | 54 | Charter, annual plan, calendar, engagement, program, working paper, time log, audit report, committee briefing and meeting, quality assessment, external auditor coordination, whistleblower report, stakeholder survey, environmental audit, compliance check, agent configuration and execution log, and their child tables |
| Findings | 13 | Audit Finding, Corrective Action Plan, Follow-up Tracker, Finding Template and child tables |
| Risk | 15 | Audit Universe, Risk Assessment, Risk Indicator, Anomaly Alert, Risk Appetite Framework and child tables |
| Compliance | 12 | Compliance Requirement, Compliance Checklist, Regulatory Framework Manager, Tax Compliance Tracker, Regulatory Body and child tables |
| Reporting | 10 | Board Report, Management Dashboard, Report Template, Advanced Reporting Engine and child tables |
| Mkaguzi | 19 | Mkaguzi Settings, Continuous Monitoring Rule, Monitoring Exception, Mkaguzi Alert, Audit Test Template, Ollama Model, Audit Doctype Catalog, Audit Integrity Report, Module Sync Status, Data Period, Period Type and child tables |
| Security | 4 | Advanced Security Framework, Data Privacy Framework, Security Analytics Engine and one child table |
| Integration | 1 | Audit Trail Entry |

## Scope of this release

- 128 DocTypes in 8 modules, 10 script reports, one Desk page (Risk Heatmap) and 6 workspaces.
- Six Frappe Workflows ship with the app: Audit Engagement Approval, Audit Report Approval, Working Paper Sign-off, Audit Finding Closure, Corrective Action Workflow and Risk Assessment Approval. Other DocTypes use plain status fields that you change by hand.
- The audit trail records the creation, submission and cancellation of selected ERPNext and HRMS documents. It does not record edits or deletions and it does not use a cryptographic hash chain. See [Audit trail and integrity](workflows/audit-trail-and-integrity.md).
- Some settings and fields are reference information that you record for your own use; the field tables mark them, and the notes on each page say where this matters for a procedure, for example in [Mkaguzi Settings](getting-started/mkaguzi-settings.md).
- The AI features need an Ollama Cloud account or a local Ollama server. Without one the app works fully; the AI helper then drafts findings from templates only.

## Sections

| Section | What it contains |
|---------|------------------|
| [Getting started](getting-started/README.md) | Introduction, installation, first-run setup, settings, roles, workspaces |
| [Workflows](workflows/README.md) | One page per business process, step by step |
| [Reference](reference/README.md) | One page per DocType with fields, permissions and controller behaviour |
| [Reports](reports/README.md) | One page per report and the Risk Heatmap |
| [Administration](administration/README.md) | Scheduled jobs, notifications, number cards and charts, web forms, catalog sync, troubleshooting |
| [Developer](developer/README.md) | Architecture, hooks and events, API reference, extending the app |

## Conventions used in these pages

- Screenshots come from a sandbox site with fictional users (for example Amina Wanjiru and Brian Otieno) and the company CoaleTech Ltd.
- Validation messages are quoted from the application source.
- A block starting `> **Unverified:**` marks behaviour that could not be confirmed in code or on screen.
