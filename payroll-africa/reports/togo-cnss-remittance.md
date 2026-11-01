---
title: Togo CNSS Remittance
order: 1040
---

The **Togo CNSS Remittance** report lists employee and employer CNSS (Caisse Nationale de Sécurité Sociale) contributions for the selected Togo company and pay period. Use it to prepare the monthly CNSS remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly CNSS payment schedule for Togo.
- Payroll accountants reconciling social security deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Togo company only (`get_query` restricts to `country = "Togo"`). On load the report keeps your default company when it is a Togo company; otherwise it selects the first Togo company. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in XOF. |
| **CNSS Employee** | `cnss_emp` | Currency | Amount of the `CNSS Employee` component — pension (4 % of capped base). |
| **CNSS Employer** | `cnss_empr` | Currency | Amount of the `CNSS Employer` component — pension + family + work injury (17.5 %). |

A totals row is appended.

## How numbers are calculated

```python
cnss_ceiling  = XOF 500,000/month (default, 8× SMIG)  # From Togo Payroll Settings
cnss_base     = min(gross_pay, cnss_ceiling)
cnss_employee = cnss_base × 4%     # Pension only
cnss_employer = cnss_base × 17.5%  # Pension 12.5% + Family 3% + Work Injury 2%
```

The employee contributes 4 % (pension only); the employer contributes 17.5 % (breakdown: pensions 12.5 %, family allowances 3 %, work injury 2 %) as per CNSS Togo rules. Rates and ceiling are read from **Togo Payroll Settings**.

> **Note:** Togo also has INAM (Institut National d'Assurance Maladie) health insurance contributions (5 % employee, 5 % employer) added in Decree 2023-096/PR. These appear as separate components (`INAM Employee`, `INAM Employer`) in the salary slip but are not included in this report; they appear in the full PIT return alongside CNSS.

> **Unverified:** No salary slips for a Togo company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Togo CNSS Remittance showing five employees with zero CNSS amounts — no Togo company is configured on this site](../images/togo-cnss-remittance-01-report.png)

The company filter is restricted to Togo companies (`get_query: { country: "Togo" }`). No Togo company is configured on this sandbox site, so the report returns "Nothing to show". When a Togo company is added and payroll is run, the relevant components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Togo](../countries/togo.md) — CNSS rates, INAM, PIT
- [Togo PIT Return](togo-pit-return.md) — income tax return
