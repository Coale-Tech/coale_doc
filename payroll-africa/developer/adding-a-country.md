---
title: Adding a New Country
order: 40
---

This page gives a step-by-step guide to adding a new country to Payroll Africa. Use an existing Tier-2 or Tier-3 country's code as a reference.

## Prerequisites

- You need the statutory rates from the country's tax authority (income tax brackets, social contribution rates and caps).
- The Frappe ISO country name must match exactly what is stored in `Company.country` for companies in that country (check the `Country` DocType in any Frappe installation).

---

## Step 1: Create the Settings DocType

1. Go to **Frappe → DocType → New DocType**.
2. Name it `<Country> Payroll Settings` (e.g. `Fictional Land Payroll Settings`).
3. Module: `Payroll Africa`.
4. Type: Single (one record per site, no naming).
5. Add fields for every rate, cap, floor, and band the calculator will read from settings:
   - Use `Currency` type for monetary thresholds (caps, minimums).
   - Use `Float` type for percentages.
   - Use a child table if you need multi-row bands (create a `<Country> <Band> Band` child DocType with `from_amount`, `to_amount`, `rate` fields).
6. Save and migrate: `bench --site <site> migrate`.

---

## Step 2: Create a band child table (if needed)

If the statutory scheme has progressive bands (e.g. income tax):

1. Create a child DocType `<Country> Tax Band` with fields: `from_amount` (Currency), `to_amount` (Currency), `rate` (Float).
2. Link it to the Settings DocType as a Table field named `tax_bands`.
3. Migrate again.

---

## Step 3: Write the calculator

Create `payroll_africa/calculators/<country_snake_case>.py`:

```python
from frappe.utils import flt
from payroll_africa.calculators.base import BaseCalculator


class FictionalLandCalculator(BaseCalculator):
    """Fictional Land statutory deduction calculator."""

    def compute(self, salary_slip):
        gross = self.get_gross_pay(salary_slip)
        results = {}

        # Example: 5% social contribution, employee
        sc_rate = flt(self.settings.sc_employee_rate, 0) / 100
        sc_amount = flt(gross * sc_rate, 2)
        results["SC Employee FL"] = {"amount": sc_amount, "is_employer_only": False}

        # Example: 7% social contribution, employer
        empr_rate = flt(self.settings.sc_employer_rate, 0) / 100
        results["SC Employer FL"] = {
            "amount": flt(gross * empr_rate, 2),
            "is_employer_only": True,
        }

        return results
```

**Naming convention for components:** suffix the country's ISO-3166-1-alpha-2 code with a space separator (e.g. `"SC Employee FL"` for Fictional Land with ISO code `FL`). Add the suffix to `VALID_SUFFIXES` in `engine/registry.py`.

---

## Step 4: Register the calculator

In `engine/registry.py`, add to both maps:

```python
COUNTRY_MAP = {
    # ... existing ...
    "Fictional Land": "payroll_africa.calculators.fictional_land.FictionalLandCalculator",
}

SETTINGS_MAP = {
    # ... existing ...
    "Fictional Land": "Fictional Land Payroll Settings",
}

VALID_SUFFIXES = {
    # ... existing ...
    "FL",
}
```

---

## Step 5: Add the enable flag and suffix

In `boot.py`, add entries to both maps:

```python
COUNTRY_FIELD_MAP = {
    # ... existing ...
    "Fictional Land": "enable_fictional_land",
}

COUNTRY_SUFFIX_MAP = {
    # ... existing ...
    "Fictional Land": "FL",   # ISO-3166-1-alpha-2 code
}
```

`COUNTRY_SUFFIX_MAP` is injected into the Desk boot payload so the Salary Structure form can filter salary components for disabled countries.
---

## Step 6: Add the enable checkbox to Payroll Africa Settings

Open the `Payroll Africa Settings` DocType definition and add a `Check` field:
- Fieldname: `enable_fictional_land`
- Label: Enable Fictional Land
- Default: 0

Group it with other countries of the same tier.

---

## Step 7: Write the setup function

In `setup.py`, add a `setup_fictional_land()` function following the pattern of existing countries:

