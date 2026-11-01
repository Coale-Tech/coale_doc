---
title: API Reference
order: 50
---

All whitelisted endpoints in `payroll_africa/api.py`. Every endpoint requires a valid Frappe session or API key.

## calculate_deductions

Compute statutory deductions for a country without creating a Salary Slip. Useful for UI previews, HR tooling, or integrations.

**Endpoint:** `payroll_africa.api.calculate_deductions`
**Method:** POST (Frappe whitelist default)
**Permission:** `Salary Slip` — read

### Arguments

| Argument | Type | Required | Description |
|---|---|---|---|
| `country` | string | yes | Frappe ISO country name, e.g. `"Kenya"` |
| `gross_pay` | float | yes | Monthly gross pay in the country's local currency |
| `basic_pay` | float | no | Monthly basic salary; defaults to `gross_pay` if omitted |

### Return shape

```json
{
    "country": "Kenya",
    "gross_pay": 50000.0,
    "basic_pay": 40000.0,
    "deductions": [
        { "component": "NSSF Employee",         "amount": 3000.0,  "is_employer_only": false },
        { "component": "SHIF",                  "amount": 1375.0,  "is_employer_only": false },
        { "component": "Housing Levy",           "amount": 750.0,   "is_employer_only": false },
        { "component": "PAYE",                  "amount": 5845.85, "is_employer_only": false },
        { "component": "NSSF Employer",         "amount": 3000.0,  "is_employer_only": true  },
        { "component": "Employer Housing Levy", "amount": 750.0,   "is_employer_only": true  },
        { "component": "NITA",                  "amount": 50.0,    "is_employer_only": true  }
    ],
    "employee_total": 10970.85,
    "employer_total": 3800.0,
    "net_pay": 39029.15,
    "cost_to_company": 53800.0
}
```

Note: For countries whose calculator computes PAYE (Kenya, Uganda, DRC and most others), PAYE appears in the `deductions` list and is included in `employee_total`. For countries that delegate PAYE to HRMS (Zambia, Malawi, Tanzania, Rwanda, Burundi, Nigeria, Mozambique, Angola), PAYE is not in this response — it is computed from the Income Tax Slab when a full Salary Slip is saved.

### Error responses

| Condition | Error message |
|---|---|
| `country` not in `COUNTRY_MAP` | `Country {country} is not supported. Supported countries: ...` |
| Country settings record missing | `Payroll settings not found for {country}` |
| Caller lacks `Salary Slip` read permission | `PermissionError` |

### Example (bench console)

```python
import frappe, json
frappe.set_user("Administrator")
from payroll_africa.api import calculate_deductions
result = calculate_deductions(country="Kenya", gross_pay=50000, basic_pay=40000)
print(json.dumps(result, indent=2))
```

**Verified output** (2025/2026 rates; NSSF Year 4; SHIF 2.75%; AHL 1.5%; KRA monthly bands; personal relief KES 2,400/month; NITA KES 50):

For Kenya KES 50,000 gross:
- NSSF Employee: KES 3,000.00 (Tier I KES 540 + Tier II KES 2,460)
- SHIF: KES 1,375.00 (2.75% of 50,000)
- Housing Levy (employee): KES 750.00 (1.5% of 50,000)
- PAYE: KES 5,845.85 (taxable = 44,875; KRA monthly progressive bands less KES 2,400 personal relief)
- NSSF Employer: KES 3,000.00
- Employer Housing Levy: KES 750.00
- NITA: KES 50.00 (flat)
- Employee total: KES 10,970.85
- Net pay: KES 39,029.15
- Employer total: KES 3,800.00
- Cost to company: KES 53,800.00

---

## get_supported_countries

Return the sorted list of all countries in `COUNTRY_MAP`.

**Endpoint:** `payroll_africa.api.get_supported_countries`
**Method:** POST
**Permission:** none (no `frappe.has_permission` check)

### Return shape

```json
["Algeria", "Angola", "Benin", ..., "Zimbabwe"]
```

54 entries sorted alphabetically.

---

## get_enabled_countries (boot.py)

Also whitelisted; returns only the countries enabled in Payroll Africa Settings.

