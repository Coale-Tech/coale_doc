---
title: Tunisia IRPP Remittance
order: 1080
---

The **Tunisia IRPP Remittance** report shows each employee's professional deduction and Impôt sur le Revenu des Personnes Physiques (IRPP) for the selected Tunisia company and period. Use it to prepare the monthly IRPP remittance to the Direction Générale des Impôts (DGI) Tunisia.

## Who uses it

- HR Managers and HR Users preparing the monthly income-tax return for Tunisia.
- Payroll accountants reconciling IRPP deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Tunisia company only (`get_query` restricts to `country = "Tunisia"`). On load the report keeps your default company when it is a Tunisia company; otherwise it selects the first Tunisia company. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in TND. |
| **Professional Deduction (10%)** | `professional_deduction` | Currency | Calculated in the report as `min(gross_pay × 10%, TND 2,000/12)` — the monthly cap is TND 166.67 (annual cap TND 2,000). |
| **IRPP** | `irpp` | Currency | Amount of the `IRPP` salary component — progressive income tax. |

A totals row is appended.

## How numbers are calculated

```python
# In the report (not the calculator):
professional_deduction = min(gross_pay × 0.10, 2000.0 / 12)  # Monthly cap TND 166.67

# In the calculator:
cnss_employee  = gross_pay × 9.68%           # Code default (see CNSS report note)
irpp = progressive_irpp(gross_pay, cnss_employee)
# Steps:
# 1. Deduct CNSS employee from gross
# 2. Apply 10% professional expense deduction (annual cap TND 2,000)
# 3. Apply progressive IRPP brackets (8 brackets, 0%–40%, effective Jan 2025)
```

The report computes the professional deduction display column directly (for the submitted gross pay). The actual `IRPP` component amount is computed by the Tunisia calculator at payroll run time using the full multi-step method above. Rates and brackets come from **Tunisia Payroll Settings** and **Tunisia IRPP Band** records.

> **Unverified:** No salary slips for a Tunisia company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Tunisia IRPP Remittance showing five employees with zero IRPP — no Tunisia company is configured on this site](../images/tunisia-irpp-remittance-01-report.png)

The company filter is restricted to Tunisia companies (`get_query: { country: "Tunisia" }`). No Tunisia company is configured on this sandbox site, so the report returns "Nothing to show". When a Tunisia company is added and payroll is run, the relevant components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Tunisia](../countries/tunisia.md) — IRPP brackets, CNSS rates
- [Tunisia CNSS Remittance](tunisia-cnss-remittance.md) — social security schedule
