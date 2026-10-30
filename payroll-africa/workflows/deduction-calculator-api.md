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
    {"component": "NSSF Employee", "amount": 2160.0, "is_employer_only": false},
    {"component": "SHIF",          "amount": 4125.0, "is_employer_only": false},
    {"component": "Housing Levy",  "amount": 2250.0, "is_employer_only": false},
    {"component": "NSSF Employer", "amount": 2160.0, "is_employer_only": true},
    {"component": "Employer Housing Levy", "amount": 2250.0, "is_employer_only": true},
    {"component": "NITA",          "amount": 50.0,   "is_employer_only": true}
  ],
  "employee_total": 8535.0,
  "employer_total": 4460.0,
  "net_pay": 141465.0,
  "cost_to_company": 154460.0
}
```

This is the actual response from the sandbox site for `calculate_deductions("Kenya", 150000)` with the Kenya Payroll Settings described in [Kenya](../countries/kenya.md). NSSF Employee 2,160 is Tier I 1,080 plus Tier II 1,080 (both at their caps); SHIF is 2.75% of 150,000; Housing Levy is 1.5% of 150,000.

> **Note:** Kenya PAYE is not in the response. For Kenya, PAYE is computed by HRMS from the Income Tax Slab on a real Salary Slip, not by the calculator, so use a draft Salary Slip to see PAYE.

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
