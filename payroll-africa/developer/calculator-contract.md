---
title: Calculator Contract
order: 20
---

Every country calculator inherits from `payroll_africa.calculators.base.BaseCalculator` and must implement the `compute()` method. This page describes the full contract.

## BaseCalculator

Defined in `payroll_africa/calculators/base.py`:

```python
class BaseCalculator:
    def __init__(self, settings):
        self.settings = settings

    def compute(self, salary_slip) -> dict:
        raise NotImplementedError

    def get_gross_pay(self, salary_slip) -> float:
        return flt(salary_slip.gross_pay)

    def get_basic_pay(self, salary_slip) -> float:
        """Extract Basic Salary from earnings table; falls back to gross_pay."""
        for row in salary_slip.earnings or []:
            if getattr(row, "salary_component", "") == "Basic Salary":
                return flt(row.amount)
        return self.get_gross_pay(salary_slip)

    def validate_settings(self):
        """Override in subclass to validate required settings fields."""
        pass
```

## compute() return shape

`compute(salary_slip)` must return a plain `dict` mapping component names to component data dicts:

```python
{
    "Component Name": {
        "amount": float,          # employee-visible deduction amount
        "is_employer_only": bool, # True = cost to employer, not deducted from employee
    },
    # ... one entry per statutory component
}
```

### Rules

- **Keys** are the exact `Salary Component` names as they appear in the database (case-sensitive). If a component does not exist, `_set_component_amount` will log an error and skip it.
- **`amount`** is in the company's local currency. Use `round(flt(value), 2)` for rounding within the calculator. **Do not** use `flt(value, 2)` — that calls `frappe.utils.rounded()` which requires a live database context and raises `AttributeError` in unit tests.
- **`is_employer_only`**: when `True`, the amount increases the cost-to-company but is not deducted from the employee's net pay. The engine routes such rows to `employer_contributions` (or `deductions` with `statistical_component=1` if the table is absent).
- **PAYE handling** — some calculators return PAYE in `compute()` (see below); others leave it to the HRMS Income Tax Slab. Both approaches are valid; they must not be mixed for the same country.
- Return an empty `{}` if no statutory deductions apply (e.g. the salary slip covers a period before the law was effective, or the gross pay is zero and all formulas yield zero).

## PAYE handling

Two patterns are used across the 54 countries:

| Pattern | Who computes PAYE | Countries |
|---|---|---|
| **Calculator-owned PAYE** | The `compute()` method returns `"PAYE"` (or e.g. `"PAYE UG"`) in its output dict. The engine writes this value to the salary slip and it overrides whatever the HRMS Income Tax Slab calculated. | Kenya, Uganda, Botswana, Eswatini, Ghana, Lesotho, Liberia, Mauritius, Namibia, Seychelles, Sierra Leone, South Africa, Zimbabwe |
| **HRMS-delegated PAYE** | `compute()` does **not** include a PAYE key. HRMS computes income tax via the Income Tax Slab linked to the Salary Structure Assignment. | Tanzania, Rwanda, Burundi, and all other countries not in the left column |

When a calculator returns PAYE, NSSF/social contributions that are exempt from income tax should be computed first and passed as `allowable_deductions` to the tax function, so the taxable base is reduced correctly:

```python
# Pattern used by Kenya, Uganda, and similar calculators
allowable = nssf_employee + shif + housing_levy
paye = self._compute_paye(gross, allowable)
results["PAYE"] = {"amount": paye, "is_employer_only": False}
```

## Example: Kenya