**Endpoint:** `payroll_africa.boot.get_enabled_countries`
**Method:** POST
**Permission:** none

### Return shape

```json
["Kenya", "Uganda", "Tanzania"]
```

Returns `[]` if the master `enabled` switch is off.

---

## recalculate_salary_slips

Recalculate statutory deductions on all **draft** Salary Slips for a given country and date range. Call this after updating statutory rates.

**Endpoint:** `payroll_africa.api.recalculate_salary_slips`
**Method:** POST
**Permission:** `Salary Slip` — write

### Arguments

| Argument | Type | Required | Description |
|---|---|---|---|
| `country` | string | yes | Frappe ISO country name |
| `from_date` | string | yes | ISO date string, e.g. `"2026-03-01"` |
| `to_date` | string | yes | ISO date string, e.g. `"2026-03-31"` |
| `company` | string | no | Limit to slips for a specific company |

### Employee resolution

The endpoint finds employees by `Employee.payroll_country == country`. If no employees are found and a `company` is given, it falls back to employees at that company whose `payroll_country` is blank (inheriting `Company.country`).

### Return shape

```json
{
    "updated": 5,
    "errors": [],
    "message": "5 salary slip(s) recalculated for Kenya"
}
```

On partial failure, `errors` contains the Salary Slip names that raised exceptions. Each failed slip also logs a full traceback to the Error Log with title `Recalculate failed: <slip_name>`.

### Example

```python
from payroll_africa.api import recalculate_salary_slips
result = recalculate_salary_slips(
    country="Kenya",
    from_date="2026-03-01",
    to_date="2026-03-31",
)
# {"updated": 60, "errors": [], "message": "60 salary slip(s) recalculated for Kenya"}
```

---

## recalculate_all_countries

Convenience wrapper: recalculates every enabled country in a single call.

**Endpoint:** `payroll_africa.api.recalculate_all_countries`
**Method:** POST
**Permission:** `Salary Slip` — write

### Arguments

| Argument | Type | Required | Description |
|---|---|---|---|
| `from_date` | string | yes | Start date |
| `to_date` | string | yes | End date |
| `company` | string | no | Limit to one company |

### Return shape

```json
{
    "updated": 125,
    "errors": [],
    "by_country": {
        "Kenya":   { "updated": 60, "errors": [], "message": "60 salary slip(s) recalculated for Kenya" },
        "Uganda":  { "updated": 5,  "errors": [], "message": "5 salary slip(s) recalculated for Uganda" }
    },
    "message": "125 salary slip(s) recalculated across 2 countries"
}
```

---

## get_filtered_salary_components

A search-query endpoint for link-field autocomplete in Salary Structure. Excludes components whose names end with a disabled country suffix.

**Endpoint:** `payroll_africa.api.get_filtered_salary_components`
**Method:** POST
**Permission:** none (decorated with `@frappe.validate_and_sanitize_search_inputs`)
**Caller:** `payroll_africa_salary_structure.js` via `frm.set_query()`

### Arguments (Frappe link-query shape)

| Argument | Type | Description |
|---|---|---|
| `doctype` | string | `"Salary Component"` |
| `txt` | string | Search text |
| `searchfield` | string | Field to search on |
| `start` | int | Pagination offset |
| `page_len` | int | Page size |
| `filters` | dict | Must contain `disabled_suffixes`: list of two-letter suffix strings to exclude |

### Behaviour

- If `disabled_suffixes` is empty or all countries are enabled, returns all matching components (plain SQL `LIKE`).
- For each suffix in `disabled_suffixes` that is a member of `VALID_SUFFIXES`, appends a `NOT LIKE '% <SUFFIX>'` condition. Components whose name ends with ` <SUFFIX>` (note the leading space) are excluded.
- The empty string suffix `""` covers Kenya components; its exclusion is handled by a separate code path (a comment in the source notes this).

### Return shape

```json
[["NSSF Employee"], ["SHIF"], ["Housing Levy"]]
```

(Standard Frappe link-query rows: list of single-element lists.)

### Rate limiting

This endpoint is called on every keystroke in a Salary Component link field. No explicit rate limiting is applied; it relies on the Frappe session rate-limit middleware (`bench` default: 1,000 requests/minute per user).
