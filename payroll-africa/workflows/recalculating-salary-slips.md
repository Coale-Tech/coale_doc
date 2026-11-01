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

When no slip exists in the date range, the response is:

```json
{"updated": 0, "errors": [], "message": "No draft salary slips found for the given date range."}
```

When slips exist but none resolve to the requested country, the response is:

```json
{"updated": 0, "errors": [], "message": "No employees found for Kenya"}
```

### How country matching works

The API collects **all** draft slips in the date/company range, then for each slip calls `get_employee_country(employee, company, salary_structure, start_date)` — the same resolver the engine uses when saving a slip. A slip is recalculated only if its resolved country matches the requested `country`.

Resolution order (mirrors the engine exactly):

1. **Salary Structure Assignment `payroll_country`** — effective for the slip's `start_date`.
2. **Employee `payroll_country`** — if SSA has no value.
3. **Company `country`** — if the Employee field is also empty.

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
