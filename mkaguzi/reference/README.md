---
title: Reference
order: 40
---

One page per DocType of the Mkaguzi app (`mkaguzi`): 54 standalone DocTypes plus 74 child tables, which are documented inside the page of the DocType that embeds them. Each page gives the purpose, form screenshots, every non-layout field (type, required, default, options, notes), naming, permissions from the DocType JSON, linked DocTypes and the controller behaviour with exact validation messages.

The app is organised in eight modules: **Mkaguzi** (platform records), **Audit**, **Findings**, **Risk**, **Compliance**, **Reporting**, **Integration** and **Security**. The pages below are grouped by audit activity instead of by module.

## Audit universe, risk and monitoring

- [Audit Universe](./audit-universe.md) - The Audit Universe is the register of every auditable entity (process, function, department, location, system or compliance area) the internal audit function could audit. Child tables: Audit Universe Key Control, Audit Universe Risk Factor
- [Risk Assessment](./risk-assessment.md) - A Risk Assessment is a periodic or continuous evaluation of the organisation's risks for a fiscal year. Child tables: Anomaly Alert Link, Assessment Team Member, Assessment Trigger, Risk Assessment Action, Risk Assessment Register, Risk Indicator Link, Top Risk Summary
- [Risk Indicator](./risk-indicator.md) - A Risk Indicator is a measurable metric (a KPI, risk metric, compliance score, anomaly measure or predictive measure) with a current value and a threshold
- [Risk Appetite Framework](./risk-appetite-framework.md) (single) - The Risk Appetite Framework is a single record that states how much risk the organisation accepts, overall and per risk category. Child tables: Risk Appetite Statement
- [Anomaly Alert](./anomaly-alert.md) - An Anomaly Alert records a detected irregularity: a financial, timing, access, volume or pattern anomaly, or a predictive warning
- [Continuous Monitoring Rule](./continuous-monitoring-rule.md) - A Continuous Monitoring Rule defines an automated data check on another DocType, such as duplicate supplier bills or records with a missing value
- [Monitoring Exception](./monitoring-exception.md) - A Monitoring Exception is one record flagged by a Continuous Monitoring Rule, for example a duplicate payment or a missing remark
- [Mkaguzi Alert](./mkaguzi-alert.md) - A Mkaguzi Alert is a general notification record for an audit-office event such as an item coming due, an overdue item, missing data, a risk alert, a schema change or an anomaly
- [Audit Test Template](./audit-test-template.md) - An Audit Test Template is a reusable set of test procedures for a type of audit work (for example vouching, inventory count observation or user access review). Child tables: Test Procedure

## Audit planning

- [Audit Charter](./audit-charter.md) - The Audit Charter is the formal document that sets out the internal audit function's purpose, authority, responsibility, reporting line, scope and independence, as required by the internal audit standards
- [Annual Audit Plan](./annual-audit-plan.md) - The Annual Audit Plan is the year-level schedule of audits for the internal audit function. Child tables: Annual Audit Plan Budget, Annual Audit Plan Item, Annual Audit Plan Resource, Annual Audit Plan Risk Priority
- [Audit Calendar](./audit-calendar.md) - An Audit Calendar entry schedules one audit (one Audit Universe entity) on the timeline: planned and actual dates, lead auditor and team, milestones and execution notes. Child tables: Audit Calendar Milestone, Audit Calendar Team Member
- [Auditor Competency Profile](./auditor-competency-profile.md) - The Auditor Competency Profile holds one auditor's qualifications: certifications, skills, continuing professional education (CPE) hours, performance and development plan. Child tables: Auditor CPE Entry, Auditor Certification, Auditor Skill Entry

## Audit execution

- [Audit Engagement](./audit-engagement.md) - An Audit Engagement is one audit assignment from planning to issue: objectives, scope and period, team, timeline, budget in hours, findings roll-up, opinion, quality review and amendments. Child tables: Audit Contact, Audit Engagement Data Period, Audit Team Member, Engagement Amendment
- [Audit Program](./audit-program.md) - An Audit Program is the list of audit procedures to be performed in an engagement, with the objectives and risk areas they address. Child tables: Audit Procedure, Risk Area
- [Working Paper](./working-paper.md) - A Working Paper is the auditor's documented evidence for one piece of audit work: objective, scope, method, work performed, sample, exceptions, analytical results, conclusion and cross references. Child tables: Analytical Procedure Result, Audit Finding, Cross Reference, Error Exception, Revision, Sample Item
- [Audit Time Log](./audit-time-log.md) - An Audit Time Log records hours an auditor spent on an engagement on a given day and phase
- [Audit GL Entry](./audit-gl-entry.md) - An Audit GL Entry is the audit review record for a single ERPNext General Ledger entry that was sampled or flagged for testing
- [Audit Archive](./audit-archive.md) - Audit Archive keeps a permanent snapshot of an audit record at the moment it is deleted, so deleted evidence stays recoverable

