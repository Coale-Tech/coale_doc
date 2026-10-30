---
title: Cabo Verde INPS Remittance
order: 130
---

The **Cabo Verde INPS Remittance** report lists monthly social security contributions due to the Instituto Nacional de Previdência Social (INPS) of Cabo Verde for each employee. It shows both the employee share (default 8.5 %) and the employer share (default 16 %) of the capped contribution base.

![Cabo Verde INPS Remittance report — no employees in sandbox](../images/cabo-verde-inps-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Cabo Verde entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| INPS Employee | `inps_emp` | Currency | Salary component `INPS Employee`. |
| INPS Employer | `inps_empr` | Currency | Salary component `INPS Employer` (statistical). |

A totals row sums all currency columns.

## Calculation

```
INPS ceiling      = inps_ceiling setting  (default CVE 80,000/month)
contribution_base = min(gross_pay, INPS ceiling)

INPS Employee = contribution_base × inps_employee_rate  (default 8.5 %)
INPS Employer = contribution_base × inps_employer_rate  (default 16 %)
```

The `CaboVerdeCalculator` (source: `payroll_africa/calculators/cabo_verde.py`) also computes a `Work Injury Insurance` employer component (2–6 % by risk class, not capped) that does not appear in this report. All rates and the ceiling are configurable in **Cabo Verde Payroll Settings**.

## Export and scheduling

Export to Excel for the INPS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Cabo Verde country page](../countries/cabo-verde.md)
- [Cabo Verde IRPC Return](cabo-verde-irpc-return.md)
