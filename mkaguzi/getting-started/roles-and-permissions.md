---
title: Roles and permissions
order: 50
---

Mkaguzi uses standard Frappe role permissions plus six document workflows whose transitions are tied to roles. This page lists the roles the install creates, what each can do on the main DocTypes, which workflow action each role performs, and the buttons that depend on a role.

## Roles created by the install

The install creates nine roles. Assign them in the **Roles** table of the **User** form.

| Role | Typical user | Summary of access |
|------|--------------|-------------------|
| Chief Audit Executive | Head of internal audit | Read, write, create and delete on nearly every audit, finding, risk and compliance DocType; also submit on engagements, findings, corrective actions, reports and briefings |
| Audit Manager | Engagement and function managers | Create and edit plans, programs, engagements, findings and reports; submit; runs the Start Fieldwork, Send to Quality Review, Issue Report and approval transitions |
| Auditor | Audit staff | Creates and edits engagements, working papers, findings, corrective actions and time logs; reads plans and universe |
| Audit Reviewer | Reviewer of working papers | Read access across the audit DocTypes; applies Request Revision and Mark Review Complete to working papers |
| Quality Reviewer | Quality assurance | Reads engagements, edits Working Paper, Audit Report and Audit Trail Entry; applies Finalize on engagements |
| Risk Manager | Risk function | Create and edit Risk Assessment, Risk Indicator and Anomaly Alert; full rights on Continuous Monitoring Rule |
| Compliance Officer | Compliance function | Create and edit Compliance Requirement; edit Compliance Check and Whistleblower Report; full rights on Continuous Monitoring Rule |
| Audit Committee Member | Committee member | Read access to plans, reports, briefings and most audit records; Audit Committee Meeting can also be edited and submitted |
| Management | Process owner who responds to findings | Reads findings, corrective actions and follow-up trackers; applies the management transitions of the finding and corrective action workflows |

System Manager (a standard Frappe role) has full access to all Mkaguzi DocTypes and is the only role that can open [Mkaguzi Settings](mkaguzi-settings.md) in a default installation.

### Roles named in permissions but not created

The following role names appear in DocType permissions, report role lists or notifications, but the install does not create them: `Internal Auditor`, `Audit Administrator`, `Compliance Manager`, `Security Manager`, `Data Protection Officer`, `Privacy Auditor`, `Security Analyst` and `SOC Analyst`. A permission that names a role nobody holds applies to nobody. To use one, create the role under **Role** and assign it to users.

| Role not created | Where it is used |
|------------------|------------------|
| Internal Auditor | Full rights on Board Report, Report Template, Management Dashboard and Agent Execution Log; read on Agent Configuration; role list of several reports; recipient of the notification `Mkaguzi - Anomaly Alert High Severity` |
| Audit Administrator | Read and write on Mkaguzi Settings |
| Security Manager, Security Analyst, SOC Analyst | Read and write or read access on Advanced Security Framework and Security Analytics Engine |
| Data Protection Officer, Privacy Auditor | Read and write or read access on Data Privacy Framework |

## Permissions on the main DocTypes

Legend: R read, W write, C create, D delete, S submit. A star means the user sees and edits only the documents they own, as in Audit Time Log. A dash means no access. Submittable DocTypes also use cancel and amend, which are not shown; they follow the submit right except where a workflow ends in the submitted state.

