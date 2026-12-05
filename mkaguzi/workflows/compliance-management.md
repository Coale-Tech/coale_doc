---
title: Compliance management
order: 10
---

This page describes how Mkaguzi tracks obligations you must meet and evidence that you met them. You define each obligation once as a [Compliance Requirement](../reference/compliance-requirement.md), plan a period with a [Compliance Checklist](../reference/compliance-checklist.md), test individual obligations with a [Compliance Check](../reference/compliance-check.md), group obligations by regulation in a [Regulatory Framework Manager](../reference/regulatory-framework-manager.md) record, and track statutory tax filings in a [Tax Compliance Tracker](../reference/tax-compliance-tracker.md). The [Regulatory Body](../reference/regulatory-body.md), [Period Type](../reference/period-type.md) and [Data Period](../reference/data-period.md) records are small masters that these documents link to.

## Goal

By the end of this procedure you have:

- a register of active compliance requirements, each with a regulatory body, category, frequency, due-date rule, owner and penalties;
- a checklist for a month, quarter or year that lists those requirements with due dates, status, filing references and automatic overdue and due-soon alerts;
- compliance checks that record whether each obligation was met, with findings, evidence and a remediation plan;
- a tax tracker for a reporting period with a weighted compliance score;
- a framework record that scores your implementation of a regulation or standard and can alert named people when the score drops;
- the number cards, chart and report that summarise the result.

## Prerequisites

| Task | Roles that can do it |
|---|---|
| Create and edit Compliance Requirement, Compliance Checklist, Tax Compliance Tracker, Regulatory Framework Manager | Chief Audit Executive, System Manager (both can also delete); Compliance Officer and Audit Manager (create and edit) |
| Read those four DocTypes | Auditor; Audit Committee Member (read and print) |
| Create, edit and submit a Compliance Check | System Manager (read, write, create, delete, submit); Audit Manager (read, write, create, submit) |
| Edit a Compliance Check without submitting it | Compliance Officer (read and write only) |
| Read a Compliance Check | Auditor |
| Create and edit Regulatory Body and Period Type | System Manager (full); Audit Manager (create and edit); Auditor reads |
| Create, edit and submit a Data Period | System Manager (read, write, create, delete, submit); Audit Manager (read, write, create); Auditor reads |

- No role holds **Cancel** on Compliance Check. A submitted check is final, so record the result before you submit. See [Roles and permissions](../getting-started/roles-and-permissions.md) for the full matrix.
- A **Fiscal Year** record exists if you want to tag checklists or periods with a year.
- At least one **Agent Configuration** record exists. The **Verified By (Agent)** field on a Compliance Check is required and links to it. See [Agents and Ollama](agents-and-ollama.md).

None of these DocTypes has a Frappe workflow. **Status** fields are ordinary selects that you change by hand, and the system does not enforce an order between values.

## Where to find the records

Open the **Internal Audit** workspace. The sidebar group **Compliance** lists **Compliance Requirement**, **Compliance Checklist**, **Tax Compliance Tracker**, **Regulatory Framework Manager**, **Data Privacy Framework** and **Compliance Check**. The **Risk and Compliance** workspace has shortcuts to Compliance Requirement and Compliance Checklist and shows the compliance number cards and chart. **Regulatory Body**, **Period Type** and **Data Period** are not in the sidebar: type their names in the search bar, or open `/desk/regulatory-body`, `/desk/period-type` and `/desk/data-period`.

![Risk and Compliance workspace with compliance shortcuts, number cards and charts](../images/workspaces-and-navigation-05-risk-and-compliance.png)

## Part 1: Set up masters

### 1. Add regulatory bodies

Open **Regulatory Body** > **Add Regulatory Body**. Fill **Body Name** (required; it becomes the record name and must be unique), **Website** and **Description**, then save.

Regulatory Body is used by one field only: **Regulatory Body** on the Regulatory Framework Manager. A Compliance Requirement does not use this master. Its **Regulatory Body** field is a fixed list (ISO, SOX, GDPR, PCI-DSS, COSO, NIST, IIA Standards, Other). Add a body to the master when a framework you manage is issued by a body that is not in that list.

### 2. Create period types and data periods

A Data Period is a named date range, for example one month or one quarter. The Tax Compliance Tracker requires one, and the Compliance Checklist can link to one.

