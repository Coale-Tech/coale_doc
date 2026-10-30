---
title: Egypt Income Tax Return
order: 280
---

The **Egypt Income Tax Return** report lists the `Income Tax` (salary component) withheld per employee per payroll period for remittance to the Egyptian Tax Authority (ETA). Unlike the standard country report pattern (one row per employee), this report produces **one row per income tax deduction entry**, which means a single employee who was paid in multiple periods within the filter range appears on multiple rows — one per `end_date` month.

![Egypt Income Tax Return report — no employees in sandbox](../images/egypt-income-tax-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Egypt entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Component | `component` | Data | Always `Income Tax` (the salary component name). |
| Amount | `amount` | Currency | Income tax withheld amount from `tabSalary Detail`. |
| Month | `month` | Data | `YYYY-MM` formatted from `ss.end_date`. |

A totals row sums the `amount` column.

## Calculation

```
Income Tax = progressive_annual_tax / 12

Annual taxable income = annual_gross
                       − social_insurance_employee × 12
                       − health_insurance_employee × 12
                       − martyrs_fund × 12
                       − personal_exemption       (default EGP 20,000/year)
                       − dependent_deduction       (EGP 3,000 × min(dependents, 3))

ETA annual bands (EGP, Law 7/2024):
  0 − 40,000         : 0 %
  40,001 − 55,000    : 10 %
  55,001 − 70,000    : 15 %
  70,001 − 200,000   : 20 %
  200,001 − 400,000  : 22.5 %
  400,001 − 1,200,000: 25 %
  > 1,200,000        : 27.5 %
```

The `EgyptCalculator` (source: `payroll_africa/calculators/egypt.py`) computes the monthly income tax instalment. Exemption, dependent deduction, and band rates are configurable in **Egypt Payroll Settings**.

The report queries `tabSalary Detail` directly, filtering for `salary_component = 'Income Tax'` and `parentfield = 'deductions'`. It joins to `tabSalary Slip` for employee name and date.

## Export and scheduling

Export to Excel for ETA monthly withholding declaration. The deadline is typically the last day of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Egypt country page](../countries/egypt.md)
- [Egypt Social Insurance Remittance](egypt-social-insurance-remittance.md)
