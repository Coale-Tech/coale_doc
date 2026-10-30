---
title: Algeria CNAS Remittance
order: 50
---

The **Algeria CNAS Remittance** report lists the monthly social security contributions due to the Caisse Nationale des Assurances Sociales des travailleurs salariés (CNAS) for each employee. It shows both the employee share (9 % of gross) and the employer share (~26 % of gross) for reconciliation with the D10 declaration submitted to CNAS.

![Algeria CNAS Remittance report — no employees in sandbox](../images/algeria-cnas-remittance-01-report.png)

The sample site has no Algeria employees. The report renders cleanly with no rows when no submitted salary slips are present.

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Algeria entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| CNAS Employee | `cnas_employee` | Currency | Salary component `CNAS Employee` — employee's CNAS contribution. |
| CNAS Employer | `cnas_employer` | Currency | Salary component `CNAS Employer` — employer's CNAS contribution (statistical component). |

A totals row sums all currency columns.

## Calculation

```
CNAS Employee = gross_pay × cnas_employee_rate   (default 9 %)
CNAS Employer = gross_pay × cnas_employer_rate   (default 26 %)
```

Both rates are configurable in **Algeria Payroll Settings** (`cnas_employee_rate`, `cnas_employer_rate`). CNAS is computed on uncapped gross pay (no ceiling in the default calculator). The `AlgeriaCalculator` stores the result as salary components `CNAS Employee` and `CNAS Employer`; the report batch-fetches both from `tabSalary Detail`.

## Export and scheduling

Export to Excel for the CNAS D10 monthly declaration. CNAS contributions are due by the 30th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Algeria country page](../countries/algeria.md)
- [Algeria PIT Return](algeria-pit-return.md)
