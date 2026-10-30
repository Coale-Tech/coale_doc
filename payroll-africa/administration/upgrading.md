---
title: Upgrading and Release Notes
order: 70
---

Payroll Africa follows semantic versioning; all releases to date are in the `v0.x.y` series. This page summarises what changed in each release and the steps to upgrade safely.

## Release history

### v0.0.4 (current)

**Automatic country setup, documentation, and CI.**

- **New:** Automatic country detection — on install and whenever a new Company is created, Payroll Africa enables the country matching the Company's `country` field (additive only; never disables).
- **New:** Full user documentation with screenshots.
- **New:** Country-name aliases `"Cape Verde"→"Cabo Verde"` and `"Swaziland"→"Eswatini"` handled during auto-detection.
- **Improved:** README uses the green Africa app icon. Publisher/author aligned to CoaleTech.
- **Technical:** GitHub Actions CI (server tests on Frappe v16). 347 unit tests passing.

### v0.0.3

**Full 54-country coverage and Espresso-aligned UI.**

- **New:** Per-country setup for all remaining regions: Central Africa (Cameroon, Gabon, Congo, CAR, Chad, Equatorial Guinea, Sao Tome), North Africa (Algeria, Libya, Sudan, Mauritania), East Africa (Djibouti, Eritrea, Comoros, Seychelles), Franco-West Africa (Senegal, Mali, Niger, Burkina Faso, Benin, Togo, Guinea, Guinea-Bissau), West-Anglo (Sierra Leone, Liberia, Gambia, Cabo Verde, Mauritius), and Zimbabwe.
- **New:** All 54 countries provisioned with Settings DocTypes, tax bands, and (44 countries) Income Tax Slabs and Salary Structure templates.
- **New:** Togo INAM health contribution (employee + employer).
- **New:** No-op handling for Somalia and South Sudan (no mandatory statutory deductions in those jurisdictions).
- **Improved:** Statutory rate corrections across ~30 countries verified against PwC Worldwide Tax Summaries and national revenue authorities.
- **Improved:** Change Log dialog restyled with Frappe Espresso design tokens (automatic light/dark theme support).
- **Fixed:** Burkina Faso, Benin, Togo contribution ceilings and progressive band rates corrected.
- **Fixed:** Namibia SSC annual ceiling aligned between setup defaults and live settings.
- **Fixed:** Change Log dark-mode colours no longer hardcoded.

### v0.0.2

**HRMS regional override architecture.**

- **New:** Uses HRMS `apply_regional_deductions` via `override_doctype_class` instead of a `validate` doc_event hook.
- **New:** `Salary Structure Assignment.payroll_country` custom field for date-effective country resolution.
- **New:** Employer-only components use the `"Employer Contribution"` component type and route to `employer_contributions` child table when available.
- **Improved:** Country resolution order: SSA → Employee → Company (see [Troubleshooting](troubleshooting.md)).
- **Removed:** `Salary Slip.validate` doc_event hook.

### v0.0.1 (launch)

- Initial release: automatic PAYE, NSSF/NHIF/Social contributions for Kenya, Uganda, Tanzania, Rwanda, Burundi, Zambia, Malawi, DRC, Nigeria, Mozambique, Angola.
- 15+ statutory reports, Salary Slip Africa Standard print format, country enable/disable toggles.

## Upgrade procedure

1. **Pull the new app version:**
   ```bash
   cd /path/to/bench
   bench update --pull --app payroll_africa
   ```

2. **Run migrate:**
   ```bash
   bench --site <site> migrate
   ```
   `after_migrate` calls `_run_setup()`, which idempotently creates any new Settings DocTypes, Salary Components, Income Tax Slabs, and Salary Structures introduced in the new version.

3. **Rebuild JS/CSS assets:**
   ```bash
   bench build --app payroll_africa
   ```
   Required whenever `public/js/` or `public/css/` files change (every release).

4. **Clear boot cache** (optional but recommended):
   ```bash
   bench --site <site> clear-cache
   ```

5. **Verify:** Open the Desk. The What's New dialog should appear showing the new version's change log. Navigate to **Payroll Africa Settings** and confirm all previously-enabled countries are still enabled.

## Applying patches manually

Patches in `patches.txt` run automatically during `bench migrate`. To re-run a specific patch manually:

```bash
bench --site <site> execute payroll_africa.patches.fix_zambia_paye_annual_slab.execute
```

## Checking the installed version

```bash
bench --site <site> version
```

Or from the Desk: **Settings → About → Installed Apps**.

## Known migration notes

- **v0.0.2 upgrade:** The `Salary Slip.validate` hook (`doc_events`) is removed. If you have any customisation that depended on Payroll Africa running on `validate` (before `submit`), test thoroughly.
- **v0.0.3 upgrade:** 16 additional Currency records are created for newly-added countries. If your ERPNext already has these currencies under a different name format, `_ensure_currencies()` will rename them to the ISO code format.
