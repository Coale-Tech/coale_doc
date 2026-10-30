---
title: Regional Overrides Hook
order: 60
---

Payroll Africa integrates with HRMS's regional payroll extension point by subclassing `SalarySlip`. This page explains the integration mechanism and how it avoids conflicts with other regional payroll apps (India, UK, etc.).

## How HRMS applies regional deductions

HRMS's `SalarySlip.calculate_net_pay()` calls `self.apply_regional_deductions()` after computing gross pay. The base implementation in HRMS calls `get_region(self.company)` and, if a matching regional module exists, calls that module's `calculate_component_amounts()`.

## Payroll Africa's override

Payroll Africa uses `override_doctype_class` (in `hooks.py`) to replace the `Salary Slip` class entirely:

```python
override_doctype_class = {
    "Salary Slip": "payroll_africa.engine.salary_slip.PayrollAfricaSalarySlip",
}
```

`PayrollAfricaSalarySlip` subclasses HRMS's `SalarySlip` and overrides only `apply_regional_deductions`:

```python
class PayrollAfricaSalarySlip(SalarySlip):
    def apply_regional_deductions(self):
        apply_regional_deductions(self)
```

All other `SalarySlip` methods are inherited unchanged from HRMS.

## Why not use regional_overrides?

HRMS's `regional_overrides` hook (used by `india_payroll`, `uk_payroll`, etc.) matches on `get_region(company)`. `get_region()` maps `Company.country` to a short region code, but only for explicitly registered countries. African countries are not registered in HRMS's built-in region map.

Even if they were, `get_region()` ignores the salary slip's company field in some code paths. The `override_doctype_class` approach is more reliable because:

1. It fires unconditionally (the class is always `PayrollAfricaSalarySlip`).
2. The country check is inside `apply_regional_deductions` rather than in the hook dispatch.
3. It avoids the `regional_overrides` dict lookup cost on every slip.

## Interaction with India payroll and other regional apps

If `india_payroll` (or another app using `regional_overrides`) is also installed, Frappe will load both `override_doctype_class` entries. **Only one override wins**: Frappe uses the last entry in `doctype_class_map`, which follows `apps.txt` app ordering.

If Payroll Africa is listed after `india_payroll` in `apps.txt`, its override wins and `india_payroll`'s `apply_regional_deductions` is never called. This is intentional: Payroll Africa's own `apply_regional_deductions` applies to all companies regardless of their country (it checks the country inside and returns early for non-African countries).

> **Important:** Do not install both `india_payroll` and `payroll_africa` on the same site if you have companies in both India and Africa. Their class overrides conflict. On a multi-country site, you can handle Indian employees by assigning them to a separate Salary Structure that uses the India Income Tax Slab directly, relying on HRMS's standard PAYE handling without regional deductions.

## Comment in hooks.py

```python
# Salary Slip subclass runs the country engine from apply_regional_deductions.
# (hrms.get_region() ignores the slip's company unless a flag is set, so the
# regional_overrides hook never fires for non-system-country companies.)
override_doctype_class = {
    "Salary Slip": "payroll_africa.engine.salary_slip.PayrollAfricaSalarySlip",
}
```

This comment accurately captures why `regional_overrides` is not used.

## Safe interaction with other hooks

Payroll Africa does not register:
- `doc_events["Salary Slip"]` hooks (removed in v0.0.2)
- `jinja_filters`
- `scheduler_events` that touch salary slips

It does register:
- `doc_events["Company"]["after_insert"]` — purely additive, never modifies slip data
- `extend_bootinfo` — read-only, injects data into the boot payload

These do not interfere with other apps' salary slip processing.
