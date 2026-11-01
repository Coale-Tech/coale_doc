---
title: Ethiopia Pension Remittance
order: 360
---

The **Ethiopia Pension Remittance** report lists monthly pension contributions due to the Private Organisation Employees Social Security Agency (POESSA) for each employee, showing the employee share (7 %), the employer share (11 %), and the combined total for the remittance schedule.

![Ethiopia Pension Remittance — Basic Pay column populated from earnings component](../images/ethiopia-pension-remittance-01-report.png)

Sample data uses Uganda employees; Pension Employee and Pension Employer show 0.00 because no Ethiopia pension salary structure is assigned to them. In production, filter to the Ethiopia entity and the pension columns will reflect calculated contributions.

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Ethiopia entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Basic Pay | `basic_pay` | Currency | The `Basic Salary` earnings component amount, fetched via `fetch_component_amounts`; pension is computed on basic salary, not gross. |
| Pension Employee (7%) | `pension_employee` | Currency | Salary component `Pension Employee`. |
| Pension Employer (11%) | `pension_employer` | Currency | Salary component `Pension Employer` (statistical). |
| Total Pension | `total_pension` | Currency | `pension_employee + pension_employer`. |

A totals row sums all currency columns.

## Calculation

```
pension_ceiling  = pension_ceiling setting  (default ETB 15,000/month)
pension_base     = min(basic_pay, pension_ceiling)

Pension Employee = pension_base × pension_employee_rate  (default 7 %)
Pension Employer = pension_base × pension_employer_rate  (default 11 %)
Total Pension    = Pension Employee + Pension Employer
```

Ethiopia pension is applied to **basic salary** (the `Basic Salary` earnings component, fetched via `fetch_component_amounts`), not to gross pay. The ceiling (ETB 15,000) and rates are configurable in **Ethiopia Payroll Settings**. Reference: Income Tax Proclamation No. 286/2002 as amended by Proclamation 1395/2025.

## Export and scheduling

Export to Excel for the POESSA monthly pension remittance schedule.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Ethiopia country page](../countries/ethiopia.md)
- [Ethiopia PIT Remittance](ethiopia-pit-remittance.md)
