---
title: Boot Info and Country Flags
order: 20
---

When a user's browser loads the Frappe Desk, the server calls each app's `extend_bootinfo` hook. Payroll Africa uses this to push the list of enabled countries into the boot payload, which the browser then uses to hide disabled-country items from the sidebar and Salary Component dropdowns.

## COUNTRY_FIELD_MAP

Defined in `payroll_africa/boot.py`, `COUNTRY_FIELD_MAP` maps each supported country name (as used in `Employee.payroll_country` and `Company.country`) to the corresponding checkbox fieldname in **Payroll Africa Settings**:

```python
COUNTRY_FIELD_MAP = {
    "Kenya": "enable_kenya",
    "Uganda": "enable_uganda",
    "Tanzania": "enable_tanzania",
    "Rwanda": "enable_rwanda",
    "Burundi": "enable_burundi",
    "Zambia": "enable_zambia",
    "Malawi": "enable_malawi",
    "Congo, The Democratic Republic of the": "enable_drc",
    "Nigeria": "enable_nigeria",
    "Mozambique": "enable_mozambique",
    "Angola": "enable_angola",
    "Ghana": "enable_ghana",
    "Ethiopia": "enable_ethiopia",
    "South Africa": "enable_south_africa",
    "Egypt": "enable_egypt",
    "Botswana": "enable_botswana",
    "Morocco": "enable_morocco",
    "Ivory Coast": "enable_ivory_coast",
    "Tunisia": "enable_tunisia",
    "Namibia": "enable_namibia",
    "Madagascar": "enable_madagascar",
    # Tier 2
    "Algeria": "enable_algeria",
    "Senegal": "enable_senegal",
    "Cameroon": "enable_cameroon",
    "Mauritius": "enable_mauritius",
    "Zimbabwe": "enable_zimbabwe",
    "Mali": "enable_mali",
    # Tier 3
    "Niger": "enable_niger",
    "Burkina Faso": "enable_burkina_faso",
    "Benin": "enable_benin",
    "Gabon": "enable_gabon",
    "Congo": "enable_congo",
    "Guinea": "enable_guinea",
    "Togo": "enable_togo",
    "Seychelles": "enable_seychelles",
    # Tier 4
    "Cabo Verde": "enable_cabo_verde",
    "Central African Republic": "enable_central_african_republic",
    "Chad": "enable_chad",
    "Comoros": "enable_comoros",
    "Djibouti": "enable_djibouti",
    "Equatorial Guinea": "enable_equatorial_guinea",
    "Eritrea": "enable_eritrea",
    "Eswatini": "enable_eswatini",
    "Gambia": "enable_gambia",
    "Guinea-Bissau": "enable_guinea_bissau",
    "Lesotho": "enable_lesotho",
    "Liberia": "enable_liberia",
    "Libya": "enable_libya",
    "Mauritania": "enable_mauritania",
    "Sao Tome and Principe": "enable_sao_tome",
    "Sierra Leone": "enable_sierra_leone",
    "Somalia": "enable_somalia",
    "South Sudan": "enable_south_sudan",
    "Sudan": "enable_sudan",
}
```

The country name `"Congo, The Democratic Republic of the"` is the Frappe ISO country name for DRC; note that its field is `enable_drc` (short form). The sidebar uses the alias `"DRC"` as its display label, and `payroll_africa_sidebar.js` resolves this via `COUNTRY_ALIASES`.

## get_enabled_countries()

`payroll_africa.boot.get_enabled_countries()` is also a `@frappe.whitelist()` endpoint. It:

1. Loads `Payroll Africa Settings` (cached).
2. Returns `[]` if the master `enabled` checkbox is off.
3. Returns the list of country names for which `settings.get(field)` is truthy, iterating `COUNTRY_FIELD_MAP`.

## Boot cache

`extend_bootinfo` (registered in `hooks.py`) is called on every full Desk load:

