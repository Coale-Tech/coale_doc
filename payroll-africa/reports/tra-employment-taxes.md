---
title: TRA Employment Taxes
order: 1060
---

The **TRA Employment Taxes** report is the primary monthly return for the Tanzania Revenue Authority (TRA). It consolidates all employer employment-tax obligations in a single view: NSSF deduction, taxable income, PAYE, Skills Development Levy (SDL), and Workers' Compensation Fund (WCF).

## Who uses it

- HR Managers and HR Users preparing the monthly TRA return for Tanzania.
- Payroll accountants verifying all Tanzania employment taxes in one place.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Tanzania company only (`get_query` restricts to `country = "Tanzania"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **TIN** | `tz_tin` | Data | Employee custom field `tz_tin` (TRA Tax Identification Number). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| **NSSF Employee (10%)** | `nssf_employee` | Currency | Amount of the `NSSF Employee TZ` component. |
| **Taxable Income** | `taxable_income` | Currency | `gross_pay − nssf_employee`. NSSF is deductible for PAYE purposes. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE TZ` component. |
| **SDL (3.5%)** | `sdl` | Currency | Amount of the `SDL` component — Skills Development Levy charged on gross pay. |
| **WCF (0.5%)** | `wcf` | Currency | Amount of the `WCF` component — Workers' Compensation Fund contribution. |

A totals row is appended.

## How numbers are calculated

```python
nssf     = component('NSSF Employee TZ')    # 10% of gross
taxable  = gross_pay - nssf                 # NSSF deductible
paye     = component('PAYE TZ')
sdl      = component('SDL')                 # 3.5% of gross (employer)
wcf      = component('WCF')                 # 0.5% of gross (employer)
```

PAYE is computed on taxable income using progressive bands from **Tanzania PAYE Band** records. SDL (3.5 %) and WCF (0.5 %) are employer-borne levies on gross pay, read from **Tanzania Payroll Settings**.

**Sample data (March 2026, sample company for Tanzania):**

| Employee | Gross (TZS) | NSSF | Taxable | PAYE | SDL | WCF |
|---|---|---|---|---|---|---|
| HR-EMP-00021 | 1,200,000 | 120,000 | 1,080,000 | 308,233.33 | 42,000 | 6,000 |
| HR-EMP-00022 | 950,000 | 95,000 | 855,000 | 240,733.33 | 33,250 | 4,750 |


## Screenshot

![TRA Employment Taxes report showing five Tanzania employees for March 2026, with NSSF, taxable income, PAYE, SDL, and WCF columns](../images/tra-employment-taxes-01-report.png)

The sample company for Tanzania, March 2026. Five employees showing gross pay (TZS 400,000–1,200,000), NSSF Employee 10 %, taxable income, PAYE, SDL 3.5 %, and WCF 0.5 %.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Tanzania](../countries/tanzania.md) — TRA tax bands, SDL, WCF rates
- [NSSF Tanzania Remittance](nssf-tanzania-remittance.md) — NSSF schedule