```python
def setup_fictional_land():
    """Set up Fictional Land payroll components and default settings."""
    _create_fictional_land_settings()
    _create_fictional_land_salary_components()
    # Optionally create a Salary Structure template:
    _create_salary_structure("Fictional Land Payroll Template", "FLX", [
        "SC Employee FL",
        "SC Employer FL",
    ])


def _create_fictional_land_settings():
    if frappe.db.exists("Fictional Land Payroll Settings"):
        return
    doc = frappe.new_doc("Fictional Land Payroll Settings")
    doc.sc_employee_rate = 5.0
    doc.sc_employer_rate = 7.0
    doc.flags.ignore_permissions = True
    doc.insert()


def _create_fictional_land_salary_components():
    _upsert_salary_component({
        "salary_component": "SC Employee FL",
        "salary_component_abbr": "SCEFL",
        "type": "Deduction",
        "exempted_from_income_tax": 0,
    })
    _upsert_salary_component({
        "salary_component": "SC Employer FL",
        "salary_component_abbr": "SCEFLE",
        "type": "Employer Contribution",
        "statistical_component": 0,
        "do_not_include_in_total": 0,
    })
```

Add `setup_fictional_land` to the list in `_run_setup()`.

Also register the new artifacts for removal on uninstall. In `setup.py`:

- Add `"Fictional Land Payroll Template"` to `_remove_salary_structures()` if you created a template.
- Add any new salary components (e.g. `"SC Employee FL"`, `"SC Employer FL"`) to `_PAYROLL_AFRICA_SALARY_COMPONENTS`.
- Add any new Income Tax Slab names to `_remove_income_tax_slabs()`.

---

## Step 8: Add the country to the sidebar

The workspace sidebar JS (`payroll_africa_sidebar.js`) uses a hardcoded `ALL_COUNTRIES` array. Add the country's sidebar display label to the appropriate regional group:

```javascript
const ALL_COUNTRIES = [
    // ... existing ...
    "Fictional Land",  // add in the correct regional group
];
```

If the sidebar display name differs from the Frappe ISO name (like `"DRC"` for `"Congo, The Democratic Republic of the"`), add an alias to `COUNTRY_ALIASES`:

```javascript
const COUNTRY_ALIASES = {
    "DRC": "Congo, The Democratic Republic of the",
    "FL": "Fictional Land",  // only if labels differ
};
```

---

## Step 9: Write a report (optional)

Create a report folder `payroll_africa/report/<country_snake_case>_<report_type>/` and implement it following the existing report pattern. Register it via a Report DocType JSON. See [Reports](../reports/README.md) for the list of existing reports.

---

## Step 10: Write tests

Create `payroll_africa/tests/test_<country_snake_case>_calculator.py`:

```python
import unittest
from unittest.mock import MagicMock
from payroll_africa.calculators.fictional_land import FictionalLandCalculator


class TestFictionalLandCalculator(unittest.TestCase):
    def setUp(self):
        settings = MagicMock()
        settings.sc_employee_rate = 5
        settings.sc_employer_rate = 7
        self.calc = FictionalLandCalculator(settings)

    def _slip(self, gross):
        slip = MagicMock()
        slip.gross_pay = gross
        slip.earnings = []
        return slip

    def test_employee_contribution(self):
        r = self.calc.compute(self._slip(10000))
        self.assertAlmostEqual(r["SC Employee FL"]["amount"], 500.0)
        self.assertFalse(r["SC Employee FL"]["is_employer_only"])

    def test_employer_contribution(self):
        r = self.calc.compute(self._slip(10000))
        self.assertAlmostEqual(r["SC Employer FL"]["amount"], 700.0)
        self.assertTrue(r["SC Employer FL"]["is_employer_only"])

    def test_zero_gross(self):
        r = self.calc.compute(self._slip(0))
        self.assertEqual(r["SC Employee FL"]["amount"], 0.0)


if __name__ == "__main__":
    unittest.main()
```

Run without a Frappe site:
```bash
cd /path/to/bench
env/bin/python -m unittest payroll_africa.tests.test_fictional_land_calculator -v
```

---

## Step 11: Update the README row

Add the new country to the README table in `/Users/mac/ERPNext/coale_docs/payroll-africa/README.md` (or `getting-started/`) and create a country reference page at `countries/<slug>.md`.
