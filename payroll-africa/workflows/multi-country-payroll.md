---
title: Multi-Country Payroll with Several Companies
order: 20
---

When your organisation operates in multiple African countries, each country typically corresponds to a separate ERPNext Company. Payroll Africa handles each company independently — you run one Payroll Entry per company, and the engine resolves the correct calculator for each employee automatically.

## Setup

### One company per country

The recommended pattern: each country of operation has its own Company record, and `Company.country` is set to the country. Employees are assigned to the relevant company.

```
CoaleTech Kenya    (Company.country = Kenya)
CoaleTech Zambia   (Company.country = Zambia)
CoaleTech Nigeria  (Company.country = Nigeria)
```

At install (or when each company is created), `auto_enable_from_companies()` / `enable_country_on_company_insert` ensures the corresponding checkbox in **Payroll Africa Settings** is ticked.

### Employees with overridden countries

If an employee's statutory obligations differ from the company's country (a common case for expatriates), set `Employee.payroll_country` or the date-specific `Salary Structure Assignment.payroll_country` override. See [Country Resolution](../getting-started/country-resolution.md).

## Running payroll across countries

Each Payroll Entry is scoped to **one company**. To process all companies:

1. Run a Payroll Entry for Company A (e.g. the sample company for Kenya, Payroll Frequency: Monthly, period: 2026-03-01 to 2026-03-31).
2. Run a separate Payroll Entry for Company B (e.g. the sample company for Zambia, same period).
3. Repeat for each active company.

There is no single "run all companies" button: an HRMS Payroll Entry belongs to one company, with that company's currency and payable account.

## Cross-country reports

Five reports work across countries:

| Report | Path | Filters (required in bold) |
|--------|------|----------------------------|
| Multi-Country Payroll Summary | `/desk/query-report/Multi-Country Payroll Summary` | Company, Company Group, **From Date**, **To Date** |
| Statutory Deductions Summary | `/desk/query-report/Statutory Deductions Summary` | **Company**, **From Date**, **To Date** |
| Employer Contributions | `/desk/query-report/Employer Contributions` | **Company**, **From Date**, **To Date** |
| Cost to Company | `/desk/query-report/Cost to Company` | **Company**, Employee, Department, **From Date**, **To Date** |
| Rate Change Audit Trail | `/desk/query-report/Rate Change Audit Trail` | Country, From Date, To Date |

Only **Multi-Country Payroll Summary** has an optional Company filter (plus Company Group), so it is the one to use for several companies at once. The others need one company at a time. Details are in [Reports](../reports/README.md).

## Sample site

The documentation site has 12 companies in 11 countries (two for Kenya) and 63 employees. Two Payroll Entries exist, both for February 2026:

| Entry | Company | Period | Entry status | Slips |
|-------|---------|--------|--------------|-------|
| HR-PRUN-2026-00001 | Sample company for Kenya | 2026-02-01 to 2026-02-28 | Submitted | 5 submitted |
| HR-PRUN-2026-00002 | Sample company for Malawi | 2026-02-01 to 2026-02-28 | Failed (slips not submitted) | 5 draft |

The other 105 slips on the site were created directly, without a Payroll Entry: January 2026 for all 11 sample countries, and March 2026 for every country except Kenya. See [Running Monthly Payroll](monthly-payroll.md#salary-slip-lifecycle) for the full table.

## Bulk recalculation across all countries

After a statutory rate change affecting multiple countries, use the `recalculate_all_countries` API to refresh all draft slips in one call. See [Recalculating Draft Salary Slips](recalculating-salary-slips.md).
