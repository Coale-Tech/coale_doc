---
title: First-run setup
order: 30
---

This page takes a freshly installed site to a working internal audit function: the eight onboarding steps in order, the roles to assign, and the first audit charter, audit universe entity, annual audit plan and audit engagement. Do the steps in this order, because each record needs the one before it.

## Prerequisites

- Mkaguzi is [installed](installation.md) and `bench migrate` has finished.
- You are logged in as a System Manager.
- The people who will use the app exist as ERPNext users.

## The onboarding steps

The app ships a Module Onboarding named **Internal Audit Setup** (title: Set up your Internal Audit function) for the roles Audit Manager, Chief Audit Executive and System Manager. It has eight steps:

| # | Step | What it does | Target | Mandatory |
|---|------|--------------|--------|-----------|
| 1 | Create Audit Charter | Create entry | Audit Charter | Yes |
| 2 | Define Audit Universe | Create entry | Audit Universe | Yes |
| 3 | Set Up Annual Audit Plan | Create entry | Annual Audit Plan | Yes |
| 4 | Configure Audit Roles & Teams | Show form tour | Role list (`/desk/role`) | Yes |
| 5 | Set Up Finding Templates | Go to page | Finding Template list | No |
| 6 | Configure Compliance Frameworks | Go to page | Compliance Requirement list | No |
| 7 | Create First Audit Engagement | Create entry | Audit Engagement | Yes |
| 8 | Review Workspace & Dashboards | Go to page | Internal Audit workspace (`/desk/internal-audit`) | No |

When all mandatory steps are complete the success message is: `Internal Audit function configured. You are ready to plan and execute audits aligned with IIA International Standards.`

**Notes.** The six workspaces have no onboarding block, so the step list is not shown on the Internal Audit workspace. Follow the steps below; each one opens its target directly.

## Step 1: Create the Audit Charter

The charter gives the function its authority and is the first document an auditor or the Audit Committee will ask for.

1. Open **Audit Charter** from the Internal Audit workspace (Audit Planning card or sidebar **Plan > Audit Charter**) and click **Add Audit Charter**.
2. Fill the required fields: **Effective Date** (tab **Details**), **Purpose Statement**, **Authority Definition**, **Responsibility Definition** and **Reporting Structure** (tab **Charter Content**), and **Chief Audit Executive** (tab **Key Personnel**). **Version** defaults to `1.0` and **Status** to Draft.
3. Save. When the Audit Committee has approved the charter, set **Approval Status** to Approved and save again. **Status** becomes Active and **Approval Date** is set to today if empty.

![Audit Charter form, Details tab, showing an Active approved charter](../images/audit-charter-02-form.png)

If another charter is already Active, a warning says that the previous charter will be marked as Superseded, and its **Status** is changed to Superseded.

## Step 2: Define the Audit Universe

1. Open **Audit Universe** and click **Add Audit Universe**.
2. Enter **Auditable Entity** and **Entity Type** (Process, Function, Department, Location, System or Compliance Area), both required.
3. Add risk factors and key controls on the tab **Risk Factors & Controls**; the calculated inherent and residual ratings appear on the tab **Risk Assessment**. Set **Audit Frequency** on the tab **Audit Planning**.
4. Save. Repeat for each entity you may audit.

![Audit Universe form, Details tab, for the entity Procure-to-Pay](../images/audit-universe-02-form.png)

Risk factor weights must not add up to more than 100: `Total risk factor weights cannot exceed 100%`. The scoring rules are on [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md).

## Step 3: Set up the Annual Audit Plan

1. Open **Annual Audit Plan** and click **Add Annual Audit Plan**.
2. Fill **Plan Year**, **Plan Period** (Annual, Semi-Annual or Quarterly; default Annual), **Prepared By** and **Prepared Date**.
3. On the tab **Planned Audits** add one row per audit: **Audit Universe**, **Audit Type**, **Priority**, **Planned Start Date**, **Planned End Date**, **Planned Days** and **Lead Auditor** (all required). Dates must fall inside the plan year and the same universe entity cannot appear twice.
4. In **Resource Allocation** (tab **Resources & Budget**) add the auditors and their **Available Days**. The form shows **Utilization Percentage**, and an orange warning appears when planned days exceed available days.
5. Save. Set **Status** to Submitted for Approval, then, after approval, to Approved with **Approved By** filled.

A plan whose **Plan Year** is in the past cannot be saved (`Plan year cannot be in the past`). Details are on [Annual audit plan and calendar](../workflows/annual-audit-plan-and-calendar.md).

![Annual Audit Plan form, Details tab, in Draft status](../images/annual-audit-plan-02-form.png)

## Step 4: Assign the audit roles

The install creates nine roles. Assign them to users in the **Roles** table of the **User** form. A suggested split:

| Role | Assign to | Why |
|------|-----------|-----|
| Chief Audit Executive | The head of internal audit | Full access to the audit DocTypes, including delete and submit |
| Audit Manager | Engagement managers | Prepares plans, advances engagements, approves corrective actions and reports |
| Auditor | Audit staff | Fieldwork, time logs, working papers, findings |
| Audit Reviewer | Reviewers of working papers | Marks working papers Review Complete or requests revision |
| Quality Reviewer | Quality assurance staff | The engagement's Quality Review step; read and write access to Audit Trail Entry |
| Risk Manager | Risk function | Risk assessments, indicators, alerts, monitoring rules |
| Compliance Officer | Compliance function | Compliance requirements, checklists and checks, whistleblower reports |
| Audit Committee Member | Committee members | Read access to plans, reports and briefings |
| Management | Process owners who respond to findings | Moves findings and corrective actions through management steps |

Several workflow transitions are tied to these roles. For example only a user with Audit Manager can use **Start Fieldwork**, and only Quality Reviewer can use **Finalize** on an engagement. The full matrix is on [Roles and permissions](roles-and-permissions.md).

**Notes.** Several DocTypes, reports and one notification name a role called `Internal Auditor`, and Mkaguzi Settings can be edited by the role `Audit Administrator`. Create these two roles under **Role** and assign them to users so that the permissions, reports and notification that name them apply.

## Step 5: Review the Finding Templates

The install creates 40 Finding Templates. Open **Finding Template** to read them, and add or edit templates for your own control language. Auditors pick a template on an Audit Finding or in the AI Draft dialog to pre-fill condition, criteria, cause, consequence and recommendation.

## Step 6: Review the Compliance Requirements

Open **Compliance Requirement**. Ten requirements are seeded (ISO 19011, ISO 27001, ISO 31000, SOX, GDPR, COSO ERM, COSO Internal Control, PCI-DSS, NIST Cybersecurity Framework and the IIA International Professional Practices Framework). Deactivate those you do not use and add the laws and standards that apply to you. See [Compliance management](../workflows/compliance-management.md).

## Step 7: Create the first Audit Engagement

You can create it by hand or from an approved plan.

**From the plan.** Open the approved Annual Audit Plan and choose **Actions > Create Engagements**. One draft engagement with **Status** Planning is created per planned audit and the lead auditor is emailed. Rows whose lead auditor is empty are skipped and listed in the message; rows that already have an engagement are skipped, so the action can be repeated.

**By hand.** Open **Audit Engagement** and click **Add Audit Engagement**. Required fields: **Engagement Title**, **Audit Type**, **Status** (default Planning), **Audit Universe**, **Audit Objectives**, **Audit Scope**, **Audit Approach**, **Period Start**, **Period End**, **Lead Auditor** and at least one **Audit Team** row (**Team Member** and **Role**).

Complete the objectives, scope, team and budgeted hours, then follow [Engagement lifecycle](../workflows/engagement-lifecycle.md).

## Step 8: Review the workspace and dashboards

Open the **Internal Audit** workspace. The number cards, Quick Access shortcuts and link cards give a view of engagements, findings and compliance. See [Workspaces and navigation](workspaces-and-navigation.md).

![Internal Audit workspace](../images/workspaces-and-navigation-01-internal-audit.png)

## Settings to review before you start

- **Mkaguzi Settings** > **General**: set **Default Company** if you have more than one company. Agents use it.
- **Mkaguzi Settings** > **AI Review**: leave **Enable AI Review** off until you have an Ollama Cloud key or a local Ollama server.
- **Mkaguzi Settings** > **Notifications & Audit Trail**: enter the recipient lists.
- Confirm outgoing email and the scheduler. See [Installation](installation.md).

Every field is explained on [Mkaguzi Settings](mkaguzi-settings.md).

## Verify

- The charter shows **Status** Active in the Audit Charter list.
- The Audit Universe list shows your entities with ratings.
- The plan shows **Status** Approved and, after **Create Engagements**, the engagement list shows records with status Planning.
- The Open Findings and Total Audit Engagements cards on the Internal Audit workspace count your records.

## Common errors

| Message | Cause and fix |
|---------|---------------|
| `Version must be in format X.Y (e.g., 1.0, 2.0)` | The charter Version has the wrong format. Enter two whole numbers separated by a dot |
| `Total risk factor weights cannot exceed 100%` | Reduce the weights on the Audit Universe risk factors |
| `Plan year cannot be in the past` | The plan year is earlier than the current year. Create a plan for the current year |
| `Prepared By is required before submitting for approval` | Fill **Prepared By** before setting Status to Submitted for Approval |
| `Approved By is required when status is Approved` | Fill **Approved By** before setting Status to Approved |
| `Engagements can only be created from an Approved plan` | Set the plan Status to Approved first |
| `This plan has no planned audits to create engagements from` | Add rows to **Planned Audits** |

## Related pages

- [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md)
- [Annual audit plan and calendar](../workflows/annual-audit-plan-and-calendar.md)
- [Engagement lifecycle](../workflows/engagement-lifecycle.md)
- [Roles and permissions](roles-and-permissions.md)
