---
title: Using the Standalone Deduction Calculator API
order: 50
---

You can calculate statutory deductions for any supported country **without creating a Salary Slip** using `payroll_africa.api.calculate_deductions`. This is useful for building custom calculators, checking deduction amounts before processing payroll, or integrating with external payroll systems.

## API: `calculate_deductions`

Endpoint: `payroll_africa.api.calculate_deductions`  
Permission required: **read** on Salary Slip.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `country` | string | Yes | Country name from the supported list (e.g. `"Kenya"`, `"South Africa"`) |
| `gross_pay` | float | Yes | Monthly gross pay amount in the country's currency |
| `basic_pay` | float | No | Monthly basic pay; defaults to `gross_pay` if not provided |

The function creates a minimal mock salary slip (`gross_pay` and `earnings` with one Basic Salary row) and passes it to the country's calculator. This means the results depend on the current rates in the country's Settings DocType.

### Response

```json
{
  "country": "Kenya",
  "gross_pay": 150000.0,
  "basic_pay": 150000.0,
  "deductions": [
    {"component": "NSSF Employee",         "amount": 6480.0,    "is_employer_only": false},
    {"component": "SHIF",                   "amount": 4125.0,    "is_employer_only": false},
    {"component": "Housing Levy",           "amount": 2250.0,    "is_employer_only": false},
    {"component": "PAYE",                   "amount": 33526.85,  "is_employer_only": false},
    {"component": "NSSF Employer",          "amount": 6480.0,    "is_employer_only": true},
    {"component": "Employer Housing Levy",  "amount": 2250.0,    "is_employer_only": true},
    {"component": "NITA",                   "amount": 50.0,      "is_employer_only": true}
  ],
  "employee_total": 46381.85,
  "employer_total": 8780.0,
  "net_pay": 103618.15,
  "cost_to_company": 158780.0
}
```

This is the actual response from the sandbox site for `calculate_deductions("Kenya", 150000)` with the Kenya Payroll Settings in effect. Key calculations:

- **NSSF Employee:** Tier I = 6% × min(9,000, 150,000) = **540**; Tier II = min(6% × (150,000 − 9,000), 5,940) = min(8,460, 5,940) = **5,940**; total **6,480**.
- **SHIF:** 2.75% × 150,000 = **4,125** (minimum 300 not triggered).
- **Housing Levy (AHL):** 1.5% × 150,000 = **2,250**.
- **Taxable income:** 150,000 − 6,480 − 4,125 − 2,250 = **137,145** (monthly KES).
- **PAYE on 137,145 using monthly bands:** first 24,000 @ 10% = 2,400; next 8,333 (24,001–32,333) @ 25% = 2,083.25; remaining 104,812 (32,334–137,145) @ 30% = 31,443.60; gross tax 35,926.85 − personal relief 2,400 = **33,526.85**.
- **Net pay:** 150,000 − 6,480 − 4,125 − 2,250 − 33,526.85 = **103,618.15**.

### Calling from Python console

```python
# bench --site <site> console
import frappe
from payroll_africa.api import calculate_deductions

frappe.set_user("hr.manager@example.com")  # any user with read on Salary Slip
result = calculate_deductions(country="Kenya", gross_pay=150000)
print(result)
```

### Calling via the Frappe REST API

```bash
curl -X POST https://<site>/api/method/payroll_africa.api.calculate_deductions \
  -H "Content-Type: application/json" \
  -d '{"country": "Kenya", "gross_pay": 150000}' \
  --cookie "sid=<session-id>"
```

### Error responses

| Condition | Error message |
|-----------|--------------|
| Country not in the registry | `"Country {country} is not supported. Supported countries: …"` |
| Country enabled but settings not found | `"Payroll settings not found for {country}"` |
| Caller lacks Salary Slip read permission | 403 Permission Error |

## API: `get_supported_countries`

Returns a sorted list of all 54 country names that have a registered calculator. This list does not filter by enabled/disabled status in Payroll Africa Settings.

Endpoint: `payroll_africa.api.get_supported_countries`  
Permission required: any logged-in user. The method is `@frappe.whitelist()` without `allow_guest`, so guests get a permission error; no DocType permission is checked.

```bash
curl -H "Authorization: token <api_key>:<api_secret>" \
  https://<site>/api/method/payroll_africa.api.get_supported_countries
```

Response (truncated):

```json
{
  "message": [
    "Algeria", "Angola", "Benin", "Botswana", "Burkina Faso",
    "Burundi", "Cabo Verde", "Cameroon", "Central African Republic",
    "Chad", "Comoros", "Congo", "Congo, The Democratic Republic of the",
    ...
    "Zimbabwe"
  ]
}
```

The Frappe country name for the DRC is `"Congo, The Democratic Republic of the"` — use this exact string as the `country` argument for DRC calculations.
