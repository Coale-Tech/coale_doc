---
title: Introduction
order: 10
---

This page explains the concepts Mkaguzi is built around, the order in which audit work moves through the application, how the eight modules divide the DocTypes between them, and where the AI features and continuous monitoring fit. Read it before [installing](installation.md) the app or opening the [first-run setup](first-run-setup.md).

## Concepts

| Term | Meaning in Mkaguzi |
|------|--------------------|
| [Audit Charter](../reference/audit-charter.md) | The approved document that gives the internal audit function its purpose, authority and responsibility. Only one charter is Active at a time. |
| [Audit Universe](../reference/audit-universe.md) | The list of auditable entities (processes, functions, departments, locations, systems, compliance areas), each with an inherent and a residual risk rating. |
| [Risk Assessment](../reference/risk-assessment.md) | A risk register entry with impact, likelihood and an overall rating. The [Risk Heatmap](../reports/risk-heatmap.md) plots these on a 5 by 5 grid. |
| [Annual Audit Plan](../reference/annual-audit-plan.md) | The year's schedule of audits, one row per Audit Universe entity, with resources and days. |
| [Audit Engagement](../reference/audit-engagement.md) | One audit assignment, from Planning through Fieldwork, Reporting and review to Issued. |
| [Audit Program](../reference/audit-program.md) and [Working Paper](../reference/working-paper.md) | The planned procedures and the evidence of the tests performed. |
| [Audit Finding](../reference/audit-finding.md) | A recorded issue, written as condition, criteria, cause, consequence and recommendation, with a severity and a responsible person. |
| [Corrective Action Plan](../reference/corrective-action-plan.md) | The agreed management action for a finding, with a target date. |
| [Audit Report](../reference/audit-report.md) | The issued report for an engagement. Issuing it sets the engagement to Issued. |
| Agent | One of three automated analysers (Financial, Risk, Compliance) that read ERPNext data and create findings. See [Agents and Ollama](../workflows/agents-and-ollama.md). |
| Continuous Monitoring Rule | A scheduled rule that checks ERPNext documents, for example for duplicate supplier bills, and raises exceptions and alerts. |

## The audit lifecycle

```mermaid
flowchart LR
    CH[Audit Charter] --> AU[Audit Universe]
    AU --> RA[Risk Assessment]
    RA --> PL[Annual Audit Plan]
    PL -->|Create Engagements| EN[Audit Engagement]
    EN --> PR[Audit Program]
    EN --> WP[Working Papers]
    EN --> TL[Audit Time Log]
    WP -->|promote| FI[Audit Finding]
    FI --> CA[Corrective Action Plan]
    EN --> RP[Audit Report]
    FI --> RP
    RP --> BR[Board Report]
    CA --> FU[Follow-up Tracker]
    FU -->|verified| CL[Finding closed]
```

1. **Universe and risk.** You list what can be audited and rate its risk. The [Risk Based Audit Candidates](../reports/risk-based-audit-candidates.md) report ranks the entities and can suggest plan items.
2. **Plan.** The Audit Manager or Chief Audit Executive prepares the Annual Audit Plan and sets its Status to Approved. The action **Create Engagements** on an approved plan creates one draft engagement per planned audit.
3. **Engagement.** The engagement moves through the Audit Engagement Approval workflow: Planning, Fieldwork, Reporting, Management Review, Quality Review, Finalized, Issued. Entering Fieldwork creates draft working papers from the audit test templates.
4. **Work papers.** Auditors document tests in working papers (which have their own sign-off workflow), draw GL samples and record hours in the Audit Time Log. The engagement keeps Actual Hours and budget variance up to date.
5. **Findings.** Findings are raised from working papers, by an agent, or with the AI draft helper. The Audit Finding Closure workflow takes them from Open to Closed. A Corrective Action Plan records the management response.
6. **Reports.** The Audit Report is drafted, reviewed, finalised and issued. Board Report, Management Dashboard and the Audit Committee Briefing summarise results for governance bodies.
7. **Follow-up.** The Follow-up Tracker and the overdue notifications keep actions moving until the auditor verifies and closes the finding.

Each stage has a step-by-step page in the [workflows](../workflows/README.md) section.

