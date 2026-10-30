---
title: Botswana
order: 160
---

The Botswana module computes PAYE income tax directly from progressive annual bands stored in **Botswana Payroll Settings**. Currency is **BWP** (Botswana Pula). The statutory authority is the Botswana Unified Revenue Service (BURS).

![Botswana Payroll Settings form](../images/botswana-settings-01-form.png)

## Settings

Navigate to **Botswana Payroll Settings** (`/app/botswana-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. Default `2025-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Botswana**. |
| **PAYE Bands** | `paye_bands` | Table → Botswana PAYE Band | Progressive annual bands (`from_amount`, `to_amount`, `rate`). Amounts are in BWP per year. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### PAYE

PAYE is computed inside the Botswana calculator using the `paye_bands` from settings. The process:

1. Monthly gross is multiplied by 12 to get annual income.
2. The annual income is compared against each band in sequence; the applicable marginal rate is applied to the portion within each band.
3. Annual PAYE is divided by 12 to give the monthly deduction.
4. Result is stored as the `PAYE` salary component.

**PAYE bands in DB (annual BWP) — verified from live settings:**

| From (BWP/year) | To (BWP/year) | Rate |
|---|---|---|
| 0 | 48,000 | 0 % |
| 48,001 | 96,000 | 5 % |
| 96,001 | 144,000 | 12.5 % |
| 144,001 | 192,000 | 18.75 % |
| 192,001 | 240,000 | 25 % |
| 240,001 | — | 26.5 % |

The annual tax-free threshold is BWP 48,000 (BWP 4,000/month).

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Botswana", gross, basic)` against live DB bands.

| Gross (BWP/month) | Annual Income | Monthly PAYE |
|---|---|---|
| 3,000 | 36,000 | 0.00 (below 48,000 threshold) |
| 8,000 | 96,000 | 200.00 |
| 25,000 | 300,000 | 3,774.93 |

*Derivation for BWP 8,000/month: annual = 96,000; band 48,001–96,000 @ 5 %: (96,000 − 48,000) × 5 % = BWP 2,400/year = BWP 200/month.*

## Salary Structure

`setup_botswana()` creates **Botswana Payroll Template** (BWP) containing:

- `PAYE` — computed by the Botswana calculator

## Reports

- [Botswana PAYE Return](../reports/botswana-paye-return.md)
- [Botswana BPF Remittance](../reports/botswana-bpf-remittance.md)

## Known Issues

**Band mismatch between setup.py and DB:** `setup_botswana()` writes bands with intervals 0–48,000 / 48,001–84,000 / 84,001–120,000 / 120,001–156,000 / 156,001–192,000 / 192,001+, which differ from the DB bands above (which match the current BURS table). The setup guard `if doc.paye_bands: return` fires because bands were already present from a prior initialisation, so `setup_botswana()` never overwrites them. The DB bands (documented above) are the correct BURS 2025 bands; the bands in `setup.py` are an earlier draft. The bands must be verified and updated manually whenever BURS revises the schedule.
