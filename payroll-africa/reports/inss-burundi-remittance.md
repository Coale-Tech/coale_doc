---
title: INSS Burundi Remittance
order: 500
---

The **INSS Burundi Remittance** report lists each employee's Institut National de Sécurité Sociale (INSS) contributions for the selected period in Burundi. It breaks down employee pension (4%), employer pension (6%), and employer work-injury insurance (3%), plus a computed total. Used to prepare the monthly INSS bulletin de cotisation.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/inss_burundi_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`inss_burundi_remittance.js`) defines three required filters and fills **Company** with your default company when it is a Burundian company, otherwise with the first Burundian company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Burundi company only (`country = "Burundi"`). Auto-filled on load. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| INSS No | `bi_inss_no` | Data | Burundi INSS registration number from `tabEmployee.bi_inss_no` (custom field). |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Employee Pension (4%) | `inss_employee` | Currency | Employee pension contribution at 4% of gross pay. |
| Employer Pension (6%) | `inss_employer` | Currency | Employer pension contribution at 6% of gross pay. |
| Employer Risk (3%) | `work_injury` | Currency | Employer work-injury insurance at 3% of gross pay. |
| Total INSS | `total_inss` | Currency | `inss_employee + inss_employer + work_injury`, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) joined with `tabEmployee` (for `bi_inss_no`), then calls `fetch_component_amounts()` for:

```
INSS Employee BI → inss_employee  (4% employee pension)
INSS Employer BI → inss_employer  (6% employer pension)
Work Injury BI   → work_injury    (3% employer risk)
```

`total_inss = inss_employee + inss_employer + work_injury` is computed per row.

## Screenshot

![INSS Burundi Remittance report showing 5 employees for March 2026](../images/inss-burundi-remittance-01-report.png)

The sample company for Burundi has 5 submitted slips for March 2026. The **INSS No** column is blank because `bi_inss_no` was not populated in the demo data.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Schedule a monthly subscription for the payroll team.

## Country page

See [Burundi](../countries/burundi.md) for INSS contribution rates, income ceiling, and statutory references.
