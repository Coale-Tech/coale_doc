---
title: Lesotho
order: 270
---

The Lesotho module computes PAYE income tax directly inside the Lesotho calculator using progressive annual bands and an annual tax credit stored in **Lesotho Payroll Settings**. Currency is **LSL** (Lesotho Loti). The statutory authority is the Lesotho Revenue Authority (LRA).

![Lesotho Payroll Settings form](../images/lesotho-settings-01-form.png)

## Settings

Navigate to **Lesotho Payroll Settings** (`/app/lesotho-payroll-settings`).

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| **Effective From** | `effective_from` | Date | Rate-set effective date. JSON default `2025-01-01`; `setup_lesotho()` writes `2026-01-01`. |
| **Enabled** | `enabled` | Check | Present on the form; has no effect in the current codebase. The active switch is **Payroll Africa Settings → Enable Lesotho**. |
| **Tax-Free Threshold (LSL)** | `tax_free_threshold` | Currency | Optional annual zero-rate threshold. When set to a non-zero value, employees whose annual gross pay is at or below this amount pay no PAYE (return 0). Default **LSL 21,600**. Leave at 0 to disable. |
| **Annual Tax Credit (LSL)** | `tax_credit_annual` | Currency | Annual tax credit deducted from raw annual PAYE before dividing by 12. Default **LSL 11,640** (LSL 970/month). Current DB value: **LSL 11,640**. |
| **Lesotho Tax Bands** | `paye_bands` | Table → Lesotho PAYE Band | Reference bands only; the calculator uses hardcoded bands. See PAYE section. |

**Permissions:** System Manager — full. HR Manager — read and write.

## Deductions Calculated

### PAYE

PAYE is computed inside the Lesotho calculator. The process:

1. If `tax_free_threshold` is set (non-zero) and annual gross ≤ threshold, PAYE = 0.
2. Annual taxable income = `gross × 12` (no pre-deductions reduce the PAYE base for Lesotho).
3. The progressive annual bands are applied to annual taxable income.
4. The annual tax credit (`tax_credit_annual`) is subtracted from the annual tax.
5. The result is divided by 12 for the monthly deduction; negative results are clamped to zero.

**Lesotho PAYE bands — hardcoded in `calculators/lesotho.py` (annual LSL):**

| From (LSL/year) | To (LSL/year) | Rate |
|---|---|---|
| 0 | 74,040 | 20 % |
| 74,041 | — | 30 % |

Annual tax credit: **LSL 11,640** (LSL 970/month).

The annual credit means that employees with annual income up to LSL 58,200 (credit ÷ 20 % = 58,200) pay no net PAYE.

## Example Calculations

Verified via `payroll_africa.api.calculate_deductions("Lesotho", gross, basic)` against live settings (annual credit LSL 11,640).

| Gross (LSL/month) | Annual Taxable | Annual Tax | Annual Credit | Annual Net Tax | Monthly PAYE |
|---|---|---|---|---|---|
| 5,000 | 60,000 | 12,000 (60k × 20 %) | 11,640 | 360 | **30.00** |
| 10,000 | 120,000 | 28,596 (74,040×20 % + 45,960×30 %) | 11,640 | 16,956 | **1,413.00** |
| 25,000 | 300,000 | 82,596 (74,040×20 % + 225,960×30 %) | 11,640 | 70,956 | **5,913.00** |

## Salary Structure

`setup_lesotho()` creates **Lesotho Payroll Template** (LSL):

- `PAYE` — computed by the Lesotho calculator

## Reports

- [Lesotho PAYE Return](../reports/lesotho-paye-return.md)
