---
title: Testing and sampling
order: 80
---

This page covers the reusable test library ([Audit Test Template](../reference/audit-test-template.md)), the way templates seed Working Papers, and the sampling of General Ledger entries into [Audit GL Entry](../reference/audit-gl-entry.md) review records. Templates describe tests for people to perform. The app does not execute them for you. GL sampling is available through API methods only.

## Goal

- Keep a library of test templates and use them to start Working Papers.
- Draw a GL sample for an engagement with one of five strategies.
- Review sampled entries and record the outcome.
- Read the sample in the GL Sample Review report.

## Prerequisites

- An [Audit Engagement](../reference/audit-engagement.md) with **Period Start** and **Period End** set. The GL pool is the engagement period. See [Engagement lifecycle](engagement-lifecycle.md).
- GL Entry records in ERPNext for the period (the Accounts module).
- For sampling: at least one [Agent Configuration](../reference/agent-configuration.md) record. See [Agents and Ollama](agents-and-ollama.md).
- Roles from [Roles and permissions](../getting-started/roles-and-permissions.md):

| Role | Audit Test Template | Audit GL Entry |
|---|---|---|
| System Manager | Read, write, create, delete | Read, write, create, delete, submit |
| Audit Manager | No entry | Read, write, create, submit |
| Auditor | Read, write, create, delete | Read |
| Accounts User, HR User | Read | No entry |
| Chief Audit Executive | No entry | No entry |

## Part 1: The test template library

1. Type `Audit Test Template` in the search bar to open the list. The app ships 39 templates: 12 general audit-procedure templates and 27 working-paper templates for Financial, Inventory, HR, Access and Procurement tests.

   ![Audit Test Template list showing 39 templates](../images/audit-test-template-01-list.png)

2. Open a template, for example **Vouching**.

   ![Audit Test Template form for Vouching: Substantive Test, Financial](../images/audit-test-template-02-form.png)

3. The first tab holds **Template Name**, **Template Type** (Compliance Test, Substantive Test, Controls Test, Risk Assessment, Full Audit Program) and **Audit Category** (Financial, HR, Inventory, Procurement, Access, General), all required. It also holds **Description**, **Is Active** (ticked by default) and **Created By**, which is read-only.
4. Add your own template with **Add Audit Test Template**:

| Tab | Fields |
|---|---|
| **Details** | **Test Objectives**, **Test Procedures** (required, at least one row) |
| **Expected Results** | **Expected Results**, **Risk Assessment**, **Control Objectives**, **Test Frequency** (One-time, Quarterly, Semi-annual, Annual, As needed; default Annual), **Automated Testing**, **Approval Required** (ticked by default) |
| **Sampling & References** | **Sample Size Calculation**, **Attachments**, **Change Log** (read-only) |

   Each **Test Procedures** row has **Procedure Name** and **Procedure Description** (both required), **Expected Result**, **Test Method** (Inspection, Observation, Inquiry, Re-performance, Analytical Review, Other), **Sample Size**, **Risk Weight** (default 1), **Automated** and **Estimated Time** in minutes.

5. Save. Every save adds `<timestamp>: Updated by <user>` to **Change Log**, and **Created By** is set on the first save.

| Message | Fix |
|---|---|
| `At least one test procedure must be defined` | Add a row to **Test Procedures**. |
| `All test procedures must have a name and description` | Fill **Procedure Name** and **Procedure Description** in every row. |
| `Not permitted` | Returned by the template API methods when you lack the permission. |

The general library covers these templates:

| Template Type | Audit Category | Templates |
|---|---|---|
| Substantive Test | Financial | Vouching, Tracing, External Confirmation, Recalculation, Analytical Procedures, Stratified Sampling |
| Compliance Test | General | Inspection of Records and Documents |
| Controls Test | General | Observation, Inquiry, Re-performance, Walkthrough Testing |
| Substantive Test | General | Random Sampling |

The app does not replace a template that already exists under the same name.

**Notes**

