---
title: Finance and report settings
order: 130
---

The **Finance and reports** tab of the **Settings** dialog sets the business parameters that the finance dashboards and the executive report use: who receives the report, the tax rate, the return-on-capital target, which cost centres are fixed or variable, the benchmark ratios behind the **Cost structure** and **Ratios** tabs, and the account-name keywords that classify expenses. These are the same fields as `Nakhoda Intelligence Settings` in Desk. The tab only exists because most people who tune these numbers never open Desk.

Without them the dashboards cannot judge a ratio. A rent cost of 12 percent of revenue is neither good nor bad until you say what is ideal and what is risky for your business.

## Before you start

- You need read on `Nakhoda Intelligence Settings` to open the tab and write to save.
- Know your cost centre names exactly as they appear in ERPNext.

## Edit the settings

1. Open `/nakhoda`, click **Settings**, and select **Finance and reports**.
2. Fill in or change the fields (below).
3. Save. All problems are reported together as red messages; nothing is saved until there are none.

### Report and finance fields

| Field | Format | Used for |
|---|---|---|
| `executive_report_recipients` | One email per line or comma-separated | Who the executive report is mailed to |
| `corporate_tax_rate` | 0 to 100 (percent) | Strategic finance model and break-even engine. A stored 0 is treated as unset and 25 is used |
| `roce_target` | 0 to 100 (percent) | The ROCE target in the break-even overview and the strategic finance analysis. A stored 0 is treated as unset and 15 is used |
| `fixed_cost_centers` | One cost centre per line | Classifies cost behaviour for break-even |
| `variable_cost_centers` | One cost centre per line | Same |

The save validation still demands a number in these fields (see below), so the 25 and 15 fallbacks apply only to a record that was never saved through this tab.

A cost centre cannot be in both lists, and every name must exist.

### Benchmarks

Each benchmark has an **ideal** and a **risky** value. The cost-structure cards compare your actual ratio with both.

| Benchmark | Unit | Higher is better |
|---|---|---|
| Gross profit / salary | x | Yes |
| Net profit / salary | x | Yes |
| Fixed cost / net profit | x | No |
| Fixed cost / gross profit | x | No |
| Marketing cost, % of revenue | % | No |
| Training and development, % of revenue | % | No |
| Incentives and appraisals, % of revenue | % | No |
| Rent, % of revenue | % | No |
| Electricity, % of revenue | % | No |

For "higher is better" ratios, ideal must not be below risky. For the others, ideal must not be above risky.

### Account keywords

Six lists (one keyword per line) tell Nakhoda which accounts belong to each cost group: `salary_cost_keywords` (Salary and payroll accounts), `marketing_cost_keywords`, `training_cost_keywords`, `incentive_cost_keywords`, `rent_cost_keywords` and `electricity_cost_keywords`. A keyword is matched as a case-insensitive substring against Expense account names in GL Entry postings. When a list is empty, the code falls back to built-in keywords (for salary: Salary, Payroll, Wages). Entries are trimmed, de-duplicated and stored in the order given.

## Validation and errors

| Message | Cause |
|---|---|
| {label} needs a number. | A numeric field is blank or not a number. Every numeric field must be filled; blank is never stored as 0 |
| {label} must be between 0 and 100. | A percent field is out of range |
| {label} must be 0 or more. | A ratio field is negative |
| {ideal} must not be below {risky}. / must not be above {risky}. | The pair is the wrong way round |
| Not an email address: {0} | A recipient failed email validation |
| A cost center cannot be both fixed and variable: {0} | The same name is in both lists |
| No such cost center (one per line): {0} | A name does not match an ERPNext Cost Center |
| These fields cannot be saved here: {0} | The request included a field the tab does not own |
| Settings were not saved. | Summary shown after the red messages |

Only the listed fields are written; no other field of the settings is touched, so provider tokens refreshed in the background are never overwritten.

## Verify

- Save, then reopen the tab: the values return as stored.
- Open **Finance** and then **Cost structure**. The ideal and risky markers on each bar match your values.
- Send the executive report by email and confirm the recipients.

The other fields of `Nakhoda Intelligence Settings` are covered in [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md).
