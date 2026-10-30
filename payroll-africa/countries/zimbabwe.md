---
title: Zimbabwe
order: 200
---

The Zimbabwe module computes NSSA (National Social Security Authority) contributions, PAYE income tax, and the AIDS Levy — all directly inside the Zimbabwe calculator. The calculator operates in **USD** for PAYE and NSSA rate calculations, despite some settings fields being labelled in ZiG. Currency shown on the Settings DocType is **ZiG** but payroll computation is in USD. The statutory authority is ZIMRA (Zimbabwe Revenue Authority) for PAYE and the AIDS Levy; NSSA for social security.

![Zimbabwe Payroll Settings form](../images/zimbabwe-settings-01-form.png)

## Settings

Navigate to **Zimbabwe Payroll Settings** (`/app/zimbabwe-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Zimbabwe**. |
| **NSSA Rate** | `nssa_rate` | Percent | NSSA contribution rate per side (%). Default **4.5 %**. |
| **NSSA Annual Ceiling** | `nssa_annual_ceiling` | Currency | Maximum annual gross subject to NSSA. **Current DB value: ZiG 1,914,360.** See Known Issues. |
| **AIDS Levy Rate** | `aids_levy_rate` | Percent | AIDS Levy as % of PAYE. Default **3 %**. |
| **Tax Free Threshold** | `tax_free_threshold` | Currency | Annual tax-free income threshold. Default **0** (thresholds are hardcoded in the calculator). |
| **PAYE Bands** | `paye_bands` | Table → Zimbabwe PAYE Band | Progressive monthly PAYE bands (`from_amount`, `to_amount`, `rate`). **These bands are not populated** — the calculator uses hardcoded USD bands instead. See Known Issues. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### NSSA

NSSA applies to gross pay up to the monthly ceiling (`nssa_annual_ceiling / 12`). Both employee and employer contribute at `nssa_rate`.

- **Employee** (`NSSA Employee`): `min(gross, monthly_ceiling) × nssa_rate / 100`
- **Employer** (`NSSA Employer`): `min(gross, monthly_ceiling) × nssa_rate / 100`

At the current DB ceiling of ZiG 1,914,360/year = ZiG 159,530/month, the ceiling is effectively unreachable for any USD-denominated payroll (at any reasonable ZiG/USD rate). In practice, NSSA contributions are computed at 4.5 % of the full USD gross for all employees in this installation.

### PAYE

PAYE is computed via hardcoded USD monthly bands inside the `_paye_hardcoded()` function (the `paye_bands` settings child table is empty and the hardcoded path is always taken):

| Monthly Taxable (USD) | Formula | Effective Rate |
|---|---|---|
| 0–100 | 0 | 0 % |
| 101–300 | taxable × 20 % − 20 | ~7–20 % |
| 301–1,000 | taxable × 25 % − 35 | ~22–24 % |
| 1,001–2,000 | taxable × 30 % − 85 | ~26–30 % |
| 2,001+ | taxable × 35 % − 185 | ~26–35 % |

Taxable income = gross − NSSA employee contribution.

### AIDS Levy

AIDS Levy is computed on PAYE: `paye × aids_levy_rate / 100`.

- **Employee** (`AIDS Levy`): `monthly_paye × 3 %`

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Zimbabwe", gross, basic)` against live settings (NSSA 4.5 %, AIDS Levy 3 %). Gross is in USD.

| Gross (USD/month) | NSSA Employee | NSSA Employer | PAYE | AIDS Levy | Total employee deductions |
|---|---|---|---|---|---|
| 150 | 6.75 | 6.75 | 8.65 | 0.26 | 15.66 |
| 500 | 22.50 | 22.50 | 84.38 | 2.53 | 109.41 |
| 2,000 | 90.00 | 90.00 | 488.00 | 14.64 | 592.64 |

*PAYE derivation for USD 500: taxable = 500 − 22.5 = 477.5; band 301–1,000: 477.5 × 25 % − 35 = 84.375 ≈ 84.38.*

## Salary Structure

`setup_zimbabwe()` creates **Zimbabwe Payroll Settings** but does **not** create any salary components or salary structure. You must manually create salary components and a salary structure for Zimbabwe employees. Refer to [Salary Components and Structures](../reference/salary-components-and-structures.md) for the component naming conventions used by the calculator (`NSSA Employee`, `NSSA Employer`, `PAYE`, `AIDS Levy`).

## Reports

- [Zimbabwe PAYE Return](../reports/zimbabwe-paye-return.md)
- [Zimbabwe NSSA Remittance](../reports/zimbabwe-nssa-remittance.md)

## Known Issues

**Setup guard prevents ceiling update:** `setup_zimbabwe()` in `setup.py` uses the guard `if doc.nssa_rate: return`. Because the DocType JSON sets `nssa_rate = 4.5` as a default, the guard is truthy on the very first call and setup exits immediately without writing any values — including the intended `nssa_annual_ceiling` of USD 8,400. The DB therefore holds the JSON default of ZiG 1,914,360, making the NSSA ceiling effectively unlimited for USD payrolls.

**PAYE bands never populated:** Because the setup guard above fires on first use, `paye_bands` is never written. The calculator detects the empty table and falls back to `_paye_hardcoded()`, which uses built-in USD thresholds. The `Zimbabwe PAYE Band` DocType itself also lacks a `deduction` field that the band-based code path (`_compute_paye`) references as `band.deduction`; that field evaluates to zero, making the formula method incorrect if bands were ever populated.

**Currency ambiguity:** The `nssa_annual_ceiling` field label says ZiG but `setup_zimbabwe()` intended to write a USD value (8,400). The hardcoded PAYE bands assume USD income. If employees are paid in ZiG, the salary structure currency must be verified and the NSSA ceiling and PAYE thresholds must be converted manually.
