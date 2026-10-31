---
title: URA PAYE Return
order: 1090
---

The **URA PAYE Return** report produces the monthly PAYE return for submission to the Uganda Revenue Authority (URA). It lists gross employment income, the NSSF deduction, taxable income, and PAYE withheld for each employee.

## Who uses it

- HR Managers and HR Users preparing the monthly URA PAYE return.
- Payroll accountants verifying tax deductions before URA submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Uganda company only (`get_query` restricts to `country = "Uganda"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **TIN** | `ug_tin` | Data | Employee custom field `ug_tin` (URA Tax Identification Number). |
| **Gross Employment Income** | `gross_pay` | Currency | Total gross earnings from the salary slip. |
| **NSSF Employee (5%)** | `nssf_employee` | Currency | Amount of the `NSSF Employee UG` component — 5 % of gross. |
| **Taxable Income** | `taxable_income` | Currency | `gross_pay − nssf_employee`. NSSF is deductible in computing taxable employment income. |
| **PAYE Tax** | `paye` | Currency | Amount of the `PAYE UG` component. |

A totals row is appended.

## How numbers are calculated

```python
nssf     = component('NSSF Employee UG')     # 5% of gross
taxable  = gross_pay - nssf                  # NSSF is deductible
paye     = component('PAYE UG')
```

The Uganda calculator applies progressive PAYE bands from **Uganda PAYE Band** records to the taxable income (after NSSF deduction). Monthly personal relief and any other allowances configured in **Uganda Payroll Settings** are applied before computing PAYE.

**Sample data (March 2026, sample company for Uganda):**

| Employee | Gross (UGX) | NSSF 5 % | Taxable | PAYE |
|---|---|---|---|---|
| HR-EMP-00006 | 4,000,000 | 200,000 | 3,800,000 | 1,041,999.40 |
| HR-EMP-00007 | 3,000,000 | 150,000 | 2,850,000 | 756,999.40 |

> **Note:** `ug_tin` is null in the sample dataset; populate this on each Employee record before URA submission.


## Screenshot

![URA PAYE Return showing five Uganda employees for March 2026, with NSSF 5 %, taxable income, and PAYE Tax columns](../images/ura-paye-return-01-report.png)

The sample company for Uganda, March 2026. Five employees showing gross employment income (UGX 1,500,000–4,000,000), NSSF Employee 5 %, taxable income after NSSF deduction, and PAYE Tax computed on taxable income. TIN is blank until populated on each Employee record.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Uganda](../countries/uganda.md) — PAYE bands, NSSF rates
- [NSSF Uganda Remittance](nssf-uganda-remittance.md) — NSSF schedule