1. Open **Period Type** > **Add Period Type**. Enter **Period Type Name** (required, for example `Month`, `Quarter`, `Year`) and an optional **Description**. Save.
2. Open **Data Period** > **Add Data Period**. Fill **Period Name** (required), **Start Date** and **End Date** (both required), and optionally **Fiscal Year**, **Period Type** and **Description**. If you leave **Period Name** empty the form fills it from the Start Date.
3. Save, then **Submit**. Submitting sets **Is Active**.

Rules the system applies on save:

- The end date cannot be earlier than the start date (`End Date must be after Start Date`).
- Two periods in the same Fiscal Year cannot overlap (`This period overlaps with existing period <name>`). Cancelled periods are ignored by this check. The check only runs when a Fiscal Year is set.

**Notes.** A submitted period shows **Close Period** and **Reopen Period** buttons under **Actions**; the period stays as submitted when you use them. **Is Closed** is a reference flag that no checklist, tracker or report depends on.

## Part 2: Define the obligations

### 3. Create a compliance requirement

Open **Compliance** > **Compliance Requirement** > **Add Compliance Requirement**.

| Field | Required | Notes |
|---|---|---|
| Series | No | Naming series `IIA-CR-.YYYY.-.####`; sets the record name. |
| Requirement ID | No | Read-only. Filled on save as `CR-0001`, `CR-0002` and so on. |
| Requirement Name | Yes | The title shown in lists and on checklists. |
| Regulatory Body | Yes | ISO, SOX, GDPR, PCI-DSS, COSO, NIST, IIA Standards, Other. |
| Regulation Reference | No | The clause or section, for example a section number. A check copies it into **Control Reference**. |
| Compliance Category | Yes | Tax, Social Security, Environmental, Licensing, Health & Safety, Industry-Specific, Employment, Data Protection. |
| Description | Yes | Text editor. |
| Applicability | No | Who or what the obligation applies to. |
| Is Active | No | Default on. Only active requirements are copied into new checklists and listed by the API. |

On the **Details** tab, **Requirement Details** holds one row per sub-point: **Detail Description** (required), **Compliance Criterion** and **Evidence Required**.

On the **Schedule** tab:

| Field | Required | Notes |
|---|---|---|
| Frequency | Yes | Daily, Weekly, Monthly, Quarterly, Semi-Annual, Annual, One-time, Event-Based. |
| Due Date Calculation | Yes | Fixed Date, X Days After Period End, X Days After Event. |
| Fixed Due Day | When Due Date Calculation is Fixed Date | Day of the month the obligation falls due. |
| Due Days After Period | When Due Date Calculation is X Days After Period End | Number of days after the period closes. |

On the **Responsibility** tab choose **Responsible Person** (a user) and **Responsible Department**. On the **Penalties** tab, **Penalties for Non-Compliance** holds rows with **Penalty Type** (Fine, Interest, License Suspension, Prosecution, Reputational), **Penalty Description** (required) and **Penalty Amount Range**.

Save. The form refuses the save in two cases:

- `Fixed Due Day is required when Due Date Calculation is 'Fixed Date'`
- `Due Days After Period is required when Due Date Calculation is 'X Days After Period End'`

A Fine penalty with no **Penalty Amount Range** saves but shows `Consider specifying penalty amount range for fine penalties`.

**Notes.** The requirement stores the due-date rule. Calendar due dates appear on checklist items (step 4), in the case described there.

### 4. Start from the ready-made sets (optional)

- On installation Mkaguzi creates ten global requirements, all Annual, Fixed Date and active: ISO 19011, ISO 27001, ISO 31000, SOX, GDPR, COSO ERM, COSO Internal Control, PCI-DSS, NIST CSF and IIA IPPF. They carry Requirement IDs such as `COMP-ISO27001-001`.
- A server method, `mkaguzi.compliance.doctype.compliance_requirement.compliance_requirement.create_standard_kenya_requirements`, creates ten Kenya requirements that do not yet exist by name: VAT Returns, PAYE Returns, Withholding Tax Returns, NSSF Returns, NHIF Returns, Annual Income Tax Returns, County Business Permits, Fire Certificate, NEMA Environmental Audit and Financial Statements Filing. VAT and withholding tax use Fixed Due Day 20, PAYE and NHIF day 9, NSSF day 15, the permit and certificate day 31; annual returns, the NEMA audit and financial statements use X Days After Period End with 180 days. The method has no button in the interface; see [API reference](../developer/api-reference.md).

