---
title: Architecture and Data Flow
order: 10
---

This page traces the full path from a Salary Slip save to the statutory deduction rows being written, including every file and function involved.

## High-level components

```
hooks.py
  override_doctype_class: Salary Slip → PayrollAfricaSalarySlip

engine/salary_slip.py
  PayrollAfricaSalarySlip.apply_regional_deductions()
    → apply_regional_deductions(doc)
        → engine/hooks.py: get_employee_country()
        → engine/salary_slip.py: _is_country_enabled()
        → engine/registry.py: get_calculator()
        → calculator.compute(doc)
        → _set_component_amount(doc, ...)

engine/registry.py
  COUNTRY_MAP         country → calculator class path
  SETTINGS_MAP        country → Settings DocType name
  get_calculator()    instantiates the class with settings
  get_country_settings()

calculators/<country>.py
  <Country>Calculator(BaseCalculator)
    .compute(salary_slip) → dict

calculators/base.py
  BaseCalculator
    .compute()          abstract
    .get_gross_pay()
    .get_basic_pay()
    .validate_settings()

boot.py
  COUNTRY_FIELD_MAP   country → settings fieldname
  COUNTRY_SUFFIX_MAP  country → ISO-3166-1-alpha-2 suffix (injected into boot payload)
  get_enabled_countries()
  extend_bootinfo()   injects payroll_africa_enabled_countries + payroll_africa_country_suffix_map
```

## Sequence diagram: Salary Slip save

```mermaid
sequenceDiagram
    participant UI as Frappe UI
    participant SS as PayrollAfricaSalarySlip<br/>(engine/salary_slip.py)
    participant HRMS as HRMS SalarySlip
    participant Hook as get_employee_country<br/>(engine/hooks.py)
    participant Utils as get_effective_ssa_values<br/>(engine/utils.py)
    participant DB as Database
    participant Reg as get_calculator<br/>(engine/registry.py)
    participant Calc as <Country>Calculator<br/>(calculators/<country>.py)
    participant SetComp as _set_component_amount

    UI->>SS: doc.save() / doc.submit()
    SS->>HRMS: super().calculate_net_pay()
    Note over HRMS: HRMS computes earnings and runs the Income Tax Slab for PAYE<br/>(for countries whose calculator delegates PAYE to HRMS)
    SS->>Hook: get_employee_country(employee, company, salary_structure, start_date)
    Hook->>Utils: get_effective_ssa_values(employee, company, structure, start_date, ["payroll_country"])
    Utils->>DB: SELECT from Salary Structure Assignment WHERE from_date <= start_date
    DB-->>Utils: payroll_country (or null)
    alt SSA payroll_country set
        Utils-->>Hook: SSA country
    else
        Hook->>DB: SELECT payroll_country FROM Employee
        DB-->>Hook: employee payroll_country (or null)
        alt Employee payroll_country set
            Hook-->>SS: employee country
        else
            Hook->>DB: SELECT country FROM Company
            DB-->>Hook: company country
            Hook-->>SS: company country
        end
    end
    SS->>SS: _is_country_enabled(country)
    SS->>DB: get_cached_doc("Payroll Africa Settings")
    DB-->>SS: settings (enabled, enable_<country>)
    alt country not enabled
        SS-->>HRMS: return (no deductions)
    end
    SS->>Reg: get_calculator(country)
    Reg->>DB: get_cached_doc("<Country> Payroll Settings")
    DB-->>Reg: settings doc
    Reg-->>SS: <Country>Calculator(settings)
    SS->>Calc: calculator.compute(salary_slip)
    Note over Calc: Reads gross_pay, basic_pay,<br/>applies statutory formulas,<br/>applies caps and floors
    Calc-->>SS: {component: {amount, is_employer_only}, ...}
    loop each component
        SS->>SetComp: _set_component_amount(doc, name, amount, is_employer_only)
        alt row already exists in deductions/employer_contributions
            SetComp->>SetComp: update row.amount
        else
            SetComp->>DB: frappe.db.exists("Salary Component", name)
            alt component missing
                SetComp->>DB: frappe.log_error("Payroll Africa: Missing Salary Component")
            else
                SetComp->>SetComp: doc.append(target_table, row_data)
            end
        end
    end
    SS-->>HRMS: (deduction rows applied)
    HRMS-->>SS: (net_pay recomputed)
    SS-->>DB: save
    DB-->>UI: success
```

## Key design decisions

### Why override_doctype_class instead of doc_events?

HRMS's `SalarySlip.calculate_net_pay()` calls `self.apply_regional_deductions()` at the correct point in the computation (after earnings are summed, before net pay is finalised). Overriding the class means Payroll Africa plugs into this exact call site without needing a separate hook or triggering a second validate cycle.

A `doc_events["Salary Slip"]["validate"]` hook would run too early (before gross_pay is computed) or too late (after the slip is finalised, requiring a second save round-trip). The class override is the pattern recommended by HRMS for regional payroll apps.

### Employer-only components

When `is_employer_only=True`, `_set_component_amount` routes the row to `employer_contributions` if that child table exists on the Salary Slip, or falls back to `deductions` with `statistical_component=1` and `do_not_include_in_total=1`. The fallback preserves backward compatibility with sites running older HRMS versions that predate the `employer_contributions` table.

`_get_employer_contributions_field()` introspects the Salary Slip meta at runtime rather than hardcoding the table name, so it adapts automatically to schema changes.

### Settings caching

`get_country_settings()` uses `frappe.get_cached_doc()`, which caches the Settings document in the per-request document cache. On a busy payroll run processing hundreds of slips in a single request, the settings document is loaded once.

`_is_country_enabled()` also uses `frappe.get_cached_doc("Payroll Africa Settings")`. Both calls benefit from the Frappe document cache without explicit cache management.
