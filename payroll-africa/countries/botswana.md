---
title: Botswana
order: 40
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
| 48,001 | 84,000 | 5 % |
| 84,001 | 120,000 | 12.5 % |
| 120,001 | 156,000 | 18.75 % |
| 156,001 | — | 25 % |

The annual tax-free band is BWP 0–48,000 (BWP 4,000/month). Each band above the threshold is 36,000 BWP wide.

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Botswana", gross, basic)` against live DB bands.

| Gross (BWP/month) | Annual Income | Monthly PAYE |
|---|---|---|
| 3,000 | 36,000 | 0.00 (below 48,000 threshold) |
| 8,000 | 96,000 | 275.00 |
| 15,000 | 180,000 | 1,587.50 |
| 25,000 | 300,000 | 4,087.50 |

*Derivation for BWP 8,000/month: annual = 96,000; band 48,001–84,000 @ 5 %: 36,000 × 5 % = 1,800; band 84,001–120,000 @ 12.5 %: 12,000 × 12.5 % = 1,500; annual tax = 3,300; BWP 275.00/month.*
*Derivation for BWP 15,000/month: annual = 180,000; annual PAYE basis = 19,050 (36,000×5 % + 36,000×12.5 % + 36,000×18.75 % + 24,000×25 %); BWP 1,587.50/month.*

## Salary Structure

`setup_botswana()` creates **Botswana Payroll Template** (BWP) containing:

- `PAYE` — computed by the Botswana calculator

## Reports

- [Botswana PAYE Return](../reports/botswana-paye-return.md)
- [Botswana BPF Remittance](../reports/botswana-bpf-remittance.md)

