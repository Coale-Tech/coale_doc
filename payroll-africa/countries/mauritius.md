---
title: Mauritius
order: 340
---

Mauritius uses the Mauritian Rupee (MUR). The calculator covers six statutory regimes: NSF (National Savings Fund), CSG (Contribution Sociale Généralisée) for employee and employer, HRDC Levy (Human Resource Development Council), PRGF (Portable Retirement Gratuity Fund), PAYE income tax, and the Fair Share Contribution (FSC, July 2025–June 2028). The simplified 3-band PAYE system replaced the prior 11-band structure with effect from Budget 2025-2026 (July 2025). The tax year runs 1 July to 30 June.

## Statutory deductions

| Salary Component | Who pays | Basis | Rate / Threshold / Cap | Settings field |
|---|---|---|---|---|
| NSF Employee | Employee | Gross pay capped at MUR 28,570/month | 1 % | `nsf_employee_rate`, `nsf_ceiling` |
| NSF Employer | Employer | Gross pay capped at MUR 28,570/month | 2.5 % | `nsf_employer_rate`, `nsf_ceiling` |
| CSG | Employee | Gross pay (tiered) | 1.5 % up to MUR 50,000/month; 3 % above | `csg_rate`, `csg_high_threshold`*, `csg_employee_high_rate`* |
| CSG Employer | Employer | Gross pay (tiered) | 3 % up to MUR 50,000/month; 6 % above | `csg_employer_rate`*, `csg_high_threshold`*, `csg_employer_high_rate`* |
| HRDC Levy | Employer | Gross pay | 1.5 % (no cap) | `hrdc_rate` |
| PRGF | Employer | Gross pay (if applicable) | 4.5 % (setup.py value; see edge case) | `prgf_rate`, `prgf_applicable` |
| PAYE | Employee | Annual gross (simplified bands, from July 2025) | 0 % up to MUR 500,000/year; 10 % MUR 500k–1M; 20 % above MUR 1M | `paye_bands`, `exempt_threshold_monthly` |
| Fair Share Contribution | Employee | Annual gross above MUR 12M (if flag on) | 15 % on excess above MUR 12M/year | `fair_share_applicable`, `fair_share_threshold`, `fair_share_rate` |

\* These fields are set by `setup.py` and stored on the singleton but have **no UI input field** in the DocType form; they can only be changed programmatically.

## Settings

**Mauritius Payroll Settings** is a singleton DocType. Navigate to `/desk/mauritius-payroll-settings`.

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Effective From | `effective_from` | Date | 2025-01-01 | Rate-schedule effective date |
| Enabled | `enabled` | Check | 1 | Whether Mauritius deductions are active |
| NSF Employee Rate | `nsf_employee_rate` | Percent | 1 | Employee NSF rate |
| NSF Employer Rate | `nsf_employer_rate` | Percent | 2.5 | Employer NSF rate |
| NSF Ceiling (MUR) | `nsf_ceiling` | Currency | 25,475 | Monthly gross cap for NSF — **see edge case** |
| CSG Rate | `csg_rate` | Percent | 1.5 | Employee CSG rate for salaries ≤ MUR 50,000 |
| HRDC Levy Rate | `hrdc_rate` | Percent | 1.5 | Employer HRDC levy rate |
| PRGF Applicable | `prgf_applicable` | Check | 0 | Enable PRGF employer levy |
| PRGF Rate | `prgf_rate` | Percent | 2.5 | Employer PRGF rate — **see edge case** |
| PRGF Exemption Threshold (MUR) | `prgf_exemption_threshold` | Currency | 200,000 | Basic salary above which PRGF is exempt |
| Fair Share Contribution Applicable | `fair_share_applicable` | Check | 0 | Enable Fair Share Contribution (July 2025–June 2028) |
| Fair Share Annual Threshold (MUR) | `fair_share_threshold` | Currency | 12,000,000 | Annual income above which FSC applies |
| Fair Share Rate | `fair_share_rate` | Percent | 15 | Fair Share Contribution rate |
| Exempt Monthly Threshold (MUR) | `exempt_threshold_monthly` | Currency | 38,462 | Monthly gross below which PAYE is zero |
| Mauritius Tax Bands | `paye_bands` | Table → Mauritius PAYE Band | (see below) | Annual income brackets for PAYE |

### PAYE Bands child table — seeded rows (Budget 2025-2026)

| From (MUR/year) | To (MUR/year) | Rate % |
|---|---|---|
| 0 | 500,000 | 0 |
| 500,001 | 1,000,000 | 10 |
| 1,000,001 | 0 (unbounded) | 20 |

## How PAYE is computed

`calculators/mauritius.py:_compute_paye()`:

1. If `gross ≤ exempt_threshold_monthly` (default MUR 38,462) → PAYE = 0.
2. `annual_income = gross × 12`.
3. Apply `paye_bands` table (falls back to hardcoded 3-band logic if table empty).
4. Return `tax_annual ÷ 12`.

Note: NSF is **not deducted** before computing PAYE (confirmed comment at `mauritius.py:74`).

**CSG tiered logic** reads `csg_high_threshold` (default 50,000 set by `setup.py`, no UI field): ≤ MUR 50,000 → 1.5 % employee / 3 % employer; > MUR 50,000 → 3 % employee / 6 % employer.

The Income Tax Slab **Mauritius PAYE 2026** (MUR) is created by `setup.py`.

