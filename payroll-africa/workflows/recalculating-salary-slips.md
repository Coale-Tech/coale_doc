---
title: Recalculating Draft Salary Slips After a Rate Change
order: 40
---

After you update a country's Settings DocType with new statutory rates, any **draft** Salary Slips that were already generated (before the rate change) still hold the old amounts. The `recalculate_salary_slips` API recalculates deductions on those slips by re-saving each one, which triggers `apply_regional_deductions` again with the new rates.

Only **draft** (docstatus = 0) slips whose `posting_date` falls between `from_date` and `to_date` are touched. Submitted and cancelled slips are never modified. Each slip is saved with `ignore_permissions`; the only permission check is the up-front **write** on Salary Slip.

## API: `recalculate_salary_slips`

Endpoint: `payroll_africa.api.recalculate_salary_slips`  
Permission required: **write** on Salary Slip.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `country` | string | Yes | Country name as it appears in the registry (e.g. `"Kenya"`, `"Zambia"`) |
| `from_date` | string | Yes | Start of the date range for `posting_date` (YYYY-MM-DD) |
| `to_date` | string | Yes | End of the date range (YYYY-MM-DD) |
| `company` | string | No | Limit to slips from a specific company |

### Response

```json
{
  "updated": 5,
  "errors": [],
  "message": "5 salary slip(s) recalculated for Kenya"
}
```

`errors` lists the names of slips that failed to save. The traceback of each failure is in **Error Log**, titled `Recalculate failed: <slip name>`.

When no employee matches, the response has no `errors` key:

```json
{"updated": 0, "message": "No employees found for Kenya"}
```

### How employee matching works

The API picks employees in this order (`api.py`, `recalculate_salary_slips`):

1. Employees whose **Employee** `payroll_country` equals `country` (and whose `company` equals `company`, if you pass one).
2. Only if step 1 finds nobody **and** you passed `company`: if that company's `country` equals `country`, all of its employees with an empty `payroll_country`.

This is narrower than how the engine resolves a slip's country (see [Country Resolution](../getting-started/country-resolution.md)):

- The Salary Structure Assignment `payroll_country` is ignored.
- Without `company`, employees who get their country only from their company are never found.
- Once step 1 finds anyone, employees that inherit the country from the company are skipped, even when you pass `company`.

> **Tip:** on the sample site, 55 of 63 employees have `payroll_country` set on the Employee record, and no Salary Structure Assignment has it. For employees without the field, call the API once per company and pass `company`.

### Calling from the console

```python
# bench --site <site> console
import frappe
from payroll_africa.api import recalculate_salary_slips

frappe.set_user("Administrator")
result = recalculate_salary_slips(
    country="Kenya",
    from_date="2026-03-01",
    to_date="2026-03-31",
)
frappe.db.commit()
print(result)
# Example shape: {'updated': 5, 'errors': [], 'message': '5 salary slip(s) recalculated for Kenya'}
```

### Calling from the Frappe client (JavaScript)

```javascript
frappe.call({
    method: "payroll_africa.api.recalculate_salary_slips",
    args: {
        country: "Kenya",
        from_date: "2026-03-01",
        to_date: "2026-03-31",
    },
    callback(r) {
        console.log(r.message);
    },
});
```

## API: `recalculate_all_countries`

Endpoint: `payroll_africa.api.recalculate_all_countries`  
Permission required: **write** on Salary Slip.

Calls `recalculate_salary_slips` once for every country returned by `payroll_africa.boot.get_enabled_countries()`, passing the same `from_date`, `to_date` and `company`. Useful after a multi-country bulk rate update. When `company` is set, the step-2 fallback above only works for that company's own country.

If Payroll Africa Settings is disabled or no country is enabled, it returns `{"updated": 0, "message": "No countries are enabled in Payroll Africa Settings"}`.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from_date` | string | Yes | Start date |
| `to_date` | string | Yes | End date |
| `company` | string | No | Limit to one company |

### Response

```json
{
  "updated": 12,
  "errors": [],
  "by_country": {
    "Kenya": {"updated": 5, "errors": [], "message": "5 salary slip(s) recalculated for Kenya"},
    "Zambia": {"updated": 7, "errors": [], "message": "7 salary slip(s) recalculated for Zambia"},
    "Ghana": {"updated": 0, "message": "No employees found for Ghana"}
  },
  "message": "12 salary slip(s) recalculated across 54 countries"
}
```

The count in `message` is the number of enabled countries, not the number of countries that had slips. The JSON above is illustrative; the shape and message strings come from `api.py`.

## When to recalculate

- After updating any rate, ceiling, or band in a country Settings DocType.
- After updating an Income Tax Slab (Kenya PAYE).
- After correcting a draft slip's gross pay (re-save is sufficient in this case, but the API is useful for bulk re-saves).

## When NOT to recalculate

- On **submitted** slips — the API does not touch them, and you should cancel/amend through the normal accounting workflow instead.
- When only **future** slips are affected — the engine reads current rates at each save, so a future Payroll Entry will automatically pick up the new rates.
