---
title: Developer Guide
order: 70
---

This section covers the internals of Payroll Africa: how a salary slip save triggers deductions end-to-end, the contract every country calculator must implement, the registry that maps countries to calculators, how to add a new country, the whitelisted REST API, how the HRMS regional-override hook integrates with the framework, the test suite, the workspace and desk icon, and edge cases around rounding and rate limits.

## Pages in this section

- [Architecture and Data Flow](architecture.md) — sequence diagram from Salary Slip save to deduction rows
- [Calculator Contract](calculator-contract.md) — `BaseCalculator`, `compute()` shape, `is_employer_only`, helper methods
- [Registry](registry.md) — `COUNTRY_MAP`, `SETTINGS_MAP`, `VALID_SUFFIXES`, how to add to both
- [Adding a New Country](adding-a-country.md) — step-by-step guide
- [API Reference](api-reference.md) — all whitelisted endpoints in `api.py`
- [Regional Overrides Hook](regional-overrides.md) — how Payroll Africa integrates with HRMS and avoids conflicts
- [Testing](testing.md) — running existing tests, test structure, results
- [Workspace and Desk Icon](workspace.md) — sidebar ownership, icon registration
