---
title: Egypt Social Insurance Remittance
order: 290
---

The **Egypt Social Insurance Remittance** report lists all five social insurance and health insurance deduction components per employee for remittance to the National Organisation for Social Insurance (NOSI). Like the [Egypt Income Tax Return](egypt-income-tax-return.md), it produces one row per component per payroll period (not one row per employee), so a single employee appears on up to five rows per period.

![Egypt Social Insurance Remittance report — no employees in sandbox](../images/egypt-social-insurance-remittance-01-report.png)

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
| Component | `component` | Data | Name of the social insurance component (see list below). |
| Amount | `amount` | Currency | Component amount from `tabSalary Detail`. |
| Month | `month` | Data | `YYYY-MM` formatted from `ss.end_date`. |

**Components included** (one row per component per payroll period):
- `Social Insurance Employee` — employee social insurance contribution (11 % of `min(gross, ceiling)`)
- `Social Insurance Employer` — employer social insurance contribution (18.75 % of `min(gross, ceiling)`)
- `Health Insurance Employee` — employee health insurance (1 % of gross, uncapped)
- `Health Insurance Employer` — employer health insurance (3.25 % of gross, uncapped)
- `Martyrs Fund` — employee martyrs fund levy (0.05 % of gross)

A totals row sums the `amount` column across all components.

## Calculation

```
Social insurance ceiling = social_insurance_ceiling setting  (default EGP 16,700/month)
base = min(gross_pay, ceiling)

Social Insurance Employee = base × social_insurance_employee_rate  (default 11 %)
Social Insurance Employer = base × social_insurance_employer_rate  (default 18.75 %)
Health Insurance Employee = gross_pay × health_insurance_employee_rate  (default 1 %)
Health Insurance Employer = gross_pay × health_insurance_employer_rate  (default 3.25 %)
Martyrs Fund              = gross_pay × 0.0005  (hardcoded 0.05 %)
```

All configurable rates and the ceiling are set in **Egypt Payroll Settings**. The report queries `tabSalary Detail` filtering for the five component names and joins to `tabSalary Slip`.

## Export and scheduling

Export to Excel for the NOSI monthly social insurance declaration. Contributions are due by the 15th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Egypt country page](../countries/egypt.md)
- [Egypt Income Tax Return](egypt-income-tax-return.md)
