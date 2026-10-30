---
title: Ethiopia PIT Remittance
order: 370
---

The **Ethiopia PIT Remittance** report lists the Personal Income Tax (PIT) withheld per employee each month for remittance to the Ethiopian Tax Authority. It also shows the employee pension deduction and the resulting taxable income.

![Ethiopia PIT Remittance report — no employees in sandbox](../images/ethiopia-pit-remittance-01-report.png)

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
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| Pension Employee (7%) | `pension_employee` | Currency | Salary component `Pension Employee` — deducted before PIT. |
| Taxable Income | `taxable_income` | Currency | `gross_pay − pension_employee`. |
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |

A totals row sums all currency columns.

## Calculation

```
Pension Employee = min(basic_pay, pension_ceiling) × 7 %  (default ceiling ETB 15,000)
taxable_income   = gross_pay − Pension Employee

Monthly PIT bands (ETB, effective July 2025):
  0 − 2,000      : 0 %
  2,001 − 4,000  : 15 %
  4,001 − 7,000  : 20 %
  7,001 − 10,000 : 25 %
  10,001 − 14,000: 30 %
  > 14,000       : 35 %

PIT applied directly on monthly taxable income (not annualised)
```

The `EthiopiaCalculator` (source: `payroll_africa/calculators/ethiopia.py`) applies monthly progressive bands; the result is stored as salary component `PIT`. Configurable pit_bands (in **Ethiopia Payroll Settings**) take precedence over the hardcoded fallback. Reference: Income Tax Proclamation 1395/2025.

## Export and scheduling

Export to Excel for the monthly income tax withholding return. Ethiopia PIT is due by the end of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Ethiopia country page](../countries/ethiopia.md)
- [Ethiopia Pension Remittance](ethiopia-pension-remittance.md)
