---
title: Eritrea NICE Remittance
order: 320
---

The **Eritrea NICE Remittance** report lists monthly contributions due to the National Insurance Corporation of Eritrea (NICE) for each employee — both the employee and employer shares.

![Eritrea NICE Remittance report — no employees in sandbox](../images/eritrea-nice-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Eritrea entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| NICE Employee | `nice_emp` | Currency | Salary component `NICE Employee`. |
| NICE Employer | `nice_empr` | Currency | Salary component `NICE Employer` (statistical). |

A totals row sums all currency columns.

## Calculation

```
NICE Employee = gross_pay × nice_employee_rate  (default 6 %)
NICE Employer = gross_pay × nice_employer_rate  (default 6 %)
```

No ceiling applies in the default calculator. Rates are configurable in **Eritrea Payroll Settings**.

> **Unverified:** Eritrea's economy is largely closed to independent data sources. NICE contribution rates and the income tax bands used by the companion PIT report are estimates based on the best available public records. Verify with the relevant ministry before going live.

## Export and scheduling

Export to Excel for the NICE monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Eritrea country page](../countries/eritrea.md)
- [Eritrea PIT Return](eritrea-pit-return.md)