## Findings and corrective actions

- [Audit Finding](./audit-finding.md) - An Audit Finding records one issue raised during an audit engagement, written in the condition, criteria, cause, consequence and recommendation (5C) structure. Child tables: Finding Action Milestone, Finding Affected Location, Finding Evidence, Finding Follow-up Activity, Finding Related Finding, Finding Status Change
- [Finding Template](./finding-template.md) - A Finding Template is a reusable set of 5C wording (condition, criteria, cause, consequence, recommendation) plus suggested action-plan details for a recurring type of finding, such as segregation of duties or missing approvals
- [Corrective Action Plan](./corrective-action-plan.md) - A Corrective Action Plan (CAP) records the actions management commits to take to resolve an Audit Finding: who owns it, the target date, the milestones, cost and resources, progress, and how completion is verified. Child tables: Finding Action Milestone
- [Follow-up Tracker](./follow-up-tracker.md) - A Follow-up Tracker monitors the implementation of one Audit Finding after the report is issued. Child tables: Finding Follow-up Activity

## Reporting

- [Audit Report](./audit-report.md) - An Audit Report is the formal report issued for an Audit Engagement. Child tables: Appendix, Detailed Finding, Distribution, Key Finding Summary, Report Revision
- [Board Report](./board-report.md) - A Board Report is the periodic report from internal audit to the board and audit committee
- [Report Template](./report-template.md) - A Report Template stores layout and styling settings for a type of audit report: which sections to include, fonts, page setup, header colours, table style, severity highlight colours and footer text
- [Advanced Reporting Engine](./advanced-reporting-engine.md) - The Advanced Reporting Engine stores a configurable data report: which DocTypes or SQL queries to read, filters, grouping and aggregation, an export format and an optional delivery schedule with recipients. Child tables: Report Recipient
- [Management Dashboard](./management-dashboard.md) - A Management Dashboard stores a set of audit KPIs (engagements, findings, compliance and corrective actions) for a chosen time period, together with chart settings

## Compliance and regulation

- [Compliance Requirement](./compliance-requirement.md) - A Compliance Requirement is a master record for one recurring obligation: what the rule is, which regulatory body or standard it comes from, how often it applies, how its due date is worked out, who is responsible and what penalti. Child tables: Penalty, Requirement Detail
- [Compliance Checklist](./compliance-checklist.md) - A Compliance Checklist is one filing period's to-do list of statutory and regulatory obligations. Child tables: Checklist Item, Compliance Alert
- [Compliance Check](./compliance-check.md) - A Compliance Check records one assessment of one Compliance Requirement: whether the organisation is Compliant, Non-Compliant, Partially Compliant or the requirement is Not Applicable, how severe any gap is, the evidence and findi
- [Regulatory Framework Manager](./regulatory-framework-manager.md) - A Regulatory Framework Manager record describes one regulatory or standards framework the organisation tracks (for example a data-protection law or an international standard): its version, effective date, status, requirements, res. Child tables: Framework Responsible Party, Framework Timeline, Regulatory Requirement
- [Regulatory Body](./regulatory-body.md) - Regulatory Body is a master list of regulators and standards bodies, with a website and a description
- [Tax Compliance Tracker](./tax-compliance-tracker.md) - A Tax Compliance Tracker records one tax period's statutory filings and payments for Kenyan-style obligations: VAT, PAYE, withholding tax, NSSF and NHIF. Child tables: Tax Issue

## Governance and assurance