```python
BOOT_CACHE_KEY = "payroll_africa_enabled_countries"

def extend_bootinfo(bootinfo):
    cached = frappe.cache.get_value(BOOT_CACHE_KEY)
    if cached is None:
        cached = get_enabled_countries()
        frappe.cache.set_value(BOOT_CACHE_KEY, cached, expires_in_sec=3600)
    bootinfo.payroll_africa_enabled_countries = cached
```

- The cache TTL is **3600 seconds** (1 hour).
- The cache key is cleared whenever `_run_setup()` enables a country (via `setup.py:_clear_boot_cache()`) and also when a new Company is inserted and its country is auto-enabled.
- If you manually toggle a country enable flag in Settings, run the following to clear the stale cache immediately:

```python
# bench --site <site> console
frappe.cache.delete_value("payroll_africa_enabled_countries")
frappe.db.commit()
```

After clearing the cache the next Desk load will re-populate `frappe.boot.payroll_africa_enabled_countries` with the updated list.

## Sidebar filtering

`payroll_africa_sidebar.js` (loaded globally via `app_include_js`) hides Payroll Africa workspace sidebar items for disabled countries. It runs on every page load and again whenever the Frappe router changes the route.

### How it works

1. Reads `frappe.boot.payroll_africa_enabled_countries` — a plain array of enabled country names, e.g. `["Kenya", "Uganda", "Tanzania"]`.
2. Builds a set of **disabled** sidebar display labels by comparing the full list (`ALL_COUNTRIES`) against the enabled set.
3. DRC is a special case: the workspace uses the label `"DRC"` but the boot payload contains `"Congo, The Democratic Republic of the"`. `COUNTRY_ALIASES` maps `"DRC"` → `"Congo, The Democratic Republic of the"` so both representations work.
4. Walks every `.sidebar-item-container` element. An item is hidden when its `.sidebar-item-label` text either equals a disabled country name exactly, or starts with the country name followed by a space (e.g. `"Kenya Reports"`, `"Kenya Payroll Settings"`).
5. Uses a `MutationObserver` to re-apply after Frappe re-renders the sidebar on navigation.
6. Also hooks `frappe.router.on("change")` for SPA-style route changes.

### What is hidden

Any sidebar section or link whose label starts with a disabled country name is hidden. If all countries are disabled (the `enabled` master switch is off), the boot list is empty and nothing is hidden (the script does not hide items when the list is absent).

### Limitations

The filter is display-only: the underlying Payroll Settings DocTypes remain accessible by URL. It does not prevent navigating directly to a disabled country's settings page.

## Salary Component dropdown filtering

`payroll_africa_salary_structure.js` (also loaded globally) restricts the **Salary Component** link fields in the **Salary Structure** form to components belonging to enabled countries.

![Salary Component list showing 142 statutory components created by Payroll Africa](../images/administration-salary-components-01-list.png)


### Component naming convention

Salary components follow a suffix convention:

| Country | Suffix(es) |
|---|---|
| Kenya | none (or `KE`) |
| Uganda | `UG` |
| Tanzania | `TZ` |
| Rwanda | `RW` |
| Burundi | `BI` |
| Zambia | `ZM` |
| Malawi | `MW` |
| DRC | `CD` |
| Nigeria | `NG` |
| Mozambique | `MZ` |
| Angola | `AO` |

The client-side script covers these 11 countries. Countries added in Tier 2–4 do not appear in `payroll_africa_salary_structure.js`'s `all_countries` map; their components are not filtered.

> **Unverified:** The Salary Structure form filter was implemented for the original 11 countries. Tier 2–4 country components (e.g. suffixes `GH`, `ET`, `ZA`) are not included in the client-side filter and will appear in the dropdown regardless of their country's enable flag.

### Server-side filter: get_filtered_salary_components

The server validates the filter through `payroll_africa.api.get_filtered_salary_components` (a `@frappe.whitelist()` search query endpoint). It accepts a `disabled_suffixes` list and excludes components whose name ends with `" <SUFFIX>"`. The full set of valid suffixes (`VALID_SUFFIXES`) is defined in `engine/registry.py` and includes all 54 country codes plus the empty string (for Kenya).

See [API Reference](../developer/api-reference.md) for the full endpoint signature.
