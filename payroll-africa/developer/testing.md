---
title: Testing
order: 70
---

Payroll Africa ships a test suite of 31 unit tests that run without a live Frappe site. They use Python's `unittest.mock.MagicMock` to supply settings and salary slip data.

## Test files

| File | Class | Tests | What it covers |
|---|---|---|---|
| `tests/test_kenya_calculator.py` | `TestKenyaCalculator` | 12 | NSSF Tier I/II computation, SHIF minimum floor, Housing Levy, NITA, full 50k computation, PAYE absent from results |
| `tests/test_zambia_calculator.py` | `TestZambiaCalculator` | 7 | NAPSA employee/employer under/over cap, NHIMA on basic pay only, zero gross, all components returned |
| `tests/test_engine.py` | `TestGetEmployeeCountry` | 4 | SSA → Employee → Company resolution priority, None when nothing set |
| `tests/test_engine.py` | `TestApplyRegionalDeductions` | 2 | Country-disabled early exit, component injection flow |
| `tests/test_engine.py` | `TestSetComponentAmount` | 3 | Update existing row, append new row (employee), employer component fallback |
| `tests/test_engine.py` | `TestRegistryHelpers` | 2 | `is_supported_country`, `get_supported_countries` |
| Additional test files | Various | 18 (not run here) | DRC, Botswana, Tier 2–4 calculators, API, reports |

## Running the tests

The 31 tests that cover Kenya, Zambia, and the engine core can be run directly with `unittest` from the bench root — no Frappe site, no migration required:

```bash
cd /path/to/bench
env/bin/python -m unittest \
  apps.payroll_africa.payroll_africa.tests.test_kenya_calculator \
  apps.payroll_africa.payroll_africa.tests.test_zambia_calculator \
  apps.payroll_africa.payroll_africa.tests.test_engine \
  -v 2>&1
```

**Verified result (run 2026-10-30):**

```
test_all_components_present (test_kenya_calculator.TestKenyaCalculator) ... ok
test_full_computation_50k (...) ... ok
test_housing_levy (...) ... ok
test_nita (...) ... ok
test_nssf_both_tiers_capped (...) ... ok
test_nssf_mid_band (...) ... ok
test_nssf_tier1_only (...) ... ok
test_nssf_with_tier2 (...) ... ok
test_paye_not_computed (...) ... ok
test_shif_minimum (...) ... ok
test_shif_normal (...) ... ok
test_shif_zero_gross (...) ... ok
test_all_components_returned (test_zambia_calculator.TestZambiaCalculator) ... ok
test_napsa_employee_over_cap (...) ... ok
test_napsa_employee_under_cap (...) ... ok
test_napsa_employer_over_cap (...) ... ok
test_nhima_employee_no_cap (...) ... ok
test_nhima_employer_no_cap (...) ... ok
test_nhima_on_basic_only (...) ... ok
test_zero_gross (...) ... ok
test_hook_exits_when_country_disabled (...) ... ok
test_hook_injects_components (...) ... ok
test_falls_back_to_company_country (...) ... ok
test_prefers_ssa_payroll_country (...) ... ok
test_returns_none_if_no_country (...) ... ok
test_returns_payroll_country (...) ... ok
test_get_supported_countries_sorted (...) ... ok
test_is_supported_country (...) ... ok
test_employer_component_falls_back_to_deductions (...) ... ok
test_employer_component_goes_to_employer_contributions (...) ... ok
test_updates_existing_deduction_row (...) ... ok

Ran 31 tests in 0.015s
OK
```

All 31 tests pass in approximately 15ms (pure Python, no I/O).

## Running via Frappe test runner

Tests that need a database connection (API tests, report tests) require a running site:

```bash
# From the bench root — does NOT migrate
bench --site <site> run-tests --app payroll_africa \
  --module payroll_africa.tests.test_kenya_calculator
```

> **Note on the sample site:** `bench run-tests` may fail if the test setup tries to create records that conflict with existing demonstration data. Run the pure-unittest command above to avoid this.

## Test patterns

### Settings mock

All calculator tests use `unittest.mock.MagicMock` for settings rather than database fixtures:

```python
settings = MagicMock()
settings.shif_rate = 2.75
settings.shif_minimum = 300
settings.ahl_employee_rate = 1.5
settings.ahl_employer_rate = 1.5
settings.nssf_tier1_rate = 6
settings.nssf_tier1_cap = 540
settings.nssf_tier1_upper_limit = 9000
settings.nssf_tier2_rate = 6
settings.nssf_tier2_cap = 5940
settings.nita_amount = 50
calculator = KenyaCalculator(settings)
```

### Salary slip mock

```python
slip = MagicMock()
slip.gross_pay = 50000
slip.earnings = [MagicMock(salary_component="Basic Salary", amount=40000)]
```

### Engine tests

`TestApplyRegionalDeductions` patches `payroll_africa.engine.salary_slip._set_component_amount` and `payroll_africa.engine.salary_slip._is_country_enabled` to isolate the control flow from database calls.

## Test coverage summary

| Area | Coverage |
|---|---|
| Kenya calculator — NSSF, SHIF, AHL, NITA | High (12 tests) |
| Zambia calculator — NAPSA, NHIMA caps, basic vs gross | High (7 tests) |
| Engine country resolution (SSA/Employee/Company) | High (4 tests) |
| Engine component injection flow | Medium (2 tests) |
| Registry helpers | Medium (2 tests) |
| Tier 2–4 calculators | Covered in other test files not run here |
| PAYE / Income Tax Slab | Not tested (HRMS responsibility) |
| API endpoints | Covered in `test_api.py` (requires site) |
| Reports | Covered in `test_reports.py` (requires site) |
