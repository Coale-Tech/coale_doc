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
| Tier I Cap | `nssf_tier1_cap` | 540 | Maximum Tier I contribution (KES) |
| Lower Earnings Limit | `nssf_tier1_upper_limit` | 9,000 | Tier I ceiling (Tier I = rate × min(gross, LEL)) |
| Tier II Rate | `nssf_tier2_rate` | 6% | Tier II rate (applied to gross above the LEL) |
| Upper Earnings Limit | `nssf_tier2_cap` | 5,940 | **Maximum Tier II contribution**, not an earnings limit |

> **Warning:** the field labelled **Upper Earnings Limit** (`nssf_tier2_cap`) is used by `calculators/kenya.py` (`_compute_nssf`) as the maximum Tier II *contribution*. Enter a contribution amount (for example 5,940), not the earnings limit (108,000), or NSSF will be overstated.

To confirm or update these values:

1. Open **Kenya Payroll Settings** (`/desk/kenya-payroll-settings`).
2. Verify **Tier I Cap** = 540, **Lower Earnings Limit** = 9,000, **Upper Earnings Limit** = 5,940.
3. To change, edit the field values and click **Save**.

The next Salary Slip saved for a Kenya employee will use the new caps. Draft slips already generated (before the change) retain the old amounts until you recalculate them — see [Recalculating Draft Salary Slips](recalculating-salary-slips.md).

## Example: updating a tax band table in Settings

1. Open the country Settings DocType.
2. Scroll to the bands child table (for example **PAYE Bands** in Kenya Payroll Settings).
3. Edit the rate and from/to amounts on the relevant row. Add or remove rows as needed.
4. Save.

Whether a country's calculator reads the bands table or income tax comes from an HRMS Income Tax Slab differs per country; see the country's page under [Countries](../countries/README.md). For Kenya, the **PAYE Bands** table and **Monthly Personal Relief** in Kenya Payroll Settings **are** read by the Kenya calculator to compute PAYE — they are not merely informational.

## Updating Kenya PAYE bands

Kenya PAYE is computed by the **Kenya calculator** using the `paye_bands` child table in **Kenya Payroll Settings**, not by an HRMS Income Tax Slab. If KRA publishes new bands:

1. Open **Kenya Payroll Settings** (`/desk/kenya-payroll-settings`).
2. Scroll to the **PAYE Bands** section.
3. Edit or replace rows (From Amount, To Amount, Rate).
4. Update **Monthly Personal Relief** if the reliefs also change.
5. Click **Save**.

The next Salary Slip saved for a Kenya employee will use the new bands. Draft slips already generated retain the old amounts until you recalculate them — see [Recalculating Draft Salary Slips](recalculating-salary-slips.md).

For countries that DO delegate income tax to an HRMS Income Tax Slab (Zambia, Malawi, Tanzania, Rwanda, Burundi, Nigeria, Mozambique, Angola), update the slab: cancel-and-amend the existing slab or create a new one, update the **Taxable Salary Slabs** table, submit it, and update the **Income Tax Slab** field on each affected Salary Structure Assignment. Remember that HRMS treats slab amounts as **annual** taxable income (it annualises the slip, applies the slab, then divides by the number of periods), so enter annual band boundaries.

HRMS uses the slab linked on the Salary Structure Assignment, not the newest slab. If you create a new slab for the new year, update the **Income Tax Slab** field on each affected Salary Structure Assignment.

## Audit trail

The **Rate Change Audit Trail** report (`/desk/query-report/Rate Change Audit Trail`) lists field-level changes (old value, new value, who, when) recorded in the Version log of the country Settings DocTypes. See [Rate Change Audit Trail](../reports/rate-change-audit-trail.md).
