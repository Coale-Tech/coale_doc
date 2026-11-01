---
title: INSS Angola Remittance
order: 490
---

The **INSS Angola Remittance** report lists each employee's Instituto Nacional de Segurança Social (INSS) contributions for Angola for the selected payroll period. It shows the employee share (3%), employer share (8%), and their combined total (11%). Payroll administrators use it to prepare the monthly Modelo 4 or the online INSS submission.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/inss_angola_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`inss_angola_remittance.js`) defines three required filters and fills **Company** with your default company when it is a Angolan company, otherwise with the first Angolan company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Angola company only (`country = "Angola"`). Auto-filled on load. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| INSS No | `ao_inss_no` | Data | Angola INSS registration number from `tabEmployee.ao_inss_no` (custom field). |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Employee (3%) | `inss_employee` | Currency | Employee INSS contribution at 3% of gross pay. |
| Employer (8%) | `inss_employer` | Currency | Employer INSS contribution at 8% of gross pay. |
| Total (11%) | `total_inss` | Currency | `inss_employee + inss_employer`, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) joined with `tabEmployee` (for `ao_inss_no`), then calls `fetch_component_amounts()` for:

```
INSS Employee AO → inss_employee  (employee 3% contribution)
INSS Employer AO → inss_employer  (employer 8% contribution)
```

`total_inss = inss_employee + inss_employer` is computed per row in Python.

## Screenshot

![INSS Angola Remittance report showing 5 employees for March 2026](../images/inss-angola-remittance-01-report.png)

The sample company for Angola has 5 submitted salary slips for March 2026. The **INSS No** column is blank because the `ao_inss_no` custom field was not populated in the demo data.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Schedule via **Report Subscription** at month end for the payroll team.

## Country page

See [Angola](../countries/angola.md) for INSS rate schedule, income ceiling, and statutory references.
