---
title: South Africa PAYE Remittance
order: 990
---

The **South Africa PAYE Remittance** report shows the monthly PAYE deducted per employee for the selected South Africa company and period. It is designed for the monthly EMP201 / IRP5 reconciliation and remittance to the South African Revenue Service (SARS).

## Who uses it

- HR Managers and HR Users preparing the monthly PAYE remittance for South Africa.
- Payroll accountants reconciling PAYE before EMP201 submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | South Africa company only (`get_query` restricts to `country = "South Africa"`). On load the report keeps your default company when it is a South Africa company; otherwise it selects the first South Africa company. |
| **From Date** | Date | ✓ | Start of pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Component** | `component` | Data | Always `PAYE` — the deduction component name. |
| **Amount** | `amount` | Currency | PAYE deducted for the period in ZAR. |
| **Month** | `month` | Data | Period in `YYYY-MM` format (from `DATE_FORMAT(ss.end_date, '%Y-%m')`). |

> **Note:** This report renders one row per employee per period rather than pivoting across months. Use the **UIF Remittance** report for UIF and SDL data.

## How numbers are calculated

```python
# South Africa calculator
uif_employee    = min(gross_pay, 17712) × 1%    # UIF ceiling ZAR 17,712/month
taxable_annual  = (gross_pay - uif_employee) × 12
paye_monthly    = progressive_paye(taxable_annual) / 12 - rebate / 12
# Rebates: Primary ZAR 17,235; Secondary ZAR 9,444 (65+); Tertiary ZAR 3,145 (75+)
# Tax thresholds: Under 65 ZAR 95,750; 65–74 ZAR 148,217; 75+ ZAR 165,689 (2024/2025 tax year)
```

PAYE is computed annually on taxable income (gross minus employee UIF) then converted to a monthly amount. Progressive SARS bands (18 %–45 %) are applied after subtracting age-based tax rebates. Rates are read from **South Africa Payroll Settings**.

> **Unverified:** No salary slips for a South Africa company exist on the sandbox site; values are derived from calculator source only.


## Screenshot

![South Africa PAYE Remittance — the report runs with no data because no South Africa company is configured on this site](../images/south-africa-paye-remittance-01-report.png)

The company filter is restricted to South Africa companies. No South Africa company is configured
on this sandbox site, so the report returns "Nothing to show". When a South Africa company is added
and payroll is run, each employee's monthly PAYE deduction will appear here.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV for SARS e-Filing.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [South Africa](../countries/south-africa.md) — PAYE bands, rebates, thresholds
- [South Africa UIF Remittance](south-africa-uif-remittance.md) — UIF and SDL schedule