- A template is a checklist for people to follow. **Automated Testing**, **Sample Size Calculation**, **Approval Required** and the per-procedure **Automated** switch are reference information that no process depends on.
- Audit Manager and Chief Audit Executive get access to Audit Test Template when you add an entry for them in Role Permissions Manager.

### Start a Working Paper from a template

There are two routes:

- **Automatically at Fieldwork.** When an engagement enters Fieldwork with no Working Paper, the system creates one draft paper for each template whose category matches the audit type. It copies the title, the paper type and the procedures only, and ignores **Is Active**. See [Engagement lifecycle](engagement-lifecycle.md).
- **By API.** `mkaguzi.api.workpaper_templates.instantiate_workpaper(template_name, engagement_reference, title_suffix, assigned_to)` creates one [Working Paper](../reference/working-paper.md) from an active template:

| Field in the paper | Value |
|---|---|
| **WP Reference No** | `WP-` followed by 8 random upper-case characters |
| **WP Title** | The template name, plus ` — <suffix>` when a suffix is given |
| **Objective** | The template's **Test Objectives** |
| **Scope** | The template's **Control Objectives** |
| **Methodology** | The template's **Expected Results** |
| **Notes** | `Created from template: <name>` |
| **Prepared By** | `assigned_to`, or the current user |
| **Preparation Date** | Today |
| **WP Type** | Substantive Test stays Substantive Test. Compliance Test and Controls Test become Test of Controls. Risk Assessment stays Risk Assessment. Anything else becomes Other. |

  Errors: `Template {0} does not exist`, `Audit Engagement {0} does not exist` and `Template {0} is not active`.

`mkaguzi.api.workpaper_templates.list_templates(audit_category, template_type)` lists active templates only.

### Other template methods

These API methods work on template data. There is no form button for any of them. See [API reference](../developer/api-reference.md).

| Method | Purpose |
|---|---|
| `create_template_from_category(audit_category, template_type="Full Audit Program")` | Creates `<category> <type> Template`. Financial, HR, Inventory, Procurement and Access get three built-in procedures; other categories get a generic definition. |
| `get_template_library` | Lists the library. |
| `duplicate_template(template_name, new_name)` | Copies a template. |

A separate template manager (`mkaguzi.integration.templates`) holds built-in category templates for Financial, Payroll, Inventory, Procurement and Access, each test with a frequency (daily, weekly, monthly, quarterly) and a risk level (low, medium, high). It recommends a sample size: the base size (daily 10, weekly 25, monthly 50, quarterly 100) multiplied by a risk factor (low 0.5, medium 1.0, high 1.5), as a whole number. For example, a monthly high-risk test gives 50 x 1.5 = 75. Its whitelisted methods are `get_audit_templates`, `create_program_from_template(category, engagement_name=None)` (needs create permission on Audit Program), `customize_audit_template`, `save_custom_template` (needs create permission on Audit Test Template) and `validate_template_config`.

> **Unverified:** `create_program_from_template` and `save_custom_template` in the template manager write fields that the Audit Program and Audit Test Template forms do not have. They are expected to return `success: false` with an error text instead of a new record. Test them on your site before relying on them. `get_audit_templates`, `customize_audit_template` and `validate_template_config` do not write records.

## Part 2: Draw a GL sample

Sampling reads the engagement's GL entries and creates one Audit GL Entry for each sampled GL Entry. It is run with API methods from the module `mkaguzi.api.gl_sampling`. Call them through `/api/method/<dotted path>` with an API key, or from the API console. A call looks like this (with the placeholders replaced):

```
POST /api/method/mkaguzi.api.gl_sampling.draw_sample
Authorization: token <api_key>:<api_secret>
Content-Type: application/json

{"engagement_reference": "IIA-ENG-2026-00001", "strategy": "Random", "sample_size": 25, "seed": 7}
```

### Step 1: Check the pool

`list_sampling_pools(engagement_reference, company, accounts)` returns:

| Key | Meaning |
|---|---|
| `total_entries` | Non-cancelled GL Entry records dated between **Period Start** and **Period End** (restricted by `company` and `accounts` when given) |
| `sampled_size` | Entries read for the statistics, up to 10,000 |
| `stats` | `max`, `mean`, `count_over_1m` and `count_over_100k`, from the debit amounts |

