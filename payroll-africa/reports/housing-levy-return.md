---
title: Housing Levy Return
order: 480
---

The **Housing Levy Return** report lists each employee's National Housing Development Fund (NHDFC) levy deductions for the chosen payroll period in Kenya. It shows the employee levy (1.5% of gross), employer levy (1.5% of gross), and their combined total. Payroll administrators submit this data to the Kenya Revenue Authority (KRA) alongside the housing levy remittance.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/housing_levy_return/`. Script Report. Roles: **HR User**, **HR Manager**.

The report's JavaScript file (`housing_levy_return.js`) defines three required filters and auto-populates the **Company** field from the first Kenyan company on page load.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Must be a Kenya company (`country = "Kenya"`). Auto-filled on load from the first matching company. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| National ID | `national_id` | Data | `e.national_id` from `tabEmployee`. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Employee Levy | `employee_levy` | Currency | Employee Housing Levy deduction (`Housing Levy` component). |
| Employer Levy | `employer_levy` | Currency | Employer Housing Levy contribution (`Employer Housing Levy` component). |
| Total Levy | `total_levy` | Currency | Sum of employee levy and employer levy, computed in Python. |

## How numbers are calculated

The report joins `tabSalary Slip` with `tabEmployee` to fetch `national_id`, then calls `fetch_component_amounts()` for:

```
Housing Levy          → employee_levy
Employer Housing Levy → employer_levy
```

`total_levy = employee_levy + employer_levy` is computed in Python per row.

## Known issue — runtime error on this site

> **Bug:** When run on this site the report raises a server error:

![Housing Levy Return error dialog — "Unknown column 'e.national_id' in 'SELECT'"](../images/housing-levy-return-01-report.png)

*Server error dialog shown when the report is run on this site. The `national_id` column is missing from `tabEmployee`.*

> ```
> MySQLdb.OperationalError: (1054, "Unknown column 'e.national_id' in 'SELECT'")
> Possible source of error: payroll_africa (app)
> ```
> **Location:** `housing_levy_return.py`, SQL query `SELECT ... e.national_id ...`. The `tabEmployee` table does not have a `national_id` column on this installation. The column is referenced in the report but is not added as a custom field via `custom_field.json` fixtures. To resolve, either add a custom field `national_id` (Data) to the Employee DocType, or remove the `e.national_id` reference from the SQL query and `get_columns()`.

## Export and scheduling

Once the bug above is resolved, use **Actions → Export** for CSV or Excel. Schedule a monthly subscription timed to the KRA Housing Levy submission deadline.

## Country page

See [Kenya](../countries/kenya.md) for Housing Levy rates, statutory references, and ceiling amounts.