| DocType | System Manager | Chief Audit Executive | Audit Manager | Auditor | Audit Reviewer | Quality Reviewer | Audit Committee Member | Compliance Officer | Risk Manager | Management |
|---|---|---|---|---|---|---|---|---|---|---|
| [Audit Charter](../reference/audit-charter.md) | RWCD | RWCD | RWC | R | R | – | R | – | – | – |
| [Audit Universe](../reference/audit-universe.md) | RWCD | RWCD | RWC | R | R | – | R | – | – | – |
| [Annual Audit Plan](../reference/annual-audit-plan.md) | RWCD | RWCD | RWC | R | R | – | R | – | – | – |
| [Audit Engagement](../reference/audit-engagement.md) (submittable) | RWCDS | RWCDS | RWCS | RWC | R | RW | R | – | – | – |
| [Audit Program](../reference/audit-program.md) | RWCD | RWCD | RWC | R | R | – | R | – | – | – |
| [Working Paper](../reference/working-paper.md) | RWCD | RWCD | RWC | RWC | R | RW | R | – | – | – |
| [Audit Time Log](../reference/audit-time-log.md) | RWCD | RWCD | RWCD | R*W*C* | – | R | – | – | – | – |
| [Audit Finding](../reference/audit-finding.md) (submittable) | RWCDS | RWCDS | RWCS | RWCS | R | – | R | – | – | R |
| [Corrective Action Plan](../reference/corrective-action-plan.md) (submittable) | RWCDS | RWCDS | RWCS | RWCS | R | – | R | – | – | R |
| [Follow-up Tracker](../reference/follow-up-tracker.md) | RWCD | RWCD | RWC | RWC | R | – | R | – | – | R |
| [Audit Report](../reference/audit-report.md) (submittable) | RWCDS | RWCDS | RWCS | RWC | R | RW | R | – | – | – |
| [Risk Assessment](../reference/risk-assessment.md) | RWCD | RWCD | RWC | RWC | – | – | R | – | RWC | – |
| [Risk Indicator](../reference/risk-indicator.md) | RWCD | RWCD | RWC | RWC | – | – | R | – | RWC | – |
| [Anomaly Alert](../reference/anomaly-alert.md) | RWCD | RWCD | RWC | RWC | – | – | R | – | RWC | – |
| [Compliance Requirement](../reference/compliance-requirement.md) | RWCD | RWCD | RWC | R | – | – | R | RWC | – | – |
| [Compliance Check](../reference/compliance-check.md) (submittable) | RWCDS | – | RWCS | R | – | – | – | RW | – | – |
| [Whistleblower Report](../reference/whistleblower-report.md) | RWCD | RWCD | RWC | – | – | R | – | RW | – | – |
| [Audit Committee Briefing](../reference/audit-committee-briefing.md) (submittable) | RWCDS | RWCDS | RWCS | – | R | – | R | – | – | – |
| [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) | RWCD | RWCD | RWCD | R | – | – | – | RWCD | RWCD | – |
| [Audit Trail Entry](../reference/audit-trail-entry.md) | RWCD | – | RW | R | – | RWC | – | – | – | – |
| [Mkaguzi Settings](../reference/mkaguzi-settings.md) (single) | RWCD | – | – | – | – | – | – | – | – | – |

Other DocTypes follow the same pattern: Chief Audit Executive and System Manager have full rights, Audit Manager creates and edits, Auditor reads or edits, Audit Committee Member reads. The exact rights of any DocType are on its reference page. Audit Trail Entry deletion is restricted further: a user without System Manager who tries to delete an entry gets `Only System Manager can delete Audit Trail Entries`.

Guests (not logged in) have no desk access. The Whistleblower Report and Stakeholder Survey web forms accept submissions from guests; see [Web forms and print formats](../administration/web-forms-and-print-formats.md).

## Workflow transitions by role

Six workflows are active. In each, the role in the table is the one allowed to apply the action; none of the workflows allows self-approval. Workflow buttons appear in the **Actions** menu of the form.

### Audit Engagement Approval (field Status)

| From | Action | Role | To |
|------|--------|------|----|
| Planning | Start Fieldwork | Audit Manager | Fieldwork |
| Fieldwork | Complete Fieldwork | Auditor | Reporting |
| Reporting | Submit for Review | Auditor | Management Review |
| Management Review | Send to Quality Review | Audit Manager | Quality Review |
| Quality Review | Finalize | Quality Reviewer | Finalized |
| Finalized | Issue Report | Audit Manager | Issued (submitted) |
| Planning, Fieldwork | Put on Hold | Audit Manager | On Hold |
| On Hold | Resume | Audit Manager | Planning |
| Planning | Cancel | Audit Manager | Cancelled |

> **Unverified:** the engagement controller also checks the permission type `approve` on Audit Engagement when Status moves from Quality Review to Finalized, and no role in the shipped DocType permissions is granted that type. Confirm on your site (Role Permissions Manager) which role holds it before you rely on the Finalize action. See [Engagement lifecycle](../workflows/engagement-lifecycle.md).

### Audit Report Approval (field Report Status)

