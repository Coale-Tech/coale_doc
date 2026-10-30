---
title: Registry
order: 30
---

The registry (`payroll_africa/engine/registry.py`) is the single authoritative mapping that connects a country name to its calculator class and its Settings DocType. It also defines the set of valid component suffixes.

## COUNTRY_MAP

Maps the Frappe ISO country name (exactly as stored in `Company.country` and the Country DocType) to the dotted Python path of the calculator class:

```python
COUNTRY_MAP = {
    "Kenya": "payroll_africa.calculators.kenya.KenyaCalculator",
    "Uganda": "payroll_africa.calculators.uganda.UgandaCalculator",
    "Tanzania": "payroll_africa.calculators.tanzania.TanzaniaCalculator",
    # ... 54 entries total
    "Sudan": "payroll_africa.calculators.sudan.SudanCalculator",
}
```

All 54 supported countries are in `COUNTRY_MAP`. The `is_supported_country(country)` and `get_supported_countries()` helpers read from this map.

## SETTINGS_MAP

Maps the same ISO country name to the name of the per-country Settings DocType:

```python
SETTINGS_MAP = {
    "Kenya": "Kenya Payroll Settings",
    "Uganda": "Uganda Payroll Settings",
    # ...
    "Congo, The Democratic Republic of the": "DRC Payroll Settings",
    # ...
    "Sudan": "Sudan Payroll Settings",
}
```

The DocType name follows the pattern `<Country> Payroll Settings` except for DRC, where it is `DRC Payroll Settings` (short form).

## VALID_SUFFIXES

A set of two-letter ISO-3166-1-alpha-2 country codes used as component name suffixes, plus an empty string for Kenya components:

```python
VALID_SUFFIXES = {
    "UG", "TZ", "RW", "BI", "ZM", "MW", "CD", "NG", "MZ", "AO",
    "GH", "ET", "ZA", "EG", "BW", "MA", "CI", "TN", "NA", "MG",
    "DZ", "SN", "CM", "MU", "ZW", "ML", "NE", "BF", "BJ", "GA",
    "CG", "GN", "TG", "SC",
    "CV", "CF", "TD", "KM", "DJ", "GQ", "ER", "SZ", "GM", "GW",
    "LS", "LR", "LY", "MR", "ST", "SL", "SO", "SS", "SD",
    ""  # Kenya (no suffix)
}
```

This set is used by `get_filtered_salary_components` on the server side to validate the `disabled_suffixes` list supplied by the client.

## get_calculator(country)

```python
def get_calculator(country):
    if country not in COUNTRY_MAP:
        return None
    settings = get_country_settings(country)
    if not settings:
        settings = frappe._dict()  # hardcoded defaults apply
    calculator_class = frappe.get_attr(COUNTRY_MAP[country])
    return calculator_class(settings)
```

- Returns `None` if the country is not in `COUNTRY_MAP`.
- If the Settings DocType has no record (e.g. `after_migrate` has not run yet), passes an empty `frappe._dict()` so calculators relying on hardcoded defaults still produce output.

## get_country_settings(country)

```python
def get_country_settings(country):
    doctype = SETTINGS_MAP.get(country)
    if not doctype:
        return None
    try:
        return frappe.get_cached_doc(doctype)
    except frappe.DoesNotExistError:
        return None
```

Uses `frappe.get_cached_doc` for per-request caching. Swallows `DoesNotExistError` so a missing settings record does not crash the slip save.

## Adding a new country to both maps

When adding a new country, you must update both `COUNTRY_MAP` and `SETTINGS_MAP`:

```python
# In engine/registry.py

COUNTRY_MAP = {
    # ... existing entries ...
    "Fictional Land": "payroll_africa.calculators.fictional_land.FictionalLandCalculator",
}

SETTINGS_MAP = {
    # ... existing entries ...
    "Fictional Land": "Fictional Land Payroll Settings",
}
```

You must also add `"Fictional Land": "enable_fictional_land"` to `COUNTRY_FIELD_MAP` in `boot.py` and implement the full setup function. See [Adding a New Country](adding-a-country.md) for the complete step-by-step guide.