```python
class KenyaCalculator(BaseCalculator):
    def compute(self, salary_slip):
        gross = self.get_gross_pay(salary_slip)
        results = {}

        # 1. NSSF Employee (exempt from income tax)
        nssf = self._compute_nssf(gross)
        results["NSSF Employee"] = {"amount": nssf["employee"], "is_employer_only": False}

        # 2. SHIF (exempt from income tax)
        shif_rate = flt(self.settings.shif_rate) / 100
        shif_min  = flt(self.settings.shif_minimum)
        shif = max(gross * shif_rate, shif_min) if gross > 0 else 0
        results["SHIF"] = {"amount": shif, "is_employer_only": False}

        # 3. Housing Levy employee portion (exempt from income tax per 2025 rules)
        emp_ahl = gross * (flt(self.settings.ahl_employee_rate) / 100)
        results["Housing Levy"] = {"amount": emp_ahl, "is_employer_only": False}

        # 4. PAYE — computed from monthly progressive bands; personal relief is a credit
        allowable = nssf["employee"] + shif + emp_ahl
        paye = self._compute_paye(gross, allowable)
        results["PAYE"] = {"amount": paye, "is_employer_only": False}

        # Employer-only components
        results["NSSF Employer"] = {"amount": nssf["employer"], "is_employer_only": True}
        empr_ahl = gross * (flt(self.settings.ahl_employer_rate) / 100)
        results["Employer Housing Levy"] = {"amount": empr_ahl, "is_employer_only": True}
        nita = flt(self.settings.nita_amount)
        if nita > 0:
            results["NITA"] = {"amount": nita, "is_employer_only": True}

        return results
```

For Kenya at KES 150,000 gross (2025/2026 rates — NSSF Year 4, SHIF 2.75%, AHL 1.5%, KRA monthly bands, personal relief KES 2,400/month):

| Component | Amount (KES) | Employee? |
|---|---|---|
| NSSF Employee | 6,480.00 | Yes (employee) |
| SHIF | 4,125.00 | Yes (employee) |
| Housing Levy | 2,250.00 | Yes (employee) |
| PAYE | 33,526.85 | Yes (employee) |
| NSSF Employer | 6,480.00 | Employer only |
| Employer Housing Levy | 2,250.00 | Employer only |
| NITA | 50.00 | Employer only |
| **Employee total** | **46,381.85** | |
| **Employer total** | **8,780.00** | |
| **Net pay** | **103,618.15** | |

Taxable income = 150,000 − 12,855 (NSSF 6,480 + SHIF 4,125 + Housing Levy 2,250) = **137,145 KES/month**.

## Helper methods

### get_gross_pay(salary_slip)

Returns `flt(salary_slip.gross_pay)`. Use this instead of `salary_slip.gross_pay` directly to guard against `None`.

### get_basic_pay(salary_slip)

Scans `salary_slip.earnings` for a row where `salary_component == "Basic Salary"` and returns `flt(row.amount)`. Falls back to `get_gross_pay()` if no Basic Salary row is found. Used by calculators (e.g. Zambia's NHIMA) where the base for a contribution is basic salary rather than gross.

### _num(field, default)

Returns the stored setting as a number, and `default` only when the field was never saved (`None`). An explicit `0` is honoured, so setting a rate to 0 in the Settings form turns that contribution off. Use it for rates, thresholds and deductions. Ceilings, minimum wages and caps keep the `flt(self.settings.x or N)` form, because a 0 there would silently zero the contribution.

### get_employee_age(salary_slip)

Returns the employee's age in whole years on the slip's end date, read from `Employee.date_of_birth`, or `None` when no date of birth is on file. Used by South Africa (age-based rebates) and Eswatini (secondary rebate at 60).

### validate_settings()

Called by the registry before returning the calculator. Override in subclasses that require specific settings to be non-null:

```python
def validate_settings(self):
    if not self.settings.napsa_employee_rate:
        frappe.throw(_("NAPSA employee rate is required in Zambia Payroll Settings"))
```

`validate_settings()` is not currently called by the engine automatically (the base class implementation is a no-op). It is available for development-time validation.

## Accessing settings

`self.settings` is the country's Settings document (a `frappe.Document` or `frappe._dict`), loaded by `get_country_settings()` in the registry. If the Settings DocType does not exist or has no record, the engine passes an empty `frappe._dict()` so the calculator must handle missing settings gracefully (return 0, not raise an exception).

## post_apply

> **Unverified:** The `post_apply` method is not present in `BaseCalculator` or any shipped calculator at the time of writing. If you find it referenced elsewhere, it may be a planned extension point that was not yet implemented.
