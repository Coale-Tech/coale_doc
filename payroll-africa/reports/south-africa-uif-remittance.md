---
title: South Africa UIF Remittance
order: 1000
---

The **South Africa UIF Remittance** report shows the monthly Unemployment Insurance Fund (UIF) employee, UIF employer, and Skills Development Levy (SDL) amounts per employee for the selected South Africa company and period. It supports the monthly EMP201 return.

## Who uses it

- HR Managers and HR Users preparing the monthly UIF and SDL remittance for South Africa.
- Payroll accountants reconciling employer contributions before SARS EMP201 submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | South Africa company only (`get_query` restricts to `country = "South Africa"`). On load the report keeps your default company when it is a South Africa company; otherwise it selects the first South Africa company. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Component** | `component` | Data | Deduction component name: `UIF Employee`, `UIF Employer`, or `SDL`. |
| **Amount** | `amount` | Currency | Contribution amount in ZAR. |
| **Month** | `month` | Data | Period in `YYYY-MM` format. |

The report emits one row per component per employee per period (up to 3 rows per employee if all three components have amounts). Results are ordered by `end_date`, `employee`, then `salary_component`.

## How numbers are calculated

```python
uif_ceiling  = ZAR 17,712/month                 # From South Africa Payroll Settings
uif_base     = min(gross_pay, uif_ceiling)
uif_employee = uif_base × 1%
uif_employer = uif_base × 1%
sdl          = gross_pay × 1%                   # If sdl_applicable enabled in settings
```

UIF is 1 % from the employee and 1 % from the employer, each capped at ZAR 17,712/month gross. SDL is an employer-only levy of 1 % of gross (applicable if the company's annual payroll exceeds ZAR 500,000). Rates come from **South Africa Payroll Settings**.

> **Unverified:** No salary slips for a South Africa company exist on the sandbox site; values are derived from calculator source only.


## Screenshot

![South Africa UIF Remittance showing "Nothing to show" — no South Africa company is configured on this site](../images/south-africa-uif-remittance-01-report.png)

The company filter is restricted to South Africa companies (`get_query: { country: "South Africa" }`). No South Africa company is configured on this sandbox site, so the report returns "Nothing to show". When a South Africa company is added and payroll is run, the relevant components will populate.
## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [South Africa](../countries/south-africa.md) — UIF ceiling, SDL threshold, PAYE
- [South Africa PAYE Remittance](south-africa-paye-remittance.md) — PAYE schedule
