---
title: ZRA P11 PAYE Return
order: 1120
---

The **ZRA P11 PAYE Return** report produces the P11 monthly PAYE return for the Zambia Revenue Authority (ZRA). It lists each employee's gross pay, NAPSA deduction, taxable income, and PAYE withheld — the fields required for the ZRA P11 submission.

## Who uses it

- HR Managers and HR Users preparing the P11 return for ZRA.
- Payroll accountants verifying PAYE amounts before remittance.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Zambia company only (`get_query` restricts to `country = "Zambia"`). |
| **From Date** | Date | ✓ | Start of pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **TPIN** | `zm_tpin` | Data | Employee custom field `zm_tpin` (ZRA Taxpayer Identification Number). Null until populated on the Employee record. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| **NAPSA Deduction** | `napsa_deduction` | Currency | Amount of the `NAPSA Employee ZM` component from the salary slip. |
| **Taxable Income** | `taxable_income` | Currency | Equals `gross_pay` in this report. As of 2025, NAPSA contributions are **no longer deductible** for PAYE purposes under Zambian law; the code sets `taxable_income = flt(row.gross_pay)` explicitly. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE ZM` salary component. |

A totals row is appended.

## How numbers are calculated

```python
# From zra_p11_paye_return.py
napsa  = component_amount('NAPSA Employee ZM')
taxable = gross_pay          # NAPSA no longer deductible (2025+)
paye   = component_amount('PAYE ZM')
```

The PAYE calculation is performed by the Zambia calculator using progressive income-tax bands defined in **Zambia PAYE Band** DocType records. The calculator applies the bands to `gross_pay` (not `gross_pay − NAPSA`) since the 2025 Zambia tax change removed NAPSA as an allowable deduction.

**Sample data (March 2026, sample company for Zambia):**

| Employee | Gross (ZMW) | NAPSA | Taxable | PAYE |
|---|---|---|---|---|
| HR-EMP-00031 | 25,000 | 427.05 | 25,000 | 6,420.98 |
| HR-EMP-00032 | 20,000 | 427.05 | 20,000 | 4,570.98 |

## Screenshot

![ZRA P11 PAYE Return showing five Zambia employees for March 2026 — NAPSA deduction, taxable income equal to gross pay, and PAYE](../images/zra-p11-paye-return-01-report.png)

The sample company for Zambia, March 2026. Five employees showing gross pay (ZMW 8,000–25,000), NAPSA deduction (capped at ZMW 427.05 for gross above the ceiling), taxable income equal to gross pay (NAPSA no longer deductible as at 2025), and PAYE. TPIN is blank until populated on each Employee record.


## Export and scheduling

Use **Actions → Export** to download to Excel (P11 format). Configure an **Auto Email Report** for automated delivery.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Zambia](../countries/zambia.md) — PAYE bands, NAPSA ceiling, tax changes
- [NAPSA Remittance](napsa-remittance.md) — pension schedule
- [NHIMA Remittance](nhima-remittance.md) — health insurance schedule