## Worked examples

Settings as seeded by `setup.py`: `nsf_ceiling = 28,570`, `prgf_applicable = 1`, `prgf_rate = 4.5 %`, `csg_high_threshold = 50,000`, `fair_share_applicable = 1`, `exempt_threshold_monthly = 38,462`. No salary slips exist; figures from manual calculation.

### Example 1 — MUR 40,000 gross (below PAYE threshold)

| Component | Calculation | Amount (MUR/month) |
|---|---|---|
| NSF Employee | min(40,000, 28,570) × 1 % | 285.70 |
| NSF Employer | min(40,000, 28,570) × 2.5 % | 714.25 |
| CSG Employee | 40,000 ≤ 50,000 → 40,000 × 1.5 % | 600.00 |
| CSG Employer | 40,000 × 3 % | 1,200.00 |
| HRDC Levy | 40,000 × 1.5 % | 600.00 |
| PRGF | 40,000 × 4.5 % | 1,800.00 |
| PAYE | 40,000 ≤ 38,462? No. annual=480,000 ≤ 500,000 → 0 | **0.00** |

### Example 2 — MUR 80,000 gross

| Component | Calculation | Amount (MUR/month) |
|---|---|---|
| NSF Employee | 28,570 × 1 % | 285.70 |
| NSF Employer | 28,570 × 2.5 % | 714.25 |
| CSG Employee | 80,000 > 50,000 → 80,000 × 3 % | 2,400.00 |
| CSG Employer | 80,000 × 6 % | 4,800.00 |
| HRDC Levy | 80,000 × 1.5 % | 1,200.00 |
| PRGF | 80,000 × 4.5 % | 3,600.00 |
| PAYE | annual=960,000; 500k@0%=0, 460k@10%=46,000 ÷ 12 | **3,833.33** |

### Example 3 — MUR 200,000 gross

| Component | Calculation | Amount (MUR/month) |
|---|---|---|
| NSF Employee | 28,570 × 1 % | 285.70 |
| NSF Employer | 28,570 × 2.5 % | 714.25 |
| CSG Employee | 200,000 × 3 % | 6,000.00 |
| CSG Employer | 200,000 × 6 % | 12,000.00 |
| HRDC Levy | 200,000 × 1.5 % | 3,000.00 |
| PRGF | 200,000 × 4.5 % | 9,000.00 |
| PAYE | annual=2,400,000; 0@0%=0, 500k@10%=50,000, 1,400k@20%=280,000 → 330,000 ÷ 12 | **27,500.00** |
| Fair Share | annual=2,400,000 ≤ 12,000,000 → 0 | 0.00 |

## Salary structure and components created by setup

`setup.py:setup_mauritius()` creates:

- **Salary structure**: "Mauritius Payroll Template" (currency MUR).
- **Income Tax Slab**: "Mauritius PAYE 2026" (MUR).

| Component name | Abbr | Type | Exempt from IT | Variable |
|---|---|---|---|---|
| PAYE | PAYE | Deduction | No | Yes |
| NSF Employee | NSFe | Deduction | Yes | No |
| NSF Employer | NSFr | Employer Contribution | No | No |
| CSG | CSG | Deduction | Yes | No |
| CSG Employer | CSGr | Employer Contribution | No | No |
| HRDC Levy | HRDC | Employer Contribution | No | No |
| PRGF | PRGF | Employer Contribution | No | No |
| Fair Share Contribution | FSC | Deduction | No | No (`remove_if_zero_valued: 1`) |

## Reports

- [Mauritius PAYE Return](../reports/mauritius-paye-return.md)
- [Mauritius NSF Remittance](../reports/mauritius-nsf-remittance.md)

## Edge cases and known limitations

1. **NSF ceiling: DocType default 25,475 vs. seeded 28,570** — `mauritius_payroll_settings.json:67` sets the DocType default to **MUR 25,475**, but `setup.py:3710` seeds the live record at **MUR 28,570** and the calculator fallback (`calculators/mauritius.py:94`) also uses 28,570. A DocType-default-only install will cap NSF at MUR 25,475 instead of 28,570.

2. **PRGF rate: DocType default 2.5 % vs. seeded 4.5 %** — `mauritius_payroll_settings.json:95` defaults `prgf_rate` to 2.5 %, but `setup.py:3718` seeds at **4.5 %**. The calculator fallback at `mauritius.py:128` uses `settings.prgf_rate or 2.5`. A DocType-default-only install uses 2.5 %; the seeded record uses 4.5 %.

3. **CSG tiered settings have no UI fields** — `csg_high_threshold` (50,000), `csg_employee_high_rate` (3), `csg_employer_rate` (3), and `csg_employer_high_rate` (6) are written by `setup.py` but are absent from `mauritius_payroll_settings.json`'s `field_order`. They cannot be changed through the Desk form — only programmatically.

4. **`prgf_applicable` DocType default is 0** — `mauritius_payroll_settings.json:89` sets `default: "0"` (PRGF off by default), but `setup.py:3717` sets `prgf_applicable = 1` on the seeded record. On a site where setup is run, PRGF will be active at 4.5 %.

5. **No Mauritius employees on site** — No salary slips exist. All figures are from manual calculation.

## Related pages

- [Payroll Africa Settings](../reference/payroll-africa-settings.md)
- [Salary Components and Structures](../reference/salary-components-and-structures.md)
