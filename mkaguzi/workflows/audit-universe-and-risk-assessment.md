---
title: Audit universe and risk assessment
order: 10
---

This page covers the two records that tell the audit function where the risk is: the [Audit Universe](../reference/audit-universe.md), a register of every entity you could audit with a risk rating for each, and the [Risk Assessment](../reference/risk-assessment.md), a periodic or continuous evaluation of risks with its own register, approval workflow and heatmap. The universe feeds the [annual audit plan](annual-audit-plan-and-calendar.md); the assessment feeds the heatmap, the dashboards and the appetite checks described in [Risk appetite and indicators](risk-appetite-and-indicators.md).

## Goal

By the end of this procedure you have:

- an Audit Universe record per auditable entity, with inherent, control environment and residual ratings, an audit frequency and a next scheduled audit date;
- an approved Risk Assessment for a fiscal year whose risk register is plotted on the Risk Heatmap;
- a clear picture of which ratings the system calculates for you, which scale each one uses, and which values you must enter yourself.

## Prerequisites

- You hold one of the roles in the table. See [Roles and permissions](../getting-started/roles-and-permissions.md) for the full matrix.

| Task | Roles that can do it |
|---|---|
| Create and edit Audit Universe records | Chief Audit Executive, Audit Manager, System Manager (the Chief Audit Executive can also delete) |
| Read Audit Universe records | Auditor, Audit Reviewer, Audit Committee Member |
| Create and edit Risk Assessments | Chief Audit Executive, Audit Manager, Risk Manager, Auditor, System Manager |
| Read Risk Assessments | Audit Committee Member |
| Move an assessment through the workflow | Risk Manager (Start Assessment, Submit for Review, Move to Continuous Monitoring) and Audit Manager (Reject, Finalize, Approve) |
| Open the Risk Heatmap page | Audit Manager, Chief Audit Executive, Risk Manager, Auditor, Audit Committee Member |

- A **Fiscal Year** record exists for the year you are assessing. The Risk Assessment form requires one.
- Optional but recommended: an approved [Risk Appetite Framework](risk-appetite-and-indicators.md). Without it, the **Exceeds Risk Appetite** flags always stay at 0.
- The approval workflow does not let the person who owns (created) the assessment perform its transitions, so a second user holding the required role must perform each step. To take an assessment all the way to Approved you need a second Risk Manager and a second Audit Manager, beyond the person who creates the record.

## Part 1: Build the audit universe

### 1. Open the register

Open the **Internal Audit** workspace, then in the sidebar choose **Plan** > **Audit Universe**. The same list is reachable from the **Audit Planning** workspace.

![Audit Universe list](../images/audit-universe-01-list.png)

### 2. Create an entity

Choose **Add Audit Universe**. Fill the header section.

| Field | Required | Notes |
|---|---|---|
| Series | No | Naming series `IIA-AU-.#####`; sets the record name. |
| Universe ID | No | Read-only. On save it becomes `<CODE>-<NNN>`: PROC (Process), FUNC (Function), DEPT (Department), LOC (Location), SYS (System), COMP (Compliance Area), otherwise GEN. `NNN` is the number of existing records of the same Entity Type plus one, padded to three digits. |
| Auditable Entity | Yes | The name of the process, function, department and so on. |
| Entity Type | Yes | Process, Function, Department, Location, System, Compliance Area. |
| Department | No | Link to Department. |
| Location | No | Head Office, Branch 1, Branch 2, Warehouse, All. |
| Description | No | Text editor. |
| Process Owner | No | Link to User. |
| Is Active | No | Default on. Only active records are scored by the candidate ranking, counted on the coverage number card, and refreshed by the nightly job. |

![Audit Universe form](../images/audit-universe-02-form.png)

### 3. Add risk factors and key controls

Open the **Risk Factors & Controls** tab.

In **Risk Factors**, add one row per risk that applies to the entity:

| Column | Required | Options or note |
|---|---|---|
| Risk Category | Yes | Financial, Operational, Compliance, Strategic, Reputational, Technology, Human Resources |
| Risk Description | Yes | Free text |
| Risk Impact | Yes | Low, Medium, High, Critical |
| Risk Likelihood | Yes | Low, Medium, High, Very High |
| Risk Weight (%) | Yes | Share of the entity's inherent score |
| Mitigation Status | No | Not Mitigated, Partially Mitigated, Fully Mitigated, Accepted. Stored for reference; it is not used in any calculation. |