### Step 2: Draw the sample

`draw_sample` needs create permission on Audit GL Entry, which in the shipped permissions means Audit Manager or System Manager.

| Argument | Notes |
|---|---|
| `engagement_reference` | Required. |
| `strategy` | Required. One of the five strategies below. |
| `sample_size` | Default 25. |
| `materiality_threshold` | Used by Judgmental only. Treated as 0 when not given. |
| `accounts` | A list of accounts. Restricts the pool for every strategy. |
| `company` | Restricts the pool to one company. |
| `seed` | Makes Random, Stratified and High-Risk Account draws repeatable. |
| `analyzed_by` | An Agent Configuration name. When empty, the first Agent Configuration is used. |

| Strategy | How entries are chosen |
|---|---|
| Random | Reads up to 20,000 pool entries, then picks `sample_size` at random. |
| Stratified | Splits entries by debit amount into four bands (0 to 10,000, 10,000 to 100,000, 100,000 to 1,000,000, and 1,000,000 up) and takes `max(sample_size // 4, 1)` from each. |
| Judgmental | Debit above `materiality_threshold`, largest first, up to `sample_size`. |
| High-Risk Account | Reads up to `sample_size` x 3 entries (name the accounts in `accounts`), then picks `sample_size` at random. The strategy does not score risk itself. |
| Period End | Entries in the last 14 days before **Period End**, newest first, up to `sample_size`. |

The call returns `strategy`, `sample_size_requested`, `samples_created` and `engagement`.

Each new Audit GL Entry is a **draft** with:

- **Status** `Pending`, **Risk Score** 0 and **Analysis Date** set to now;
- **Analyzed By (Agent)** set to the Agent Configuration;
- posting date, account, debit, credit, voucher type and voucher number copied from the GL Entry;
- **Engagement Reference** and **Sampling Strategy** filled in. If those two fields are not available on your site, the system writes the tag `ENG:<engagement>|STRAT:<strategy>` into **Audit Remarks** instead, and the report reads either form.

A GL Entry that is already sampled for the same engagement is skipped. A GL Entry can have only one Audit GL Entry, so an entry already sampled for another engagement is also not added. A failed insert is skipped and written to the Error Log as `gl_sampling.draw_sample: insert failed for GL Entry {name}`. For that reason `samples_created` can be lower than `sample_size_requested`.

| Message | Cause and fix |
|---|---|
| `Unknown sampling strategy: {0}` | Use Random, Stratified, Judgmental, High-Risk Account or Period End. |
| `Agent Configuration '{0}' does not exist.` | Correct `analyzed_by`. |
| `No Agent Configuration records found. Create an Agent Configuration before drawing GL samples.` | Create an Agent Configuration first. |
| Standard permission error | The user lacks create permission on Audit GL Entry. Use an Audit Manager or System Manager account. |

### Step 3: Clear a sample

`clear_sample(engagement_reference, strategy)` deletes the matching Audit GL Entry records and returns how many were deleted. It needs delete permission on Audit GL Entry, which the shipped permissions give to System Manager. A failed delete is written to the Error Log as `gl_sampling.clear_sample: delete failed for {name}`. Leave `strategy` empty to clear every strategy for the engagement.

## Part 3: Review the sampled entries

1. Type `Audit GL Entry` in the search bar. Filter by **Engagement Reference** and **Sampling Strategy**.

   ![Audit GL Entry list showing a sampled entry for IIA-ENG-2026-00001 in Draft](../images/audit-gl-entry-01-list.png)

2. Open an entry. The **Details** tab shows **Engagement Reference** and **Sampling Strategy**. The **Entry** tab holds the GL Entry and the fetched amounts. The **Analysis** tab holds **Risk Score** (0 to 100), **Anomaly Type**, **Findings**, **Analyzed By (Agent)**, **Analysis Date** and **Status** (Pending, Reviewed, Acknowledged). The **Review** tab holds **Audit Remarks**, **Reviewed By**, **Reviewed Date**, **Acknowledged By** and **Acknowledged Date**.

   ![Audit GL Entry form in Draft with the Details tab](../images/audit-gl-entry-02-form.png)

