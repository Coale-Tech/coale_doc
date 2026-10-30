---
title: Payroll Africa Settings
order: 30
---

**Payroll Africa Settings** is a single DocType (one record per site) that controls whether the engine runs at all and which countries are active. Open it at `/desk/payroll-africa-settings` or from the **Payroll Africa** workspace.

![Payroll Africa Settings form showing enabled countries](../images/payroll-africa-settings-01-form.png)

## Fields

### Master toggle

| Field label | Fieldname | Type | Default | Description |
|-------------|-----------|------|---------|-------------|
| Enable Payroll Africa | `enabled` | Check | 1 | Master switch. When off, `apply_regional_deductions` returns immediately for every employee — no deductions are computed and no rows are modified. Turn this off only during emergency rollback; disabling it mid-period means slips saved while it was off will not have statutory rows. |

### Enabled Countries — Tier 1

The **Enabled Countries** section (depends on `enabled = 1`) contains checkboxes for the 21 highest-priority countries. All default to **1** (enabled) at install time.

| Field label | Fieldname | Default |
|-------------|-----------|---------|
| Kenya | `enable_kenya` | 1 |
| Uganda | `enable_uganda` | 1 |
| Tanzania | `enable_tanzania` | 1 |
| Rwanda | `enable_rwanda` | 1 |
| Burundi | `enable_burundi` | 1 |
| Malawi | `enable_malawi` | 1 |
| Ghana | `enable_ghana` | 1 |
| Ethiopia | `enable_ethiopia` | 1 |
| South Africa | `enable_south_africa` | 1 |
| Zambia | `enable_zambia` | 1 |
| DRC | `enable_drc` | 1 |
| Nigeria | `enable_nigeria` | 1 |
| Mozambique | `enable_mozambique` | 1 |
| Angola | `enable_angola` | 1 |
| Egypt | `enable_egypt` | 1 |
| Botswana | `enable_botswana` | 1 |
| Morocco | `enable_morocco` | 1 |
| Ivory Coast | `enable_ivory_coast` | 1 |
| Tunisia | `enable_tunisia` | 1 |
| Namibia | `enable_namibia` | 1 |
| Madagascar | `enable_madagascar` | 1 |

### Tier 2 — West, Central & Southern Africa

This section (depends on `enabled = 1`) contains 14 countries. All default to **0** (disabled) at install; turn on only the countries where you have employees.

| Field label | Fieldname | Default |
|-------------|-----------|---------|
| Algeria | `enable_algeria` | 0 |
| Senegal | `enable_senegal` | 0 |
| Cameroon | `enable_cameroon` | 0 |
| Mauritius | `enable_mauritius` | 0 |
| Zimbabwe | `enable_zimbabwe` | 0 |
| Mali | `enable_mali` | 0 |
| Niger | `enable_niger` | 0 |
| Burkina Faso | `enable_burkina_faso` | 0 |
| Benin | `enable_benin` | 0 |
| Gabon | `enable_gabon` | 0 |
| Congo | `enable_congo` | 0 |
| Guinea | `enable_guinea` | 0 |
| Togo | `enable_togo` | 0 |
| Seychelles | `enable_seychelles` | 0 |

### Tier 4 — Additional Countries

This section contains the remaining 19 countries. All default to **0**.

| Field label | Fieldname | Default |
|-------------|-----------|---------|
| Cabo Verde | `enable_cabo_verde` | 0 |
| Central African Republic | `enable_central_african_republic` | 0 |
| Chad | `enable_chad` | 0 |
| Comoros | `enable_comoros` | 0 |
| Djibouti | `enable_djibouti` | 0 |
| Equatorial Guinea | `enable_equatorial_guinea` | 0 |
| Eritrea | `enable_eritrea` | 0 |
| Eswatini | `enable_eswatini` | 0 |
| Gambia | `enable_gambia` | 0 |
| Guinea-Bissau | `enable_guinea_bissau` | 0 |
| Lesotho | `enable_lesotho` | 0 |
| Liberia | `enable_liberia` | 0 |
| Libya | `enable_libya` | 0 |
| Mauritania | `enable_mauritania` | 0 |
| Sao Tome and Principe | `enable_sao_tome` | 0 |
| Sierra Leone | `enable_sierra_leone` | 0 |
| Somalia | `enable_somalia` | 0 |
| South Sudan | `enable_south_sudan` | 0 |
| Sudan | `enable_sudan` | 0 |

## Permissions

| Role | Read | Write | Create | Delete |
|------|------|-------|--------|--------|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| HR Manager | ✓ | ✓ | — | — |

## What happens when a country is enabled or disabled

### Enabling a country
- Its salary components become visible in Salary Structure component dropdowns (the `get_filtered_salary_components` whitelist API re-runs on each search).
- The engine processes employees mapped to that country on the next Salary Slip save.
- Existing submitted slips are unaffected.

### Disabling a country
- The engine's `_is_country_enabled()` check returns `False`, so `apply_regional_deductions` returns early for employees in that country.
- The country's settings link and report links disappear from the workspace sidebar on the next page load (driven by `payroll_africa_sidebar.js` reading `boot.payroll_africa_enabled_countries`).
- Salary Component search filters exclude the country's components.
- No boot cache restart is needed; the boot cache (`payroll_africa_enabled_countries`) expires after 1 hour and is cleared on save.

## Boot cache

On each browser load, `extend_bootinfo` pushes the list of enabled country names into `bootinfo.payroll_africa_enabled_countries` (cached in Redis for 1 hour). The sidebar JS reads this list to show/hide country sections. If you change settings and do not see the sidebar update, reload the page; the cache refreshes automatically on each save.

## Related pages

- [First Run and Country Setup](first-run.md)
- [Country Resolution](country-resolution.md)
- [Countries](../countries/README.md)