- [Audit Committee Meeting](./audit-committee-meeting.md) - An Audit Committee Meeting records a meeting of the audit committee: when and where it was held, who chaired and attended, the agenda, discussion, decisions, action items and the approved minutes. Child tables: Audit Committee Action Item, Audit Committee Attendee
- [Audit Committee Briefing](./audit-committee-briefing.md) - An Audit Committee Briefing is the Chief Audit Executive's periodic report pack for the audit committee: an executive summary, an overall assurance opinion, headline metrics on audit activity, findings and risk indicators for a re
- [Quality Assessment](./quality-assessment.md) - A Quality Assessment records an assessment of the internal audit function against the IIA professional standards, as part of the Quality Assurance and Improvement Program. Child tables: Quality Assessment Action, Quality Assessment Item
- [External Auditor Coordination](./external-auditor-coordination.md) - An External Auditor Coordination record tracks internal audit's liaison with an external audit firm or examining body: the engagement period and milestones, external contacts, scope, whether internal audit will rely on the externa. Child tables: External Audit Document Request, External Auditor Contact
- [Stakeholder Survey](./stakeholder-survey.md) - A Stakeholder Survey is one stakeholder's feedback on the quality of an audit engagement: a 1 to 5 overall satisfaction rating, optional ratings per question and dimension, a recommendation answer and open comments. Child tables: Survey Response Item
- [Whistleblower Report](./whistleblower-report.md) - A Whistleblower Report records a confidential concern about fraud, misconduct or a policy breach: the category and severity, how it was received, the reporter's details if given, the concern itself, triage, the investigation log, . Child tables: Whistleblower Investigation Log
- [Environmental Audit](./environmental-audit.md) - An Environmental Audit records an environmental, ESG or sustainability review: its type, framework, scope, measured environmental quantities, a sustainability rating that is turned into an ESG score, the resulting compliance statu. Child tables: Compliance Checklist

## Security and privacy

- [Advanced Security Framework](./advanced-security-framework.md) - Holds the configuration and measured posture of one security programme: five JSON configuration layers (encryption, access control, threat detection, monitoring, compliance), a status, and a computed security score and threat leve
- [Data Privacy Framework](./data-privacy-framework.md) - Records an organisation's privacy programme: the applicable laws, GDPR and CCPA status, data inventory, consent settings, data subject rights, breach response plan and privacy event logs. Child tables: Privacy Law
- [Security Analytics Engine](./security-analytics-engine.md) - Configures a security analytics engine: data sources, detection settings, alert rules, notification channels and the logs the engine writes

## AI agents

- [Agent Configuration](./agent-configuration.md) - Defines how an audit agent (Financial, Risk or Compliance) runs: whether it is active, its JSON parameters, and resource and monitoring preferences
- [Agent Execution Log](./agent-execution-log.md) - One record for each task an audit agent ran: what was run, by whom, how long it took, the findings it raised and the full output or error. Child tables: Agent Test Evidence
- [Ollama Model](./ollama-model.md) - Master list of model tags that can be chosen in Mkaguzi Settings for AI finding review

## Platform, audit trail and settings

- [Mkaguzi Settings](./mkaguzi-settings.md) (single) - Mkaguzi Settings is the single configuration record for the whole app. Child tables: Mkaguzi Ollama Fallback
- [Audit Trail Entry](./audit-trail-entry.md) - An Audit Trail Entry is an immutable-by-convention log row that records that a business document was created, submitted or cancelled in ERPNext or HRMS
- [Audit Doctype Catalog](./audit-doctype-catalog.md) - The Audit Doctype Catalog lists the DocTypes that Mkaguzi knows how to audit, with an audit category, a risk level, the triggers, fields and rules to apply, and when the entry was last discovered. Child tables: Audit Field, Audit Rule, Audit Trigger
- [Audit Integrity Report](./audit-integrity-report.md) - An Audit Integrity Report records the result of a data, system, process or compliance integrity review for an audit period. Child tables: Audit Finding, Audit Finding Detail, Integrity Check Result
- [Module Sync Status](./module-sync-status.md) - A Module Sync Status record tracks the last synchronisation of one integration module: when it ran, how many records were processed or failed, the success rate, the next due time and a history of runs. Child tables: Sync History Entry
- [Period Type](./period-type.md) - Period Type is a small master list of period categories (for example Month, Quarter, Year) that a Data Period refers to
- [Data Period](./data-period.md) - A Data Period is a bounded date range, optionally tied to a fiscal year and a Period Type, that audit work and data analysis refer to

## Custom fields on stock DocTypes

- [Custom fields](./custom-fields.md) - Fields the app adds to stock Frappe and ERPNext DocTypes