| From | Action | Role | To |
|------|--------|------|----|
| Draft | Submit for Review | Auditor | Under Review |
| Under Review | Finalize | Audit Manager | Finalized |
| Under Review | Reject | Audit Manager | Draft |
| Finalized | Issue | Audit Manager | Issued (submitted) |

### Working Paper Sign-off (field Review Status)

| From | Action | Role | To |
|------|--------|------|----|
| Not Reviewed | Submit for Review | Auditor | Under Review |
| Revision Required | Resubmit for Review | Auditor | Under Review |
| Under Review | Request Revision | Audit Reviewer | Revision Required |
| Under Review | Mark Review Complete | Audit Reviewer | Review Complete |
| Review Complete | Reopen for Revision | Audit Manager | Revision Required |

### Audit Finding Closure (field Finding Status)

| From | Action | Role | To |
|------|--------|------|----|
| Open | Assign Action | Auditor | Action in Progress |
| Action in Progress | Submit for Verification | Management | Pending Verification |
| Pending Verification | Verify and Close | Audit Manager | Closed (submitted) |
| Pending Verification | Return for Rework | Audit Manager | Action in Progress |
| Open | Accept as Risk | Audit Manager | Accepted as Risk (submitted) |
| Action in Progress | Management Override | Audit Manager | Management Override (submitted) |

### Corrective Action Workflow (field Status)

| From | Action | Role | To |
|------|--------|------|----|
| Draft | Approve | Audit Manager | Approved |
| Draft | Cancel | Audit Manager | Cancelled |
| Approved | Start | Management | In Progress |
| In Progress | Put on Hold | Audit Manager | On Hold |
| On Hold | Resume | Audit Manager | In Progress |
| In Progress | Mark Complete | Audit Manager | Completed (submitted) |
| In Progress | Cancel | Audit Manager | Cancelled |

### Risk Assessment Approval (field Status)

| From | Action | Role | To |
|------|--------|------|----|
| Planning | Start Assessment | Risk Manager | In Progress |
| In Progress | Submit for Review | Risk Manager | Review |
| Review | Reject | Audit Manager | In Progress |
| Review | Finalize | Audit Manager | Finalized |
| Finalized | Approve | Audit Manager | Approved |
| Approved | Move to Continuous Monitoring | Risk Manager | Continuous Monitoring |

## Role-gated buttons and actions

| Button or action | Where | Who |
|------------------|-------|-----|
| **Run This Agent Now**, **Run All Agents Now** | [Agent Configuration](../reference/agent-configuration.md), saved record | Users with Audit Manager or System Manager. The server also requires create permission on Agent Execution Log |
| **Suggest Annual Plan Items** | [Risk Based Audit Candidates](../reports/risk-based-audit-candidates.md) report | Shown only to Audit Manager or Chief Audit Executive |
| **Re-run AI Review** | [Audit Finding](../reference/audit-finding.md) | Users with write permission on Audit Finding |
| **Test AI Connection** | [Mkaguzi Settings](mkaguzi-settings.md) | Users with read permission on Mkaguzi Settings |
| **Create Engagements** | [Annual Audit Plan](../reference/annual-audit-plan.md), status Approved | Users with write permission on the plan |

Report access is set per report; see [Reports](../reports/README.md). A report appears in the sidebar and workspace only for users who hold one of its roles.

## Grant access to a new user

1. Open **User**, select the user and open the **Roles** table.
2. Add the roles that match the work: for example Auditor for audit staff, Audit Manager for engagement managers.
3. Save. The user sees the Internal Audit workspace and the DocTypes their roles can read.

Role changes take effect at the user's next login or page reload.

## Common errors

| Message | Cause and fix |
|---------|---------------|
| `You don't have permission to finalize this audit engagement` | The user lacks the `approve` permission on Audit Engagement while moving from Quality Review to Finalized. See the note above |
| `You don't have permission to cancel this audit engagement` | The user lacks cancel permission on Audit Engagement |
| `You don't have permission to place this engagement on hold` | The user lacks write permission on Audit Engagement |
| `Only System Manager can delete Audit Trail Entries` | Deletion of audit trail entries is limited to System Manager |

## Related pages

- [First-run setup](first-run-setup.md)
- [Engagement lifecycle](../workflows/engagement-lifecycle.md)
- [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)
- [Audit trail and integrity](../workflows/audit-trail-and-integrity.md)
