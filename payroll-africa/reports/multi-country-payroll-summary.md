---
title: Multi-Country Payroll Summary
order: 720
---

The **Multi-Country Payroll Summary** aggregates submitted salary slips by country for the selected date range, showing headcount, total gross pay, total employee deductions, total employer contributions, total net pay, and cost to company for each country in one consolidated view. HR directors and CFOs use this report to compare payroll costs across jurisdictions and for cross-border cost reporting.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/multi_country_payroll_summary/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`multi_country_payroll_summary.js`) defines four filters. Unlike the single-country reports, the **Company** filter is optional and can be replaced by a **Company Group** to include an entire holding company tree.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to one company. Leave blank to include all companies across all countries. |
| Company Group | `company_group` | Link → Company (is_group=1) | No | Include all companies that are children of this group. Mutually exclusive with Company; if both are set, Company Group takes precedence. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Country | `country` | Data | Country name, resolved from `e.payroll_country` on the Employee record; falls back to the company's country if `payroll_country` is not set. |
| Employee Count | `employee_count` | Int | Number of submitted slips for this country in the period. |
| Total Gross Pay | `total_gross` | Currency | Sum of `ss.gross_pay` across all slips for this country. |
| Total Employee Deductions | `total_employee_deductions` | Currency | Sum of all `tabSalary Detail` amounts in the `deductions` table where `statistical_component = 0`. |
| Total Employer Contributions | `total_employer_contributions` | Currency | Sum of all `tabSalary Detail` amounts in the `deductions` table where `statistical_component = 1`. |
| Total Net Pay | `total_net_pay` | Currency | Sum of `ss.net_pay` across all slips for this country. |
| Cost to Company | `cost_to_company` | Currency | `total_gross + total_employer_contributions`, computed in Python per country. |

## How numbers are calculated

1. Queries `tabSalary Slip` (`docstatus = 1`) joined with `tabEmployee` and `tabCompany` to resolve country:
   ```sql
   SELECT ss.name AS salary_slip,
          COALESCE(e.payroll_country, c.country) AS country,
          ss.gross_pay, ss.net_pay
   FROM `tabSalary Slip` ss
   LEFT JOIN `tabEmployee` e ON ss.employee = e.name
   LEFT JOIN `tabCompany` c ON ss.company = c.name
   WHERE ss.docstatus = 1 [+ conditions]
   ```

2. Fetches all `tabSalary Detail` rows for those slips from the `deductions` parentfield, distinguishing employer contributions (`statistical_component = 1`) from employee deductions (`statistical_component = 0`).

3. Aggregates by country in Python. Results are sorted alphabetically by country.

**Company Group filter:** uses the Frappe nested-set (`lft`/`rgt`) on `tabCompany` to find all descendant companies, then filters slips to those companies via `ss.company IN (...)`.

## Screenshot

![Multi-Country Payroll Summary showing 10 countries for March 2026](../images/multi-country-payroll-summary-01-report.png)

The March 2026 period includes submitted slips for Angola, Burundi, Congo (DRC), Malawi, Mozambique, Nigeria, Rwanda, Tanzania, Uganda, and Zambia (10 countries, 5 employees each = 50 slips total).

## Export and scheduling

Use **Actions → Export** for CSV or Excel. This report is typically scheduled monthly for the CFO: create a **Report Subscription** with the `from_date`/`to_date` defaulting to last month.

## Related reports

- [INSS Angola Remittance](inss-angola-remittance.md) — Angola detail
- [INSS Burundi Remittance](inss-burundi-remittance.md) — Burundi detail
- [INSS Mozambique Remittance](inss-mozambique-remittance.md) — Mozambique detail
- [LST Return](lst-return.md) — Uganda local service tax detail
- [MRA P12 PAYE Return](mra-p12-paye-return.md) — Malawi PAYE detail
