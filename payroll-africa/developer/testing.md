---
title: Testing
order: 70
---

Payroll Africa ships a test suite of **544 tests across 33 test modules** that run without a live Frappe site. They use Python's `unittest.mock.MagicMock` to supply settings and salary slip data. Because several modules mock `frappe` in `sys.modules`, test modules must be run in separate processes (one `python -m unittest` invocation per `tests/test_*.py` file); running all modules in a single `discover` call can cause mock-pollution failures.

## Test files

| File | Class | Tests | What it covers |
|---|---|---|---|
| `tests/test_kenya_calculator.py` | `TestKenyaCalculator` | 12 | NSSF Tier I/II computation, SHIF minimum floor, Housing Levy, NITA, full 50k computation, PAYE computed by calculator (not HRMS) |
| `tests/test_zambia_calculator.py` | `TestZambiaCalculator` | 7 | NAPSA employee/employer under/over cap, NHIMA on basic pay only, zero gross, all components returned |
| `tests/test_engine.py` | `TestGetEmployeeCountry` | 4 | SSA → Employee → Company resolution priority, None when nothing set |
| `tests/test_engine.py` | `TestApplyRegionalDeductions` | 2 | Country-disabled early exit, component injection flow |
| `tests/test_engine.py` | `TestSetComponentAmount` | 3 | Update existing row, append new row (employee), employer component fallback |
| `tests/test_engine.py` | `TestRegistryHelpers` | 2 | `is_supported_country`, `get_supported_countries` |
| `tests/test_uninstall.py` | Various | 20 | `before_uninstall` completeness (44 templates/slabs, 18 custom fields, ~100 components), `_safe_delete` link-safety logic |
| `tests/test_central_statutory.py` | Chad, Congo, Gabon, Senegal, CAR, Togo, Sao Tome | 30 | Statutory rate, ceiling and fallback boundaries after the Central Africa corrections; Togo's uncapped base |
| `tests/test_south_statutory.py` | Guinea, Namibia, Eswatini, Lesotho, Zimbabwe | 31 | Guinea INSS rates and fixed ceiling, Namibia 2025/26 PAYE bands, Eswatini secondary rebate by age, Lesotho zero threshold |
| `tests/test_north_statutory.py` | Algeria, Libya | 15 | Algeria CNAS employer 25 %, Libya without the abolished Jihad tax |
| Additional test files | Various | 340+ | DRC, Botswana, Uganda, Tanzania, Tier 2–4 calculators, uninstall, API, reports |

## Running the tests

Run each module in its own process from the bench root — no Frappe site, no migration required:

```bash
cd /path/to/bench
# Run one module at a time (required — do NOT use `discover` across modules)
env/bin/python -m unittest payroll_africa.tests.test_kenya_calculator -v
env/bin/python -m unittest payroll_africa.tests.test_zambia_calculator -v
env/bin/python -m unittest payroll_africa.tests.test_engine -v
env/bin/python -m unittest payroll_africa.tests.test_uninstall -v
```

**Verified result (engine + zambia + uninstall, run 2026-10-31):**

```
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
test_all_helpers_called (...) ... ok
test_deletes_when_not_linked (...) ... ok
...

Ran 39 tests in 0.130s
OK
```

> **Note:** `test_kenya_calculator` has been updated to reflect that `KenyaCalculator` now returns `"PAYE"` in its output (the engine uses that value, overriding the HRMS Income Tax Slab). The old `test_paye_not_computed` test is superseded by `test_paye_computed_by_calculator`.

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
| Kenya calculator — NSSF, SHIF, AHL, NITA, PAYE | High (12 tests) |
| Zambia calculator — NAPSA, NHIMA caps, basic vs gross | High (7 tests) |
| Engine country resolution (SSA/Employee/Company) | High (4 tests) |
| Engine component injection flow | Medium (2 tests) |
| Registry helpers | Medium (2 tests) |
| `before_uninstall` completeness + `_safe_delete` | High (20 tests, `test_uninstall.py`) |
| PAYE — calculator-owned (Kenya, Uganda et al.) | Covered in per-country test files |
| PAYE — HRMS Income Tax Slab (Tanzania, Rwanda et al.) | Not unit-tested (HRMS responsibility) |
| API endpoints | Covered in `test_api.py` (requires site) |
| Reports | Covered in `test_reports.py` (requires site) |
