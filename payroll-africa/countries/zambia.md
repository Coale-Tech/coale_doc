---
title: Zambia
order: 530
---

The Zambia module covers NAPSA (National Pension Scheme Authority) and NHIMA (National Health Insurance Management Authority) contributions. PAYE income tax is computed separately by the HRMS income-tax-slab engine using the **Zambia PAYE 2025** slab. Currency is **ZMW** (Zambian Kwacha). Statutory authorities: Zambia Revenue Authority (ZRA), NAPSA, NHIMA.

![Zambia Payroll Settings form](../images/zambia-settings-01-form.png)

## Settings

Navigate to **Zambia Payroll Settings** (`/app/zambia-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Zambia**. |
| **NAPSA Employee Rate** | `napsa_employee_rate` | Percent | NAPSA employee rate (% of capped gross). Default **5 %**. |
| **NAPSA Employer Rate** | `napsa_employer_rate` | Percent | NAPSA employer rate (% of capped gross). Default **5 %**. |
| **NAPSA Cap** | `napsa_cap` | Currency | Maximum monthly gross subject to NAPSA (ZMW). **Current DB value: ZMW 8,541.** See Known Issues. |
| **NHIMA Employee Rate** | `nhima_employee_rate` | Percent | NHIMA employee rate (% of basic salary). Default **1 %**. |
| **NHIMA Employer Rate** | `nhima_employer_rate` | Percent | NHIMA employer rate (% of basic salary). Default **1 %**. |
| **PAYE Bands** | `paye_bands` | Table → Zambia PAYE Band | Reference monthly bands (`from_amount`, `to_amount`, `rate`). Loaded into the **Zambia PAYE 2025** Income Tax Slab. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### NAPSA

NAPSA contributions apply to gross pay capped at `napsa_cap`. Both sides contribute the same rate.

- **Employee** (`NAPSA Employee ZM`): `min(gross, napsa_cap) × napsa_employee_rate / 100`
- **Employer** (`NAPSA Employer ZM`): `min(gross, napsa_cap) × napsa_employer_rate / 100`

> **Important:** The NAPSA employee contribution does **not** reduce taxable income for PAYE. Section 37(1)(a) relief was repealed effective 1 January 2025; the component carries `exempted_from_income_tax = 0`. ZRA PAYE is calculated on full gross pay.

### NHIMA

NHIMA contributions are calculated on **basic salary only** (not total gross), per Statutory Instrument 63 of 2019, Third Schedule. There is no income ceiling.

- **Employee** (`NHIMA Employee ZM`): `basic × nhima_employee_rate / 100`
- **Employer** (`NHIMA Employer ZM`): `basic × nhima_employer_rate / 100`

The `calculate_deductions` API accepts `basic_pay` as the second argument; the API call passes basic = 70 % of gross when not provided by the salary structure (used in examples below).

### PAYE (ZRA)

PAYE is not computed inside the Zambia calculator. HRMS applies the **Zambia PAYE 2025** Income Tax Slab to annualised gross pay and divides by 12. The salary component is `PAYE ZM`.

**Zambia PAYE 2025 — annual bands (ZMW):**

| From (ZMW/year) | To (ZMW/year) | Monthly equiv. | Rate |
|---|---|---|---|
| 0 | 61,200 | 0–5,100 | 0 % |
| 61,201 | 85,200 | 5,101–7,100 | 20 % |
| 85,201 | 110,400 | 7,101–9,200 | 30 % |
| 110,401 | — | 9,201+ | 37 % |

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Zambia", gross, basic)` (basic = 70 % of gross). Live NAPSA cap in DB: ZMW 8,541; at 5 %, the maximum NAPSA deduction per side is **ZMW 427.05/month**.

| Gross (ZMW/month) | Basic (ZMW) | NAPSA Employee | NAPSA Employer | NHIMA Employee | NHIMA Employer | Total employee deductions |
|---|---|---|---|---|---|---|
| 5,100 | 3,570 | 255.00 | 255.00 | 35.70 | 35.70 | 290.70 |
| 10,000 | 7,000 | 427.05 (cap) | 427.05 (cap) | 70.00 | 70.00 | 497.05 |
| 45,000 | 31,500 | 427.05 (cap) | 427.05 (cap) | 315.00 | 315.00 | 742.05 |

*PAYE is computed by HRMS separately and does not appear in `calculate_deductions` output.*

![Zambia salary slip — Details tab](../images/zambia-salary-slip-01.png)

![Zambia salary slip — Earnings and Deductions tab](../images/zambia-salary-slip-02-earnings-deductions.png)

## Salary Structure

`setup_zambia()` creates **Zambia Payroll Template** (ZMW):

- `PAYE ZM` — income-tax-slab component
- `NAPSA Employee ZM` — employee deduction
- `NAPSA Employer ZM` — employer statistical component
- `NHIMA Employee ZM` — employee deduction
- `NHIMA Employer ZM` — employer statistical component

## Reports

- [NAPSA Remittance](../reports/napsa-remittance.md)
- [NHIMA Remittance](../reports/nhima-remittance.md)
- [ZRA P11 PAYE Return](../reports/zra-p11-paye-return.md)

## Known Issues

**NAPSA cap requires manual correction:** The current DB value for `napsa_cap` is **ZMW 8,541**. The setup guard that previously blocked `_create_zambia_settings` from updating scalar fields has been fixed (the guard now only prevents duplicate band entries); fresh installations will receive the statutory cap of ZMW 37,236 (SI No. 22 of 2024). Existing installations must be corrected manually: open **Zambia Payroll Settings**, set **NAPSA Cap** to **37,236**, and save. The maximum monthly NAPSA deduction per side at the corrected cap would be ZMW 1,861.80 (37,236 × 5 %).