In **Key Controls**, add one row per control:

| Column | Required | Options or note |
|---|---|---|
| Control ID | Yes | Your own identifier |
| Control Description | Yes | Free text |
| Control Type | Yes | Preventive, Detective, Corrective, Directive |
| Control Owner | No | Link to User |
| Control Frequency | No | Continuous, Daily, Weekly, Monthly, Quarterly, Annually, Ad-hoc |
| Control Effectiveness | Yes | Very Effective, Effective, Partially Effective, Ineffective |
| Last Tested Date, Next Test Date | No | Reference information only. |

### 4. Set the audit frequency

Open the **Audit Planning** tab and fill:

| Field | Notes |
|---|---|
| Audit Frequency | Quarterly, Semi-Annual, Annual, Bi-Annual, Tri-Annual, As Needed. Also the target interval used by the Audit Coverage by Risk Area and Risk Based Audit Candidates reports. |
| Last Audit Date | Date of the most recent audit. The nightly job also fills it from issued engagements (see Background behaviour). |
| Last Audit Reference | Link to Audit Engagement. |
| Last Audit Opinion | Satisfactory, Needs Improvement, Unsatisfactory. |
| Next Scheduled Audit | Read-only; calculated. |
| Mandatory Audit | Check box. Stored for reference. |
| Regulatory Reference | Free text. |

![Audit Planning tab](../images/audit-universe-05-tab-audit-planning.png)

### 5. Save, then save again

Choose **Save**. The system calculates the ratings on the **Risk Assessment** tab:

![Audit Universe Risk Assessment tab](../images/audit-universe-03-tab-risk-assessment.png)

Ratings on this record use the scale Low, Medium, High, Critical.

| Result | How it is calculated |
|---|---|
| Inherent Risk Score | For each Risk Factor row: impact (Low 1, Medium 2, High 3, Critical 4) multiplied by likelihood (Low 1, Medium 2, High 3, Very High 4). If the row has a weight above 0, the product is multiplied by weight/100; a row with weight 0 counts at its unweighted product. The rounded sum, capped at 20, is the score. |
| Inherent Risk Rating | 15 or more Critical, 10 or more High, 5 or more Medium, otherwise Low. |
| Control Effectiveness Score | Rounded average of the Key Controls (Very Effective 4, Effective 3, Partially Effective 2, Ineffective 1). |
| Control Environment Rating | Average of 3.5 or more Strong, 2.5 or more Adequate, otherwise Weak. With no controls you can set **Not Assessed** yourself. |
| Residual Risk Score | The larger of 1 and (Inherent Risk Score minus Control Effectiveness Score). Calculated only when both scores are present. |
| Residual Risk Rating | 15 or more Critical, 10 or more High, 5 or more Medium, otherwise Low. |
| Exceeds Risk Appetite | 1 when the approved [Risk Appetite Framework](../reference/risk-appetite-framework.md) tolerates a lower rating than the Residual Risk Rating (Critical is treated as Very High). Always 0 while the framework is not Approved. |
| Next Scheduled Audit | Last Audit Date plus 90 days (Quarterly), 180 (Semi-Annual), 365 (Annual), 730 (Bi-Annual) or 1095 (Tri-Annual). Not calculated for As Needed or when Last Audit Date is empty. |

Worked example, calculated from the rules above (not a sandbox result). Two risk factors: Financial, impact High, likelihood Very High, weight 60 (3 x 4 x 0.6 = 7.2) and Operational, impact Medium, likelihood Medium, weight 40 (2 x 2 x 0.4 = 1.6). The sum 8.8 rounds to an Inherent Risk Score of 9, rating Medium. Three key controls rated Effective, Very Effective and Effective average 3.33: Control Effectiveness Score 3, Control Environment Rating Adequate. Residual Risk Score is 9 minus 3 = 6, rating Medium.

**Notes.** The residual score, residual rating and **Exceeds Risk Appetite** are calculated from the inherent and control scores that were stored before the current save. When you first add risk factors and key controls, save once, then save again to bring the residual fields up to date.

