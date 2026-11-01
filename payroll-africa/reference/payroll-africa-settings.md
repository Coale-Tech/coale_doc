---
title: Payroll Africa Settings
order: 10
---

`Payroll Africa Settings` is a Single DocType (one instance, no naming series) that serves as the global on/off switch and per-country enable matrix. It is the first place to check when deductions are unexpectedly missing.

Source: `payroll_africa/payroll_africa/doctype/payroll_africa_settings/payroll_africa_settings.json`

![Payroll Africa Settings form](../images/payroll-africa-settings-01-form.png)

## DocType properties

| Property | Value |
|----------|-------|
| DocType | Payroll Africa Settings |
| Module | Payroll Africa |
| Is Single | Yes |
| Submittable | No |
| Created | 2026-03-01 |
| Last modified | 2026-06-03 |

## Field table

| Label | Fieldname | Type | Default | Depends on | Description |
|-------|-----------|------|---------|------------|-------------|
| Enable Payroll Africa | `enabled` | Check | 1 | — | Master toggle. When 0, `apply_regional_deductions` exits immediately for every employee; no statutory rows are computed. |
| — | `section_break_countries` | Section Break | — | `doc.enabled` | Section "Enabled Countries" — visible only when `enabled = 1`. |
| Kenya | `enable_kenya` | Check | 1 | — | Enable Kenya calculator and reports. |
| Uganda | `enable_uganda` | Check | 1 | — | Enable Uganda calculator and reports. |
| Tanzania | `enable_tanzania` | Check | 1 | — | Enable Tanzania calculator and reports. |
| Rwanda | `enable_rwanda` | Check | 1 | — | Enable Rwanda calculator and reports. |
| Burundi | `enable_burundi` | Check | 1 | — | Enable Burundi calculator and reports. |
| Malawi | `enable_malawi` | Check | 1 | — | Enable Malawi calculator and reports. |
| Ghana | `enable_ghana` | Check | 1 | — | Enable Ghana calculator and reports. |
| Ethiopia | `enable_ethiopia` | Check | 1 | — | Enable Ethiopia calculator and reports. |
| South Africa | `enable_south_africa` | Check | 1 | — | Enable South Africa calculator and reports. |
| — | `column_break_countries` | Column Break | — | — | Two-column layout for Tier 1. |
| Zambia | `enable_zambia` | Check | 1 | — | |
| DRC | `enable_drc` | Check | 1 | — | Maps to `"Congo, The Democratic Republic of the"` in the registry. |
| Nigeria | `enable_nigeria` | Check | 1 | — | |
| Mozambique | `enable_mozambique` | Check | 1 | — | |
| Angola | `enable_angola` | Check | 1 | — | |
| Egypt | `enable_egypt` | Check | 1 | — | |
| Botswana | `enable_botswana` | Check | 1 | — | |
| Morocco | `enable_morocco` | Check | 1 | — | |
| Ivory Coast | `enable_ivory_coast` | Check | 1 | — | Maps to `"Ivory Coast"` in the registry. |
| Tunisia | `enable_tunisia` | Check | 1 | — | |
| Namibia | `enable_namibia` | Check | 1 | — | |
| Madagascar | `enable_madagascar` | Check | 1 | — | |
| — | `section_break_tier2` | Section Break | — | `doc.enabled` | Section "Tier 2 — West, Central & Southern Africa". |
| Algeria | `enable_algeria` | Check | **0** | — | Default off. Enable when you have employees in Algeria. |
| Senegal | `enable_senegal` | Check | **0** | — | |
| Cameroon | `enable_cameroon` | Check | **0** | — | |
| Mauritius | `enable_mauritius` | Check | **0** | — | |
| Zimbabwe | `enable_zimbabwe` | Check | **0** | — | |
| Mali | `enable_mali` | Check | **0** | — | |
| — | `column_break_tier2` | Column Break | — | — | |
| Niger | `enable_niger` | Check | **0** | — | |
| Burkina Faso | `enable_burkina_faso` | Check | **0** | — | |
| Benin | `enable_benin` | Check | **0** | — | |
| Gabon | `enable_gabon` | Check | **0** | — | |
| Congo | `enable_congo` | Check | **0** | — | Congo-Brazzaville (`"Congo"` in the registry, distinct from DRC). |
| Guinea | `enable_guinea` | Check | **0** | — | |
| Togo | `enable_togo` | Check | **0** | — | |
| Seychelles | `enable_seychelles` | Check | **0** | — | |
| — | `section_break_tier4` | Section Break | — | `doc.enabled` | Section "Tier 4 — Additional Countries". |
| Cabo Verde | `enable_cabo_verde` | Check | **0** | — | |
| Central African Republic | `enable_central_african_republic` | Check | **0** | — | |
| Chad | `enable_chad` | Check | **0** | — | |
| Comoros | `enable_comoros` | Check | **0** | — | |
| Djibouti | `enable_djibouti` | Check | **0** | — | |
| Equatorial Guinea | `enable_equatorial_guinea` | Check | **0** | — | |
| Eritrea | `enable_eritrea` | Check | **0** | — | |
| Eswatini | `enable_eswatini` | Check | **0** | — | |
| Gambia | `enable_gambia` | Check | **0** | — | |
| — | `column_break_tier4` | Column Break | — | — | |
| Guinea-Bissau | `enable_guinea_bissau` | Check | **0** | — | |
| Lesotho | `enable_lesotho` | Check | **0** | — | |
| Liberia | `enable_liberia` | Check | **0** | — | |
| Libya | `enable_libya` | Check | **0** | — | |
| Mauritania | `enable_mauritania` | Check | **0** | — | |
| Sao Tome and Principe | `enable_sao_tome` | Check | **0** | — | Fieldname is `enable_sao_tome` (truncated). Registry key: `"Sao Tome and Principe"`. |
| Sierra Leone | `enable_sierra_leone` | Check | **0** | — | |
| Somalia | `enable_somalia` | Check | **0** | — | `SomaliaCalculator.compute()` returns `{}`. Somalia Payroll Settings has a **PIT Bands** table, but nothing reads it and no Income Tax Slab is created. |
| South Sudan | `enable_south_sudan` | Check | **0** | — | Same as Somalia: the calculator returns `{}` and the PIT Bands table in South Sudan Payroll Settings is unused. |
| Sudan | `enable_sudan` | Check | **0** | — | |

The labels above are the ones in `payroll_africa_settings.json`. Desk translates some of them on screen: on the sandbox the form shows **Côte d'Ivoire** for `enable_ivory_coast` and **Congo - Brazzaville** for `enable_congo`.

> **Note:** Each country Settings DocType also has an **Enabled (informational)** checkbox (relabelled in v0.0.4). No code reads it; the engine checks only the global **Enable Payroll Africa** toggle and the country's `enable_<country>` checkbox on this page. The per-country checkbox is a human-readable indicator, not a runtime gate.

## Permissions

| Role | Read | Write | Create | Delete |
|------|------|-------|--------|--------|
| System Manager | ✓ | ✓ | ✓ | ✓ |
| HR Manager | ✓ | ✓ | — | — |

## Controller

`payroll_africa_settings.py` has no validation. Its `on_update()` deletes the boot cache key `payroll_africa_enabled_countries`, publishes the realtime event `payroll_africa_settings_updated` to the saving user, and calls `frappe.clear_cache()`. Other users pick up the new country list on their next page load.

## Related pages

- [Payroll Africa Settings walkthrough](../getting-started/payroll-africa-settings.md)
- [Countries index](../countries/README.md)
