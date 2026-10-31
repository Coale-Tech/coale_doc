---
title: RRA Unified Declaration
order: 900
---

The **RRA Unified Declaration** report is the Rwanda Revenue Authority (RRA) combined monthly return. It lists all RSSB (Rwanda Social Security Board) contributions and PAYE on a single line per employee, matching the format of the RRA e-Declaration system.

## Who uses it

- HR Managers and HR Users preparing the monthly RRA e-Declaration for Rwanda.
- Payroll accountants verifying RSSB and PAYE totals before online submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Rwanda company only (`get_query` restricts to `country = "Rwanda"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **TIN** | `rw_tin` | Data | Employee custom field `rw_tin` (RRA Tax Identification Number). |
| **SSN** | `rw_ssn` | Data | Employee custom field `rw_ssn` (RSSB Social Security Number). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| **Pension Emp (6%)** | `pension_employee` | Currency | `Pension Employee RW` — employee pension contribution. |
| **Taxable Income** | `taxable_income` | Currency | `gross_pay − pension_employee`. Pension is deductible for PAYE. |
| **PAYE** | `paye` | Currency | `PAYE RW` component. |
| **Pension Er (6%)** | `pension_employer` | Currency | `Pension Employer RW` — employer pension contribution. |
| **Maternity Emp (0.3%)** | `maternity_employee` | Currency | `Maternity Employee RW`. |
| **Maternity Er (0.3%)** | `maternity_employer` | Currency | `Maternity Employer RW`. |
| **CBHI (0.5%)** | `cbhi` | Currency | `CBHI RW` — Community-Based Health Insurance employee contribution. |
| **Occ. Hazards (2%)** | `occupational_hazards` | Currency | `Occupational Hazards RW` — employer contribution. |
| **Total RSSB** | `total_rssb` | Currency | Sum of all RSSB components excluding PAYE: `pension_employee + pension_employer + maternity_employee + maternity_employer + cbhi + occupational_hazards`. |

A totals row is appended.

## How numbers are calculated

```python
pension_employee   = component('Pension Employee RW')      # 6% of gross
pension_employer   = component('Pension Employer RW')      # 6% of gross
maternity_employee = component('Maternity Employee RW')    # 0.3% of gross
maternity_employer = component('Maternity Employer RW')    # 0.3% of gross
cbhi               = component('CBHI RW')                  # 0.5% of gross
occupational_haz   = component('Occupational Hazards RW')  # 2% of gross (employer)
paye               = component('PAYE RW')
taxable_income     = gross_pay - pension_employee          # pension deductible
total_rssb         = sum of all RSSB items (excluding paye)
```

PAYE is calculated on taxable income using progressive bands from **Rwanda PAYE Band** records after any allowances configured in **Rwanda Payroll Settings**.

**Sample data (March 2026, sample company for Rwanda):**

| Employee | Gross (RWF) | Pension E | CBHI | Occ.Haz | PAYE | Total RSSB |
|---|---|---|---|---|---|---|
| HR-EMP-00026 | 800,000 | 48,000 | 4,000 | 16,000 | 222,300 | 120,800 |
| HR-EMP-00027 | 600,000 | 36,000 | 3,000 | 12,000 | 165,900 | 90,600 |

> **Note:** `rw_tin` and `rw_ssn` are null in the sample dataset.

## Screenshot

![RRA Unified Declaration showing 5 Rwanda employees for March 2026](../images/rra-unified-declaration-01-report.png)

The sample Rwanda company has 5 submitted salary slips for March 2026. All RSSB columns are populated. The TIN and SSN columns are blank because `rw_tin` and `rw_ssn` were not populated in the demo data.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV for RRA e-Declaration upload.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Rwanda](../countries/rwanda.md) — RSSB rates, PAYE bands