## Part 3: Plan a period with a checklist

### 5. Create the checklist

Open **Compliance** > **Compliance Checklist** > **Add Compliance Checklist**.

| Field | Required | Notes |
|---|---|---|
| Series | No | Naming series `IIA-CC-.YYYY.-.####`. |
| Checklist ID | No | Read-only. Filled on save as `CC-<year>-<month>-<number>`, using the month in which you create the checklist. |
| Compliance Period | No | Link to a Data Period. |
| Period Type | Yes | Monthly, Quarterly, Annual. This is a fixed list and is not the Period Type master. |
| Period Month | No | `YYYY-MM`, for example `2026-03`. Used only for Monthly checklists. |
| Fiscal Year | No | Link to Fiscal Year. |
| Checklist Items | Yes | One row per requirement. |

When you save a checklist whose **Checklist Items** table is empty, the system copies every active requirement into it with status **Not Started**. For each requirement whose Due Date Calculation is Fixed Date, on a Monthly checklist with a valid **Period Month**, the due date is the **Fixed Due Day** of the month that follows the period month (a checklist for `2026-03` with Fixed Due Day 20 gets 20 April 2026). Items for other due-date rules and for Quarterly or Annual checklists get no due date; enter it by hand.

> **Unverified:** the **Checklist Items** table is marked required on the form. Whether the Desk form accepts a save with no rows (so that the automatic copy runs) or asks you to add a row first was not confirmed on a running site. The `create_monthly_checklist` method always uses the automatic copy; see [API reference](../developer/api-reference.md). When you add rows by hand, **Regulatory Body** and **Description** stay empty because only the automatic copy fills them.

### 6. Work through the items

Open each row of **Checklist Items** and record progress.

| Column | Notes |
|---|---|
| Requirement | Link to the Compliance Requirement (required). |
| Regulatory Body, Description | Read-only. Filled by the automatic copy. |
| Due Date | Date the item falls due. |
| Status | Not Started, In Progress, Completed, Filed, Overdue, Not Applicable (required). |
| Completion Date, Completed By | Filled for you when you set Completed or Filed and save. |
| Reference No, Amount Paid, Payment Date, Payment Reference, Supporting Documents | Filing and payment evidence. |
| Notes | Free text. |
| Verification Status, Verified By, Verification Date, Verification Notes | Second-person verification: Not Verified, Verified, Issues Found. |

On every save the system:

- counts **Total Requirements**, **Completed Requirements** (Completed or Filed), **Overdue Requirements** (rows whose Status is Overdue) and **Completion Percent**, shown on the **Summary** tab;
- rebuilds the **Alerts** tab: an **Overdue** alert with severity Critical for each row past its due date that is not Completed or Filed, and a **Due Soon** alert with severity High for each Not Started row due within the next 7 days;
- sets **Prepared By** to you if it is empty.

**Reviewed By** and **Approved By** on the **Approval** tab are plain user fields that you fill by hand.

**Notes.** Set **Overdue** as a Status by hand; the **Alerts** table and the **Overdue Compliance Checks** card use the due date regardless. Send reminders for overdue or due-soon items with the standard **Email** action. Create one checklist per period yourself.

## Part 4: Test an obligation with a compliance check

### 7. Create and complete the check

Open **Compliance** > **Compliance Check** > **Add Compliance Check**.

