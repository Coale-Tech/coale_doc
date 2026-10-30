---
title: Changing Statutory Rates and Effective Dates
order: 30
---

When a government gazetted change takes effect — a new NSSF ceiling, a revised PAYE band, a changed pension contribution rate — you update the numbers in the country's Settings DocType. No code change or deployment is needed. New rates apply to the next Salary Slip save.

## Locating the Settings DocType

Each country has its own Settings DocType named `<Country> Payroll Settings`. Navigate to it directly:

- Kenya: `/desk/kenya-payroll-settings`
- Zambia: `/desk/zambia-payroll-settings`
- South Africa: `/desk/south-africa-payroll-settings`
- All other countries follow the same `/desk/<country-slug>-payroll-settings` pattern, or type the DocType name in the Awesome Bar.

## Common fields on every country Settings

| Field | Fieldname (example: Kenya) | Description |
|-------|---------------------------|-------------|
| **Enabled** | `enabled` | Has no effect: no code reads it. To switch a country on or off use the country's checkbox in [Payroll Africa Settings](../reference/payroll-africa-settings.md). |
| **Effective From** | `effective_from` | Informational only: no calculator or engine code reads it, so the engine always uses the values currently saved, whatever the slip period |

After **Effective From**, each country exposes its country-specific rate fields (contribution percentages, ceilings, floor amounts) and its tax band child table.

## Example: updating Kenya NSSF rates

The sample site currently holds these NSSF values (labels as shown in the **NSSF** section of Kenya Payroll Settings):

| Label | Fieldname | Site value | Used by the calculator as |
|-------|-----------|------------|---------------------------|
| Tier I Rate | `nssf_tier1_rate` | 6% | Tier I rate |
| Tier I Cap | `nssf_tier1_cap` | 1,080 | Maximum Tier I contribution |
| Lower Earnings Limit | `nssf_tier1_upper_limit` | 18,000 | Tier I ceiling (Tier I = rate × min(gross, LEL)) |
| Tier II Rate | `nssf_tier2_rate` | 6% | Tier II rate (applied to gross above the LEL) |
| Upper Earnings Limit | `nssf_tier2_cap` | 1,080 | **Maximum Tier II contribution**, not an earnings limit |

> **Warning:** the field labelled **Upper Earnings Limit** (`nssf_tier2_cap`) is used by `calculators/kenya.py` (`_compute_nssf`) as the maximum Tier II *contribution*. Enter a contribution amount (for example 5,940), not the earnings limit (108,000), or NSSF will be overstated.

To move to the rates that `setup.py` ships as defaults (NSSF Year 4, effective February 2026):

1. Open **Kenya Payroll Settings** (`/desk/kenya-payroll-settings`).
2. Set **Effective From** to the date the new rates take effect (e.g. `2026-02-01`). This is a record only.
3. Set **Lower Earnings Limit** to `9000` and **Tier I Cap** to `540` (6% × 9,000).
4. Set **Upper Earnings Limit** to `5940` (the Tier II cap: 6% × (108,000 − 9,000)).
5. Click **Save**.

The next Salary Slip saved for a Kenya employee will use the new caps. Draft slips already generated (before the change) retain the old amounts until you recalculate them — see [Recalculating Draft Salary Slips](recalculating-salary-slips.md).

## Example: updating a tax band table in Settings

1. Open the country Settings DocType.
2. Scroll to the bands child table (for example **PAYE Bands** in Kenya Payroll Settings).
3. Edit the rate and from/to amounts on the relevant row. Add or remove rows as needed.
4. Save.

Whether a country's calculator reads this table or income tax comes from an HRMS Income Tax Slab differs per country; see the country's page under [Countries](../countries/README.md). For Kenya, the **PAYE Bands** table and **Monthly Personal Relief** in Kenya Payroll Settings are not used for slips: PAYE comes from the Income Tax Slab.

## Updating an Income Tax Slab (Kenya PAYE)

Kenya PAYE is computed by HRMS from the **Income Tax Slab** linked on the employee's Salary Structure Assignment (`Kenya PAYE 2025`), not by the calculator. If PAYE bands change:

1. Open **Income Tax Slab → Kenya PAYE 2025** (cancel and amend it if it is submitted, or create a new slab).
2. Update the **Taxable Salary Slabs** table (from/to amounts, percent).
3. Save (and submit) the slab, then point the Salary Structure Assignments at it.

> **Warning:** HRMS treats Income Tax Slab amounts as **annual** taxable income; it annualises the slip, applies the slab, then divides by the number of periods. The shipped `Kenya PAYE 2025` slab holds the monthly bands (24,000 / 32,333 / 500,000 / 800,000), so PAYE comes out too high. On the sample slip (taxable 141,465 a month) HRMS charges 46,369.70; monthly KRA bands less the 2,400 personal relief give 34,822.85. Enter the bands as annual amounts (monthly × 12) instead, as the app already does for Zambia in `patches/fix_zambia_paye_annual_slab.py`.

> **Warning:** The "Personal Relief" row in **Other Taxes and Charges** has no effect. `setup.py` writes it as `percent = 0` with a `flat_amount` of −2,400, but HRMS v16's Income Tax Slab Other Charges has no `flat_amount` field (only description, percent, min and max taxable income), so the relief is dropped.

> **Unverified:** a supported way to apply Kenya's monthly personal relief through the HRMS Income Tax Slab; none was tested on the sandbox.

HRMS uses the slab linked on the Salary Structure Assignment, not the newest slab. If you create a new slab for the new year, update the **Income Tax Slab** field on each affected Salary Structure Assignment.

## Audit trail

The **Rate Change Audit Trail** report (`/desk/query-report/Rate Change Audit Trail`) lists field-level changes (old value, new value, who, when) recorded in the Version log of the country Settings DocTypes. See [Rate Change Audit Trail](../reports/rate-change-audit-trail.md).
