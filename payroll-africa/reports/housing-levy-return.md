---
title: Housing Levy Return
order: 480
---

The **Housing Levy Return** report lists each employee's National Housing Development Fund (NHDFC) levy deductions for the chosen payroll period in Kenya. It shows the employee levy (1.5% of gross), employer levy (1.5% of gross), and their combined total. Payroll administrators submit this data to the Kenya Revenue Authority (KRA) alongside the housing levy remittance.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/housing_levy_return/`. Script Report. Roles: **HR User**, **HR Manager**.

The report's JavaScript file (`housing_levy_return.js`) defines three required filters and fills the **Company** field with your default company when it is a Kenyan company, otherwise with the first Kenyan company. If that company is not your active payroll company, set the **Company** filter manually before running the report.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Must be a Kenya company (`country = "Kenya"`). Filled on load with your default company if it is a Kenya company, else the first Kenya company. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| National ID | `national_id` | Data | `national_id` from `tabEmployee`. Blank when the custom field has not been populated on the employee record. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Employee Levy | `employee_levy` | Currency | Employee Housing Levy deduction (`Housing Levy` component). |
| Employer Levy | `employer_levy` | Currency | Employer Housing Levy contribution (`Employer Housing Levy` component). |
| Total Levy | `total_levy` | Currency | Sum of employee levy and employer levy, computed in Python. |

## How numbers are calculated

The report joins `tabSalary Slip` with `tabEmployee` via a `LEFT JOIN` and calls `fetch_component_amounts()` to look up:

```
Housing Levy          → employee_levy
Employer Housing Levy → employer_levy
```

`total_levy = employee_levy + employer_levy` is computed in Python per row.

The `national_id` field is a custom field created by the app's setup routine. To avoid a crash on installations where the migration has not yet run, the report calls `frappe.db.has_column("Employee", "national_id")` before adding the column to the SQL `SELECT`. If the column is absent the query substitutes an empty string and the National ID column remains blank without raising an error.

## Screenshot

![Housing Levy Return — CoaleTech Kenya, February 2026, five employee rows with levy amounts](../images/housing-levy-return-01-report.png)

## Sample data

Captured for CoaleTech Kenya, pay period 01 Feb 2026 – 28 Feb 2026:

| Employee Name | Gross Pay (KES) | Employee Levy | Employer Levy | Total Levy |
|---|---|---|---|---|
| James Mwangi | 150,000 | 2,250 | 2,250 | 4,500 |
| Grace Ochieng | 120,000 | 1,800 | 1,800 | 3,600 |
| Peter Kamau | 80,000 | 1,200 | 1,200 | 2,400 |
| Mary Wanjiku | 60,000 | 900 | 900 | 1,800 |
| David Oduor | 50,000 | 750 | 750 | 1,500 |
| **Total** | **460,000** | **6,900** | **6,900** | **13,800** |

Employee levy and employer levy are each 1.5 % of gross pay (KES 50 minimum per month under the NHDFC Act). The National ID column is blank in this sample because the `national_id` custom field has not been populated on these employee records.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Schedule a monthly subscription timed to the KRA Housing Levy submission deadline.

## Country page

See [Kenya](../countries/kenya.md) for Housing Levy rates, statutory references, and ceiling amounts.