3. Choose **Actions > View GL Entry**, or **Actions > View Voucher**, to inspect the source documents. They appear whenever a GL Entry is linked, and **View Voucher** also needs a voucher type and number.
4. Record the review on the draft by setting **Status** to `Reviewed` and, later, `Acknowledged`, then saving. When **Status** becomes Reviewed or Acknowledged, **Reviewed By** and **Reviewed Date**, or **Acknowledged By** and **Acknowledged Date**, are filled with you and now if they are empty.
5. When the review is complete, choose **Submit**.

Risk Score shows in red from 70 and orange from 40. The status indicator is orange for Pending, blue for Reviewed and green for Acknowledged.

The **Status > Mark as Reviewed** and **Status > Acknowledge** buttons appear only on a **submitted** entry, for Pending and Reviewed entries respectively.

| Message | Cause and fix |
|---|---|
| `GL Entry {0} does not exist` | The linked GL Entry was removed. Choose a valid one. |
| `An Audit GL Entry already exists for GL Entry {0}` | The GL Entry already has a non-cancelled record. Open that one. |
| `Risk Score must be between 0 and 100` | Enter a score from 0 to 100. |

> **Unverified:** no field on Audit GL Entry allows editing after submit. The **Mark as Reviewed** and **Acknowledge** buttons change **Status** on a submitted entry, so they are expected to be refused. Record Reviewed and Acknowledged on the draft, before you submit.

**Notes**

- Submitting or cancelling an Audit GL Entry changes only the Audit GL Entry.
- When you choose a GL Entry in the form, the form fetches the amount and voucher fields from the linked GL Entry itself.
- Auditors have read-only access to Audit GL Entry. Only an Audit Manager or System Manager can change the **Status**.

### Other API methods on Audit GL Entry

Methods are in `mkaguzi.audit.doctype.audit_gl_entry.audit_gl_entry`.

| Method | Purpose |
|---|---|
| `get_gl_entry_details` | Returns GL Entry details. Needs read permission on GL Entry. |
| `analyze_gl_entry` | Creates one record with **Status** `Pending` and **Risk Score** 50. Returns `Audit GL Entry created successfully` or `Audit GL Entry already exists for this GL Entry`. Needs create permission. |
| `bulk_analyze_gl_entries` | The same for many GL Entries. |
| `get_high_risk_audit_entries` | Entries at or above a risk threshold (default 70). |
| `get_audit_summary_by_account` | Counts by account. |
| `update_audit_status` | Changes the status. Returns `Audit status updated successfully` or `Invalid status`. |

## Part 4: Read the GL Sample Review report

Open [GL Sample Review](../reports/gl-sample-review.md) and choose an **Engagement** (required). **Sampling Strategy** and **Status** are optional filters. The report lists the newest posting dates first, up to 2,000 rows. Roles: Audit Manager, Auditor, Chief Audit Executive.

![GL Sample Review report for IIA-ENG-2026-00001](../images/gl-sample-review-01-report.png)

## Sampling in Working Papers

A Working Paper records its own sample on the **Testing & Results** tab and calculates sample statistics from it. See [Audit programs and working papers](audit-programs-and-working-papers.md). On the engagement, **Sampling Methodology** and **Materiality Threshold** are descriptions for the memo. They do not feed `draw_sample`.

## How to verify

1. Run `list_sampling_pools` for the engagement. `total_entries` is above 0.
2. Run `draw_sample`. The result shows `samples_created` above 0.
3. Open the **Audit GL Entry** list filtered on the engagement. The new records are Draft, with **Status** Pending.
4. Open the GL Sample Review report for the engagement. The same entries appear.

## Related pages

- [Engagement lifecycle](engagement-lifecycle.md)
- [Audit programs and working papers](audit-programs-and-working-papers.md)
- [GL Sample Review](../reports/gl-sample-review.md)
- [Agents and Ollama](agents-and-ollama.md)
- [API reference](../developer/api-reference.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