### 6. Keep it current

Edit the factors, controls, frequency and last audit date whenever the assessment of the entity changes. Each time the Residual Risk Rating changes on an existing record:

- the timeline receives an Info comment `Risk Rating changed from <old> to <new>`;
- every Annual Audit Plan linked to this entity through its **Audit Universe** field is saved again so the plan recalculates.

## Part 2: Run a risk assessment

### 1. Create the assessment

Open **Internal Audit** > **Risk** > **Risk Assessment** and choose **Add Risk Assessment**. The **Risk and Compliance** workspace also lists it.

![Risk Assessment list](../images/risk-assessment-01-list.png)

| Field | Required | Notes |
|---|---|---|
| Series | No | `IIA-RSK-.YYYY.-.#####`. |
| Assessment ID | No | Read-only; `RA-<year>-<NNN>` on save. |
| Assessment Name | Yes | |
| Assessment Date | Yes | |
| Fiscal Year | Yes | Selects the year used for trend analysis and for filtering the Risk Heatmap. |
| Assessment Period | Yes | Annual, Mid-Year, Quarterly, Ad-hoc, Continuous. |
| Assessment Type | No | Default Traditional. Real-time, Predictive and Hybrid add the real-time score, trend and linked alerts (Predictive and Hybrid also add ML insights and a forecast). |
| Assessment Team | No | Table of team members. |
| Assessment Scope, Methodology | No | Text. |
| Status | No | Default Planning. Changed with the workflow buttons. |

![Risk Assessment form](../images/risk-assessment-02-form.png)

### 2. Fill the risk register

The **Risk Register** (on the **Analytics & Results** tab) is mandatory. Add one row per identified risk.

| Column | Required | Notes |
|---|---|---|
| Risk ID | Yes | Your identifier, for example R1. |
| Auditable Entity | No | Link to an Audit Universe record. The nightly job uses it (see Background behaviour). |
| Risk Title, Risk Description | Yes | |
| Risk Category | Yes | Strategic, Financial, Operational, Compliance, IT, Reputational, Legal. |
| Risk Subcategory, Threat Source, Vulnerability, Existing Controls | No | Descriptive text. |
| Likelihood Score | Yes | Whole number. The heatmap plots 1 to 5. |
| Impact Score | Yes | Whole number. The heatmap plots 1 to 5. |
| Likelihood Rationale, Impact Rationale | No | |
| Control Effectiveness | No | Strong, Adequate, Weak, None. |
| Risk Owner | No | Link to User. |
| Risk Response | No | Avoid, Mitigate, Transfer, Accept. |
| Action Plan, Target Risk Score | No | |
| Inherent Risk Score and Rating, Control Effectiveness Score, Residual Risk Score and Rating, Priority Rank | Read-only | Shown on the row; see the limit below. |

The **Action Plan** table on the same tab lists the actions you commit to, and **Top Risks** is a read-only summary.

### 3. Understand the overall rating

Ratings on the assessment use the scale Very Low, Low, Medium, High, Very High. On every save:

- **Overall Risk Score** is the rounded average of the register rows that have an Inherent Risk Score.
- **Overall Risk Rating** is Very High when any such row is rated Very High; otherwise High when any row is rated High or the average is 12 or more; otherwise Medium when the average is 8 or more; otherwise Low. Rows without an Inherent Risk Score are ignored.
- **Exceeds Risk Appetite** is set from the approved framework. When it is set, the form shows `Overall rating {0} exceeds the approved risk appetite ({1}). Escalate per the Framework.` with the rating and the framework's Overall Appetite Level.

**Notes.** The score and rating fields on a register row are read-only. Create or update the assessment through `mkaguzi.api.risk.create_risk_assessment` and `mkaguzi.api.risk.update_risk_assessment` (see the [API reference](../developer/api-reference.md)) to have **Overall Risk Score** and **Overall Risk Rating** filled; an assessment entered only in the form leaves them empty, and the appetite check then has nothing to compare. The Risk Heatmap and the register's likelihood and impact scores do not depend on those fields.

### 4. Optional: real-time features

For Assessment Type Real-time, Predictive or Hybrid:

- the **Risk Indicators** tab links [Risk Indicators](risk-appetite-and-indicators.md) to the assessment; the **Anomaly Detection** tab lists up to 10 of the most recent Open or Investigating [Anomaly Alerts](continuous-monitoring.md) detected in the last 30 days (rows you add by hand are replaced on save); the **Monitoring** tab holds Automated Triggers.
- **Real-time Risk Score** = round(Overall Risk Score x 0.4 + indicator score x 0.4 + anomaly score x 0.2). The anomaly score adds Low 5, Medium 10, High 20, Critical 25 for each linked Open or Investigating alert, capped at 25.
- **Risk Trend Direction** is taken from the last six Approved assessments of the same fiscal year: a least-squares slope above 0.5 is Deteriorating, below -0.5 Improving, otherwise Stable; fewer than three scores gives Unknown.
- **ML Insights** and **Risk Forecasting** (Predictive and Hybrid only) are rebuilt on save when there is enough history: distribution analysis needs 5 register scores, outlier detection 4, and the six-step, 30-day forecast 3 historical scores.

**Notes.** The indicator part of the real-time score reads an `upper_threshold` value, which a Risk Indicator does not store (it stores `threshold_value`); each linked indicator therefore contributes 0 to the score. The **Weight** on an indicator link is reference information.

## Part 3: Move the assessment through the workflow

The **Risk Assessment Approval** workflow uses the **Status** field. The assessment is not a submittable document, so every state has document status Draft. Workflow emails are on.

| State | Who can edit the form |
|---|---|
| Planning | Risk Manager |
| In Progress | Risk Manager |
| Review | Audit Manager |
| Finalized | Audit Manager |
| Approved | Audit Manager |
| Continuous Monitoring | Risk Manager |

| From | Button | To | Role that can click it |
|---|---|---|---|
| Planning | Start Assessment | In Progress | Risk Manager |
| In Progress | Submit for Review | Review | Risk Manager |
| Review | Reject | In Progress | Audit Manager |
| Review | Finalize | Finalized | Audit Manager |
| Finalized | Approve | Approved | Audit Manager |
| Approved | Move to Continuous Monitoring | Continuous Monitoring | Risk Manager |

1. As a Risk Manager, open the assessment in Planning and click **Actions** > **Start Assessment**. Enter the register and action plan while it is In Progress.
2. Click **Actions** > **Submit for Review**. The form is now editable by Audit Managers.
3. As an Audit Manager other than the person who created the assessment, review it. Click **Reject** to send it back to In Progress (Rejected is not a status value), or **Finalize**.
4. In Finalized, fill **Approved By** (the Audit Manager can edit the form in this state), then click **Approve**. When **Approval Date** is blank it is set to today.
5. A Risk Manager can then click **Move to Continuous Monitoring**. In that state the form is editable by the Risk Manager again.

No transition has a condition, and self-approval is off for every transition: the user who owns the record is not offered the buttons and another user with the role must perform them. The workflow does not fill **Approved By** for you.

Every status change adds a timeline comment `Status changed from <old> to <new>`.

## Part 4: Read the heatmap

Open the **Risk Heatmap** page (search for **Risk Heatmap** in the awesomebar, or open `/app/risk-heatmap`). Optionally set the **Fiscal Year** control to limit the grid to one year. The page plots every register row of every Risk Assessment that is not cancelled, regardless of workflow status, by Likelihood Score and Impact Score. See [Risk Heatmap](../reports/risk-heatmap.md) for the layout, colours and calculation.

![Risk Heatmap page](../images/risk-heatmap-01-page.png)

The **Risk and Compliance** workspace also shows the donut chart **Risk by Rating**, which counts assessments by Overall Risk Rating for the last year.

![Risk and Compliance workspace](../images/workspaces-and-navigation-05-risk-and-compliance.png)

## From the universe to the audit plan

1. Run [Risk Based Audit Candidates](../reports/risk-based-audit-candidates.md). It ranks active universe records by a composite of inherent risk, control-adjusted residual risk, recent High and Critical anomaly alerts and the time since the last audit.
2. Choose a **Fiscal Year** and click **Suggest Annual Plan Items** to list the highest-scoring entities not already on an Annual Audit Plan Item for that year (Audit Manager and Chief Audit Executive only).
3. Build the plan in [Annual audit plan and calendar](annual-audit-plan-and-calendar.md).

