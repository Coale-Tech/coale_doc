---
title: Sudan NSIF Remittance
order: 1020
---

The **Sudan NSIF Remittance** report lists employee and employer National Social Insurance Fund (NSIF) contributions for the selected Sudan company and pay period.

## Who uses it

- HR Managers and HR Users preparing the monthly NSIF payment schedule for Sudan.
- Payroll accountants reconciling social insurance deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Sudan company only (`get_query` restricts to `country = "Sudan"`). On load the report keeps your default company when it is a Sudan company; otherwise it selects the first Sudan company. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in SDG. |
| **NSIF Employee** | `nsif_emp` | Currency | Amount of the `NSIF Employee` component. |
| **NSIF Employer** | `nsif_empr` | Currency | Amount of the `NSIF Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
nsif_base     = min(gross_pay, nsif_ceiling)   # Ceiling: SDG 100,000/month (default)
nsif_employee = nsif_base × 8%                 # Default employee rate
nsif_employer = nsif_base × 17%                # Default employer rate
```

Rates are read from **Sudan Payroll Settings** (`nsif_employee_rate`, `nsif_employer_rate`, `nsif_ceiling`). The default rates are best estimates: the calculator code notes limited rate data reliability due to the ongoing conflict situation. Verify current NSIF rates with the competent authority before configuring.

> **Unverified:** No salary slips for a Sudan company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sudan NSIF Remittance showing five employees with zero NSIF deductions — no Sudan company is configured on this site](../images/sudan-nsif-remittance-01-report.png)

The company filter is restricted to Sudan companies (`get_query: { country: "Sudan" }`). No Sudan company is configured on this sandbox site, so the report returns "Nothing to show". When a Sudan company is added and payroll is run, the relevant components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sudan](../countries/sudan.md) — NSIF rates, PIT
- [Sudan PIT Return](sudan-pit-return.md) — income tax return
