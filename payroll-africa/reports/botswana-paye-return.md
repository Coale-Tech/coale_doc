---
title: Botswana PAYE Return
order: 100
---

The **Botswana PAYE Return** report lists Pay As You Earn (PAYE) income tax withheld per employee for monthly remittance to the Botswana Unified Revenue Service (BURS). Botswana has no mandatory national social security scheme; PAYE is the sole statutory payroll deduction.

![Botswana PAYE Return report — no employees in sandbox](../images/botswana-paye-return-01-report.png)

The sample site has no Botswana employees. The report renders cleanly with no rows when no submitted slips exist for the period.

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Botswana entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PAYE | `paye` | Currency | Salary component `PAYE` — PAYE withheld for the period. |

A totals row sums currency columns.

## Calculation

```
Annual income = gross_pay × 12

PAYE annual bands (BWP, 2025/2026 tax year):
  0 − 48,000        : 0 %
  48,001 − 84,000   : 5 %
  84,001 − 120,000  : 12.5 %
  120,001 − 156,000 : 18.75 %
  156,001 − 192,000 : 25 %
  Over 192,000      : 26.5 %

Monthly PAYE = annual_PAYE / 12
```

The `BotswanaCalculator` (source: `payroll_africa/calculators/botswana.py`) applies annual bands and divides by 12 for the monthly instalment. A configurable `tax_free_threshold` (default BWP 48,000/year) offsets the lowest band. Settings bands (`paye_bands`) take precedence over the hardcoded fallback when configured in **Botswana Payroll Settings**.

The report reads the `PAYE` salary component directly from `tabSalary Detail` via `fetch_component_amounts`.

## Export and scheduling

Export to Excel for BURS monthly PAYE return. Tax year: 1 July – 30 June.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Botswana country page](../countries/botswana.md)
- [Botswana BPF Remittance](botswana-bpf-remittance.md) — occupational pension fund (not yet registered)
