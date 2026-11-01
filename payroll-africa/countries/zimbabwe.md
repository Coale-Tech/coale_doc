---
title: Zimbabwe
order: 540
---

The Zimbabwe module computes NSSA (National Social Security Authority) contributions, PAYE income tax, and the AIDS Levy — all directly inside the Zimbabwe calculator. The calculator operates in **USD** for PAYE and NSSA computations; set `currency_mode = "USD"` and ensure the salary structure currency is USD. The statutory authority is ZIMRA (Zimbabwe Revenue Authority) for PAYE and the AIDS Levy; NSSA for social security.

![Zimbabwe Payroll Settings form](../images/zimbabwe-settings-01-form.png)

## Settings

Navigate to **Zimbabwe Payroll Settings** (`/app/zimbabwe-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Zimbabwe**. |
| **Currency Mode** | `currency_mode` | Data | Payroll currency mode. Set to `USD` for USD-denominated payroll (the standard for Zimbabwe). |
| **NSSA Rate** | `nssa_rate` | Percent | NSSA contribution rate per side (%). Default **4.5 %**. |
| **NSSA Annual Ceiling** | `nssa_annual_ceiling` | Currency | Maximum annual gross subject to NSSA **in the currency selected in Currency Mode**. Default **8,400** (USD 700/month, NSSA 2025). Enter the ZiG equivalent when `currency_mode = "ZiG"`. The `fix_zimbabwe_nssa_ceiling` migration patch rewrites the legacy ZiG value of 1,914,360 to 8,400 on existing installations. When the field is 0 or empty the calculator falls back to 8,400. |
| **AIDS Levy Rate** | `aids_levy_rate` | Percent | AIDS Levy as % of PAYE. Default **3 %**. |
| **Tax Free Threshold** | `tax_free_threshold` | Currency | Monthly income below which PAYE is zero (USD). Default **0**. This is correct: the first PAYE band already covers 0–USD 100/month at 0 %, so a separate threshold field is not needed. Do not set a non-zero value here unless ZIMRA introduces an explicit threshold outside the band table. |
| **PAYE Bands** | `paye_bands` | Table → Zimbabwe PAYE Band | Monthly PAYE bands (`from_amount`, `to_amount`, `rate`, `deduction`). Populated by the `fix_zimbabwe_nssa_ceiling` migration patch with ZIMRA 2025 formula-method bands. See PAYE section. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### NSSA

NSSA applies to gross pay up to the monthly ceiling (`nssa_annual_ceiling / 12`). Both employee and employer contribute at `nssa_rate`.

- **Employee** (`NSSA Pension Employee`): `min(gross, monthly_ceiling) × nssa_rate / 100`
- **Employer** (`NSSA Pension Employer`): `min(gross, monthly_ceiling) × nssa_rate / 100`

At a ceiling of USD 8,400/year (USD 700/month, verified NSSA 2025 tables), the maximum NSSA deduction per side is **USD 31.50/month** (700 × 4.5 %). If you change `currency_mode`, update `nssa_annual_ceiling` to the corresponding annual amount in that currency.

### PAYE

PAYE is computed via the ZIMRA monthly formula method. The `paye_bands` child table is populated with six USD bands; the band-based code path is active:

| Monthly Taxable (USD) | Formula | Deduction |
|---|---|---|
| 0–100 | 0 | 0 |
| 101–300 | taxable × 20 % − 20 | 20 |
| 301–1,000 | taxable × 25 % − 35 | 35 |
| 1,001–2,000 | taxable × 30 % − 85 | 85 |
| 2,001–3,000 | taxable × 35 % − 185 | 185 |
| 3,001+ | taxable × 40 % − 335 | 335 |

Taxable income = gross − NSSA employee contribution. The `Zimbabwe PAYE Band` DocType carries a `deduction` (Currency) field used by this formula.

The first band (0–100) is already at 0 %, making `tax_free_threshold = 0` the correct default: the zero rate is handled by the band table itself, not by a separate threshold field. Source: ZIMRA 2025 tables (verified).

### AIDS Levy

AIDS Levy is computed on PAYE: `paye × aids_levy_rate / 100`.

- **Employee** (`AIDS Levy`): `monthly_paye × 3 %`

## Example Calculations

Computed directly from `calculators/zimbabwe.py` logic against live settings (NSSA 4.5 %, AIDS Levy 3 %, ceiling USD 8,400/year = USD 700/month). Gross is in USD. NSSA caps at USD 700/month (USD 31.50/side) for all rows above 700.

| Gross (USD/month) | NSSA Employee | NSSA Employer | PAYE | AIDS Levy | Total employee deductions |
|---|---|---|---|---|---|
| 150 | 6.75 | 6.75 | 8.65 | 0.26 | 15.66 |
| 500 | 22.50 | 22.50 | 84.38 | 2.53 | 109.41 |
| 700 | 31.50 | 31.50 | 132.12 | 3.96 | 167.58 |
| 2,000 | 31.50 | 31.50 | 505.55 | 15.17 | 552.22 |

*PAYE derivation for USD 500: taxable = 500 − 22.5 = 477.5; band 301–1,000: 477.5 × 25 % − 35 = 84.38.*
*NSSA for gross ≥ USD 700 caps at USD 31.50/side (700 × 4.5 %). PAYE for USD 2,000: taxable = 2,000 − 31.50 = 1,968.50; band 1,001–2,000: 1,968.50 × 30 % − 85 = 505.55.*

## Salary Structure

`setup_zimbabwe()` creates **Zimbabwe Payroll Settings** but does **not** create any salary components or salary structure. You must manually create salary components and a salary structure for Zimbabwe employees. Refer to [Salary Components and Structures](../reference/salary-components-and-structures.md) for the component naming conventions used by the calculator (`NSSA Pension Employee`, `NSSA Pension Employer`, `PAYE`, `AIDS Levy`).

## Reports

- [Zimbabwe PAYE Return](../reports/zimbabwe-paye-return.md)
- [Zimbabwe NSSA Remittance](../reports/zimbabwe-nssa-remittance.md)

## Known Limitations

**Currency mode:** The calculator assumes USD payroll. If employees are paid in ZiG, verify the salary structure currency and adjust `nssa_annual_ceiling` and PAYE thresholds accordingly.

**NSSA ceiling currency:** `nssa_annual_ceiling` must be expressed in the same currency as `currency_mode`. When switching between USD and ZiG payroll, update this field to the corresponding annual ceiling in the new currency. Leaving the field at 8,400 while running ZiG-denominated payroll will result in a near-zero effective ceiling, causing NSSA to always compute at the uncapped rate.
