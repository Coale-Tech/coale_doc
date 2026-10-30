---
title: OBR PAYE Return
order: 300
---

The **OBR PAYE Return** report produces the monthly PAYE return for the Office Burundais des Recettes (OBR), Burundi's tax authority. It lists each employee's gross pay, INSS employee deduction, taxable income, and PAYE withheld.

## Who uses it

- HR Managers and HR Users preparing the monthly OBR PAYE return for Burundi.
- Payroll accountants verifying PAYE deductions before OBR submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Burundi company only (`get_query` restricts to `country = "Burundi"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **NIF** | `bi_nif` | Data | Employee custom field `bi_nif` (Numéro d'Identification Fiscale). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in BIF. |
| **INSS Employee (4%)** | `inss_employee` | Currency | Amount of the `INSS Employee BI` component. |
| **Taxable Income** | `taxable_income` | Currency | `gross_pay − inss_employee`. INSS is deductible for PAYE purposes. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE BI` component. |

A totals row is appended.

## How numbers are calculated

```python
inss_employee = component('INSS Employee BI')    # 4% of gross
taxable       = gross_pay - inss_employee        # INSS deductible
paye          = component('PAYE BI')
```

PAYE is computed on taxable income using progressive bands from **Burundi PAYE Band** records and any personal reliefs configured in **Burundi Payroll Settings**.

**Sample data (CoaleTech Burundi, March 2026):**

| Employee Name | Gross (BIF) | INSS 4 % | Taxable | PAYE |
|---|---|---|---|---|
| Janvier Ndayishimiye | 1,500,000 | 60,000 | 1,440,000 | 425,125 |
| Claudette Niyonkuru | 1,200,000 | 48,000 | 1,152,000 | 338,725 |
| Pacifique Bizimana | 800,000 | 32,000 | 768,000 | 223,525 |
| Odette Hakizimana | 600,000 | 24,000 | 576,000 | 165,925 |
| Aimable Niyongabo | 500,000 | 20,000 | 480,000 | 137,125 |
| **Total** | **4,600,000** | **184,000** | **4,416,000** | **1,290,425** |

> **Note:** `bi_nif` (NIF) is blank in the sample dataset; populate on each Employee record before OBR submission.

## Screenshot

![OBR PAYE Return showing five CoaleTech Burundi employees for March 2026 — INSS 4 %, taxable income, and PAYE](../images/obr-paye-return-01-report.png)

CoaleTech Burundi, March 2026. Five employees, gross BIF 500,000–1,500,000. INSS 4 % is deducted from gross to arrive at taxable income before PAYE is applied. NIF column is blank until populated on each Employee record.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Burundi](../countries/burundi.md) — PAYE bands, INSS rates
- [INSS Burundi Remittance](inss-burundi-remittance.md) — INSS schedule (PayReportsA)
