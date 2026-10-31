---
title: Gabon CNSS Remittance
order: 380
---

The **Gabon CNSS Remittance** report lists every submitted salary slip for a payroll period and shows the employee and employer shares of the Caisse Nationale de Sécurité Sociale (CNSS) contribution. Payroll administrators use it to prepare the monthly CNSS declaration form submitted to the CNSS office in Libreville.

## Registration

This report is registered under the **Payroll Africa** module in the `payroll_africa/payroll_africa/payroll_africa/report/gabon_cnss_remittance/` directory. It is a Script Report. Roles with access: **HR User**, **HR Manager**.

> **Note:** This report has no filter controls defined in its JavaScript file. When opened, it returns all submitted salary slips across all companies and dates. Apply filters programmatically (company, from\_date, to\_date) via the Frappe report API or by adding the standard filter fields through the **Edit Filter** option.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to one company. Pass the company name; the query appends `AND ss.company = %(company)s`. |
| From Date | `from_date` | Date | No | Earliest `start_date` of salary slips to include (`ss.start_date >= %(from_date)s`). |
| To Date | `to_date` | Date | No | Latest `end_date` of salary slips to include (`ss.end_date <= %(to_date)s`). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee ID (e.g. `HR-EMP-00001`). |
| Employee Name | `employee_name` | Data | Full name from the salary slip header. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` — total gross pay on the slip. |
| CNSS Employee | `cnss_emp` | Currency | Employee CNSS contribution deducted from the slip. |
| CNSS Employer | `cnss_empr` | Currency | Employer CNSS contribution on the slip. |

## How numbers are calculated

The report queries `tabSalary Slip` for all submitted slips (`docstatus = 1`) matching the filter conditions, then calls `fetch_component_amounts()` to look up `tabSalary Detail` rows:

```
CNSS Employee → salary_component = 'CNSS Employee', parentfield IN ('deductions', 'employer_contributions')
CNSS Employer → salary_component = 'CNSS Employer', parentfield IN ('deductions', 'employer_contributions')
```

Values are fetched in one batch query and merged into each row. No rounding is applied beyond what the salary slip itself stores. There is no totals row computed in Python; the Frappe datatable adds column totals automatically.

## Screenshot

![Gabon CNSS Remittance report showing all submitted slips (no company filter)](../images/gabon-cnss-remittance-01-report.png)

> The screenshot above shows the report without a company filter, so all submitted slips appear. CNSS columns show 0.00 because the sample site has no Gabon employees. Apply a Gabon company filter in production to see only relevant slips.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. To schedule a recurring export, create a **Report Subscription** from the report toolbar; set the recipient list, delivery day (typically the last working day of the month), and attach it to the Gabon payroll company.

## Country page

See [Gabon](../countries/gabon.md) for CNSS rate bands, ceiling, and statutory context.