| Field | Required | Notes |
|---|---|---|
| Naming Series | Yes | `COMP-CHK-.YYYY.-`. |
| Compliance Requirement | Yes | Link. On selection the **Requirement** tab fills **Requirement Description**, **Control Reference** (the requirement's Regulation Reference) and **Compliance Framework** (its Regulatory Body), all read-only. |
| Check Date | Yes | Default today. |
| Status | Yes | Compliant, Non-Compliant, Partially Compliant, Not Applicable. Default **Not Applicable**. |
| Severity | No | High, Medium, Low. Default Medium. |
| Verified By (Agent) | Yes | Link to Agent Configuration. |
| Due Date | Yes | Date the obligation must be met. |
| Completed Date | No | Filled when Status becomes Compliant. |

The **Findings** tab holds **Findings**, **Evidence** and **Gap Description**. The **Remediation** tab holds **Remediation Plan**, **Remediation Owner**, **Remediation Due Date** and **Actual Completion Date**.

What the form does for you:

- When Status becomes **Non-Compliant** or **Partially Compliant** and the fields are empty, **Remediation Plan** is set to `Develop and implement corrective actions to address compliance gaps.`, **Remediation Owner** to you and **Remediation Due Date** to the check date plus 30 days.
- When Status becomes **Compliant** and Completed Date is empty, Completed Date is set to today.
- On save, if Status is Compliant or Not Applicable and both **Findings** and **Gap Description** are empty, **Severity** is set to Low.
- The status indicator colour is green for Compliant, red for Non-Compliant, orange for Partially Compliant and grey for Not Applicable.
- The **Actions** menu has **View Requirement**, which opens the linked requirement.

Alerts you can see (they do not block the save):

| Message | When |
|---|---|
| `Warning: Non-Compliant status typically requires High or Medium severity` | Status is Non-Compliant and Severity is Low. |
| `Warning: Due date is in the past` | Due Date is earlier than today, Completed Date is empty and Status is not Compliant or Partially Compliant. |
| `Warning: Completion date is after due date` | Completed Date is later than Due Date. |

Submit the check to sign it off.

**Notes.** Submitting records the sign-off. After submission **Status** and **Completed Date** are locked, so record the final result before you submit; the **Mark Compliant** button (under **Status**) that appears on submitted checks that are not Compliant cannot change a locked field, and no role can cancel the check. A check created through the `create_compliance_check` or `schedule_compliance_checks` methods starts with Status Not Applicable and Severity Medium and a due date of 30 days ahead unless you pass another value; update it afterwards.

### 8. Raise findings from non-compliant checks

The Compliance agent reads the latest check for each requirement (the one with the highest **Check Date**) and, for every requirement whose latest check is Non-Compliant, creates an [Audit Finding](../reference/audit-finding.md) titled `Non-Compliance Identified: <requirement name>`. The finding takes its severity from the check, has finding type Non-Compliance and risk category Compliance. The agent skips requirements that already have an open finding with the same title. Partially Compliant checks and requirements that were never checked appear as gaps in the agent's summary but do not get a finding. The agent never changes your Compliance Check records. See [Agents and Ollama](agents-and-ollama.md) for how to run the agent and [Findings and corrective actions](findings-and-corrective-actions.md) for what happens to a finding.

The agent's compliance rate is (Compliant + 0.5 x Partially Compliant) divided by the requirements whose latest check is not Not Applicable, times 100.

## Part 5: Track statutory tax filings

### 9. Create a tax tracker

Open **Compliance** > **Tax Compliance Tracker** > **Add Tax Compliance Tracker**. Choose **Tax Period** (required, a [Data Period](../reference/data-period.md)). The **Tracker ID** is filled on save as `TCT-<period name>`. Only one tracker per period is allowed when you use the `create_tax_tracker_for_period` method (`Tax Compliance Tracker already exists for this period`).

The tabs hold one section per tax:

| Tab | Fields you enter | Fields calculated |
|---|---|---|
| VAT | VAT on Sales, VAT on Purchases, VAT Return Filed, VAT Return Reference, VAT Filing Date, VAT Payment Date, VAT Payment Amount, VAT Payment Reference, VAT Reconciliation (attachment) | Net VAT Payable = VAT on Sales - VAT on Purchases |
| PAYE & WHT | Total PAYE, PAYE Return Filed, PAYE Filing Date, PAYE Payment Date, PAYE Payment Reference; WHT on Services, WHT on Rent, WHT on Professional Fees, Other WHT, WHT Return Filed, WHT Filing Date, WHT Payment Date | Total WHT = sum of the four WHT amounts |
| Statutory Contributions | Employee Contributions, Employer Contributions, NSSF Return Filed, NSSF Payment Date; Total NHIF, NHIF Return Filed, NHIF Payment Date | Total NSSF = employee + employer |

**Issues Identified** is a table: **Issue Type** (Late Filing, Late Payment, Underpayment, Documentation, Other), **Description**, **Financial Impact**, **Resolution Status** (Open, Resolved) and **Resolution Notes**.

**Compliance Score** is recalculated on every save. Each of the five statutory items is worth 100 points, 50 for the return filed and 50 for payment made, and the items are weighted VAT 25%, PAYE 25%, withholding tax 20%, NSSF 15%, NHIF 15%. VAT payment counts only when both **VAT Payment Date** and **VAT Payment Amount** are set; for the other items a payment date is enough. Each Open issue of type Late Filing, Late Payment or Underpayment then subtracts 10 points (the score does not go below 0).

Worked example: VAT return filed and paid scores 100 x 0.25 = 25. PAYE return filed with no payment date scores 50 x 0.25 = 12.5. Nothing else is recorded, so the score is 37.5. With one Open Late Payment issue it is 27.5.

If a filing date is later than the payment date for VAT, PAYE or WHT, the form shows `VAT filing date should be before or same as payment date` (with `PAYE` or `WHT` in place of `VAT` for those taxes) and still saves.

**Notes.** Record statutory deadlines on the Compliance Requirement (Fixed Due Day) and penalty descriptions on its Penalties table. The tracker compares the filing and payment dates you enter.

## Part 6: Manage a regulation or standard as a framework

### 10. Create a framework record

Open **Compliance** > **Regulatory Framework Manager** > **Add Regulatory Framework Manager**.

| Field | Required | Notes |
|---|---|---|
| Series | No | `IIA-RFM-.####`. |
| Framework ID | No | Read-only. |
| Framework Name | Yes | For example the standard you implement. |
| Regulatory Body | No | Link to the [Regulatory Body](../reference/regulatory-body.md) master. |
| Framework Type | Yes | Financial Regulation, Data Protection, Industry Specific, International Standard, Corporate Governance, Risk Management, Environmental, Health & Safety, Custom. |
| Version | No | Default `1.0`. |
| Effective Date | Yes | Date the framework applies from. |
| Status | No | Draft (default), Active, Under Review, Deprecated, Archived. |
| Priority Level | No | Critical, High, Medium (default), Low. |

The **Details** tab holds six text editors (Scope and Applicability, Key Requirements, Compliance Obligations, Reporting Requirements, Documentation Requirements, Audit Requirements). On the **Requirements** tab, **Requirements Table** has one row per requirement: **Requirement** (required), **Type**, **Compliance Status** (Not Assessed default, Compliant, Partially Compliant, Non-Compliant), **Priority**, **Description** and **Compliance Evidence**. Below it are **Implementation Status** (Not Started default, Planning, In Progress, Partially Implemented, Fully Implemented, Under Review), **Gap Analysis**, **Implementation Plan** and the **Responsible Parties** and **Timeline** tables.

**Compliance Score** is read-only: the number of rows with Compliance Status Compliant divided by all rows in the Requirements Table, times 100.

Messages and rules on save:

- `Monitoring Config must be valid JSON`, and the same message for `Alerts Config`, `Integration Config`, `Change Management`, `Version History` and `Performance Metrics`, when the matching field on the **Configuration** or **Audit** tab holds text that is not JSON.
- `Framework is active but effective date is in the past` (informational) when Status is Active and Effective Date is before today.
- `Next Review Date must be after Last Reviewed Date` when both dates are present. **Last Reviewed** is read-only, so you see this message only if the record already holds a value.
- When you change **Version** and save, an entry is appended to **Version History** (the latest ten are kept).

### 11. Configure alerts (optional)

When Status is **Active**, the rules in **Alerts Configuration** are evaluated after every save. Enter JSON in this shape:

```json
{"alerts": [{"type": "email", "message": "Score is low", "recipients": ["user@example.com"], "condition": {"metric": "compliance_score", "operator": "<", "value": 70}}]}
```

- Metrics: `compliance_score`, `days_to_expiry`, `non_compliant_requirements`, `overdue_milestones`. Operators: `>`, `<`, `>=`, `<=`, `==`.
- `type` `email` sends an email with the subject `Regulatory Framework Alert: <Framework Name>`. Any other type (the default is `notification`) adds a Notification Log entry with the subject `Framework Alert: <Framework Name>` for each listed user.
- This is the only automatic email or notification in the compliance area. See [Notifications and emails](../administration/notifications-and-emails.md).

Related server methods (no buttons in the interface; see [API reference](../developer/api-reference.md)): `get_framework_templates` lists GDPR Compliance, SOX Compliance, ISO 27001 and PCI DSS (content exists for GDPR and SOX only); `create_framework_from_template` builds a record from one; `bulk_update_compliance_status` sets **Implementation Status** on several records; `generate_compliance_report` produces a gap analysis (stored in **Gap Analysis**), a JSON export, or a 12-month trend from Compliance Check results for requirements whose Regulatory Body equals the framework name.

## Status and reporting

| Item | What it shows |
|---|---|
| **Non-Compliant Checks** number card | Compliance Check records whose status is Non-Compliant or Partially Compliant. Drafts are counted. |
| **Overdue Compliance Checks** number card | Compliance Check records whose status is not Compliant and not Not Applicable and whose Due Date is before today. |
| **Compliance Status** chart | Compliance Checks grouped by Status, as a pie chart for the last year. |
| [Compliance Status Summary](../reports/compliance-status-summary.md) | One row per Compliance Requirement with its body, category, frequency, active state and an indicative review date. It reports requirements, not check results. |
| Board Report | The quarterly compliance score is the share of Compliance Checks created in the quarter (cancelled ones excluded) whose Status is Compliant. See [Audit reports and board reporting](audit-reports-and-board-reporting.md). |

All three cards and the chart are on the **Risk and Compliance** workspace. See [Number cards and charts](../administration/number-cards-and-charts.md).

![Compliance Status Summary report](../images/compliance-status-summary-01-report.png)

## Background behaviour

- No scheduled job creates checklists, checks or tax trackers, and none sends compliance reminders. See [Scheduled jobs](../administration/scheduled-jobs.md).
- Checklist counts, completion percentage and alerts are recalculated on every save of the checklist.
- The tax Compliance Score is recalculated on every save of the tracker.
- Framework alert rules run on every save of an Active framework.
- Compliance Requirement, Compliance Checklist, Compliance Check, Tax Compliance Tracker and Regulatory Framework Manager track changes, so each edit is versioned.

## How to verify

1. Create a requirement with Due Date Calculation Fixed Date and Fixed Due Day 20, then create a Monthly checklist with Period Month `2026-03`. The item shows a due date of 20 April 2026.
2. Set an item's Status to Filed and save. **Completion Date** and **Completed By** fill in and **Completion Percent** rises.
3. Create a check with Status Non-Compliant and Severity Medium. The **Remediation** tab shows the default plan, you as owner and a due date 30 days after the check date. The **Non-Compliant Checks** card increases by one.
4. Enter VAT return filed with a payment date and amount on a tax tracker and save. **Compliance Score** is 25.

## Common errors

| Message | Cause and fix |
|---|---|
| `Fixed Due Day is required when Due Date Calculation is 'Fixed Date'` | Enter the day of the month in **Fixed Due Day** or change **Due Date Calculation**. |
| `Due Days After Period is required when Due Date Calculation is 'X Days After Period End'` | Enter **Due Days After Period**. |
| `End Date must be after Start Date` | Correct the dates on the Data Period. |
| `This period overlaps with existing period <name>` | Change the dates, or cancel the earlier period in the same Fiscal Year. |
| `Compliance Requirement <name> does not exist` | Raised by `create_compliance_check` when the requirement name is wrong. |
| `Invalid status` | Raised by the `update_compliance_status` method for a status other than the four allowed values. |
| `Tax Compliance Tracker already exists for this period` | A tracker exists for that Data Period. Open it instead. |
| `Monitoring Config must be valid JSON` (and the variants) | Correct the JSON in the field named in the message. |
| Missing fields on a new Compliance Check | **Verified By (Agent)** needs an Agent Configuration record. Create one first. |

## Related pages

- [Compliance Requirement](../reference/compliance-requirement.md), [Compliance Checklist](../reference/compliance-checklist.md), [Compliance Check](../reference/compliance-check.md), [Tax Compliance Tracker](../reference/tax-compliance-tracker.md), [Regulatory Framework Manager](../reference/regulatory-framework-manager.md)
- [Compliance Status Summary](../reports/compliance-status-summary.md)
- [Security and privacy frameworks](security-and-privacy-frameworks.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Committee, quality and external audit](committee-quality-and-external-audit.md)