The [Audit Coverage by Risk Area](../reports/audit-coverage-by-risk-area.md) report shows how much of each risk area has been audited within its target interval.

![Risk Based Audit Candidates report](../images/risk-based-audit-candidates-01-report.png)

## Background behaviour

- **Nightly refresh at 02:00.** For every active Audit Universe record the system updates, without running validation: Last Audit Date (the latest actual completion date of Audit Engagements for the entity with status Issued, Finalized or Submitted, when one exists); Next Scheduled Audit (Last Audit Date plus 3, 6, 12, 24 or 36 calendar months for Quarterly to Tri-Annual; none for As Needed); Control Environment Rating (from the organisation-wide count of High and Critical Anomaly Alerts not marked false positive in the last 12 months: none Strong, 1 to 5 Adequate, more than 5 Weak); and Inherent Risk Rating (the highest inherent rating among register rows whose Auditable Entity is this record; unchanged when there are none). The job does not recalculate the residual score, residual rating or appetite flag; those update at the next normal save.
- **Overwrites.** The nightly job replaces Control Environment Rating and Inherent Risk Rating with the values above, so a rating derived on save from Key Controls or Risk Factors can change overnight. See [Scheduled jobs](../administration/scheduled-jobs.md).
- **Status log.** Changes to Status on a Risk Assessment, and to Residual Risk Rating on an Audit Universe, are written to the timeline as Info comments.
- **Risk Agent.** The Risk Agent can insert Real-time assessments named `<module> Risk Assessment <date>` with Assessment Period Continuous. See [Agents and Ollama](agents-and-ollama.md).
- **Risk Coverage Percentage** number card: the percentage of active Audit Universe records whose Last Audit Date is within the last 24 months, to two decimals (0 when there are no active records). See [Number cards and charts](../administration/number-cards-and-charts.md).

## How to verify

1. Open the saved Audit Universe record: **Inherent Risk Rating**, **Control Environment Rating**, **Residual Risk Rating** and **Next Scheduled Audit** are filled after the second save.
2. Add a row to the register of an assessment with **Likelihood Score** 4 and **Impact Score** 5, save, and open the Risk Heatmap: the risk appears in the cell for Likely and Catastrophic, and the header line counts one more risk plotted.
3. Run Risk Based Audit Candidates: the new entity appears when its composite score is at or above the report's **Minimum Composite Score** filter (default 2.0).
4. Walk an assessment through the workflow: the timeline shows one `Status changed from ... to ...` comment per step.

## Common errors

| Message or symptom | Cause and fix |
|---|---|
| `Total risk factor weights cannot exceed 100%` | The **Risk Weight (%)** values on the Risk Factors rows add up to more than 100. Reduce them. |
| Residual rating or **Exceeds Risk Appetite** is empty after the first save | The residual values use the scores stored before the save. Save again. |
| `Approved By is required when status is Approved` | You clicked **Approve** without filling **Approved By**. Fill it while the assessment is Finalized, then approve. |
| The workflow buttons are missing | You own the record (self-approval is off), you do not hold the role for the current state, or the state belongs to the other role. Ask another user with the role. |
| Overall Risk Score and Overall Risk Rating stay empty | Register row scores are not calculated by the form; see the limit in Part 2 step 3. |
| A register row is missing from the heatmap | Its Likelihood Score or Impact Score is blank or outside 1 to 5. Such rows are counted as skipped. |
| `Exceeds Risk Appetite` never turns on | The [Risk Appetite Framework](risk-appetite-and-indicators.md) must have Status **Approved**; Draft, Under Review and Archived never flag a rating. |

## Related pages

- [Audit Universe](../reference/audit-universe.md), including the Risk Factor and Key Control tables
- [Risk Assessment](../reference/risk-assessment.md), including the risk register table
- [Risk appetite and indicators](risk-appetite-and-indicators.md)
- [Continuous monitoring](continuous-monitoring.md)
- [Annual audit plan and calendar](annual-audit-plan-and-calendar.md)
- [Risk Heatmap](../reports/risk-heatmap.md), [Risk Based Audit Candidates](../reports/risk-based-audit-candidates.md), [Audit Coverage by Risk Area](../reports/audit-coverage-by-risk-area.md)