## Module map

The 128 DocTypes (child tables included) belong to eight modules.

| Module | DocTypes | Examples |
|--------|----------|----------|
| Audit | 54 | Audit Charter, Annual Audit Plan, Audit Calendar, Audit Engagement, Audit Program, Working Paper, Audit Time Log, Audit GL Entry, Audit Report, Audit Committee Briefing, Audit Committee Meeting, Quality Assessment, External Auditor Coordination, Whistleblower Report, Stakeholder Survey, Environmental Audit, Compliance Check, Agent Configuration, Agent Execution Log, Audit Archive, Auditor Competency Profile |
| Findings | 13 | Audit Finding, Corrective Action Plan, Follow-up Tracker, Finding Template |
| Risk | 15 | Audit Universe, Risk Assessment, Risk Indicator, Anomaly Alert, Risk Appetite Framework |
| Compliance | 12 | Compliance Requirement, Compliance Checklist, Regulatory Framework Manager, Tax Compliance Tracker, Regulatory Body |
| Reporting | 10 | Board Report, Management Dashboard, Report Template, Advanced Reporting Engine |
| Mkaguzi | 19 | Mkaguzi Settings, Continuous Monitoring Rule, Monitoring Exception, Mkaguzi Alert, Audit Test Template, Ollama Model, Audit Doctype Catalog, Audit Integrity Report, Module Sync Status, Data Period, Period Type |
| Security | 4 | Advanced Security Framework, Data Privacy Framework, Security Analytics Engine |
| Integration | 1 | Audit Trail Entry |

The six Desk workspaces group these by activity rather than by module; see [Workspaces and navigation](workspaces-and-navigation.md).

## Where continuous monitoring and the AI features fit

```mermaid
flowchart TB
    ERP[ERPNext and HRMS documents] -->|create, submit, cancel| AT[Audit Trail Entry]
    ERP -->|hourly rules| CM[Continuous Monitoring Rule]
    CM --> EX[Monitoring Exception]
    CM --> AL[Anomaly Alert]
    ERP -->|agent tasks| AG[Financial, Risk, Compliance agents]
    AG --> FI[Audit Finding]
    FI -->|AI Review enabled| AI[Ollama model review]
    AI --> FI
    AS[AI Draft in Audit Finding list] --> FI
```

- **Audit trail.** Mkaguzi records the creation, submission and cancellation of selected ERPNext and HRMS documents as [Audit Trail Entry](../reference/audit-trail-entry.md) records. See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md).
- **Continuous monitoring.** An hourly job runs every enabled [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) that is due. A hit creates a Monitoring Exception and, when the rule allows it, an Anomaly Alert. Three rules are seeded at install. See [Continuous monitoring](../workflows/continuous-monitoring.md).
- **Agents.** The Financial, Risk and Compliance agents analyse ERPNext data and create Audit Finding records marked as auto-generated. They run on demand from [Agent Configuration](../reference/agent-configuration.md) and on a quarterly schedule. See [Agents and Ollama](../workflows/agents-and-ollama.md).
- **AI review.** When **Enable AI Review** is ticked in [Mkaguzi Settings](mkaguzi-settings.md), each finding an agent creates is sent to an Ollama model for a second opinion (severity assessment, root cause, refined recommendation, risk narrative). A severity disagreement can notify users.
- **AI draft helper.** In the Audit Finding list, **Actions > AI Draft** opens a dialog that turns an observation into a draft finding. It works from templates alone when AI Review is off. See [AI finding assistant](../workflows/ai-finding-assistant.md).

AI output is advisory. AI review stores its suggested severity in a separate field on the finding and flags a mismatch; it does not change the finding's Risk Rating. The AI draft helper replaces only the text sections of the draft. Reviewers decide.

## What is not in scope

- Mkaguzi does not replace Frappe's own version history or deleted-document list. Edits and deletions of audited documents are not written to the audit trail.
- Some settings are reference information that you record for your own use; [Mkaguzi Settings](mkaguzi-settings.md) lists them.

## Related pages

- [Installation](installation.md)
- [First-run setup](first-run-setup.md)
- [Workflows](../workflows/README.md)
