---
title: Installation and Requirements
order: 10
---

Payroll Africa is a Frappe app that sits on top of ERPNext and HRMS. All three must be installed on the same bench before Payroll Africa can be added.

## Prerequisites

| Component | Required version |
|-----------|-----------------|
| Frappe | v15 or v16 |
| ERPNext | v15 or v16 (same as Frappe) |
| HRMS | v15 or v16 (same as Frappe) |
| Python | ≥ 3.10 |

The `pyproject.toml` declares `frappe/erpnext/hrms = ">=16.0.0,<17.0.0"` for the v16 branch used in this documentation (`0.0.4 main`).

## Install

### Frappe Cloud

Add **Payroll Africa** from the Frappe Cloud Marketplace. ERPNext and HRMS are provisioned as dependencies automatically.

### Self-hosted bench

```bash
# From your bench directory
bench get-app payroll_africa https://github.com/CoaleTech/payroll_africa
bench --site <your-site> install-app payroll_africa
```

## What the installer creates

`after_install` in `setup.py` runs `_run_setup()` and then `auto_enable_from_companies()`. The following are created or updated if they do not already exist:

**Currency records** — every African currency referenced by a country setup function (KES, UGX, TZS, RWF, BIF, ZMW, MWK, CDF, NGN, MZN, AOA, ETB, ZAR, EGP, GHS, BWP, MAD, XOF, TND, NAD, MGA, DZD, LYD, SDG, MRU, DJF, ERN, KMF, SCR, SSP, SOS, SLE, LRD, GMD, CVE, MUR, GNF, and more).

**Custom fields** on stock DocTypes:

| DocType | Fieldname | Label | Type |
|---------|-----------|-------|------|
| Employee | `payroll_country` | Payroll Country | Link → Country |
| Employee | `zm_tpin` | ZRA TPIN | Data |
| Employee | `zm_nrc` | NRC Number | Data |
| Employee | `zm_napsa_no` | NAPSA Number | Data |
| Employee | `zm_nhima_no` | NHIMA Number | Data |
| Salary Structure Assignment | `payroll_country` | Payroll Country | Link → Country |
| Salary Structure Assignment | `payroll_africa_notes` | Payroll Africa Notes | Small Text |
| Salary Component | `p9a_tax_deduction_card_type` | P9A Tax Deduction Card Type | Select |
| Salary Component | `p10a_tax_deduction_card_type` | P10A Tax Deduction Card Type | Select |

See [Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md) for the full field reference.

**Salary Component type extended** — a `property_setter` adds `Employer Contribution` as a third option alongside `Earning` and `Deduction` on the `Salary Component.type` field.

**Per-country setup** — for each of the 54 countries:
- A `<Country> Payroll Settings` singleton DocType (pre-populated with current statutory rates)
- Country-specific `Salary Component` records for every deduction type
- For countries with progressive tax (44 of 54): an `Income Tax Slab` record (e.g. `Kenya PAYE 2025`) and a `Salary Structure` template (e.g. `Kenya Payroll Template`)

**Desktop icon** — a shortcut under Frappe HR; the workspace sidebar is populated dynamically via `payroll_africa_sidebar.js` on each page load.

**Countries auto-enabled** — `auto_enable_from_companies()` checks every existing Company's `country` field and enables matching countries in `Payroll Africa Settings`. See [First Run and Country Setup](first-run.md).

## After migrate

`after_migrate` runs `_run_setup()` (component/settings upsert) but does **not** re-run `auto_enable_from_companies`. If you add a new company after migration, the new company's country is auto-enabled at company creation time by the `Company.after_insert` hook.

## Uninstall

```bash
bench --site <your-site> uninstall-app payroll_africa
```

The `before_uninstall` hook (`setup.py`, `before_uninstall`) removes only part of what the installer created:

| Removed | Scope |
|---------|-------|
| Desktop Icon | The `Payroll Africa` link icon |
| Salary Structures | Templates for 21 countries only: Kenya, Uganda, Tanzania, Rwanda, Burundi, Zambia, Malawi, DRC, Nigeria, Mozambique, Angola, Ethiopia, South Africa, Egypt, Ghana, Botswana, Morocco, Tunisia, Namibia, Madagascar, Ivory Coast |
| Salary Components | The components of those same 21 countries |
| Income Tax Slabs | The `... 2025` slabs of those same 21 countries |
| Custom Fields | `Employee-payroll_country`, `Salary Component-payroll_africa_section`, `Salary Component-p9a_tax_deduction_card_type`, `Salary Component-p10a_tax_deduction_card_type` |

The templates, components and slabs of the other 33 countries are left in place. So are the Salary Structure Assignment fields (`payroll_country`, `payroll_africa_section`, `payroll_africa_notes`), the Zambia Employee fields (`zm_*`) and the `Employer Contribution` property setter on `Salary Component.type`.

> **Warning:** every deletion uses `frappe.delete_doc(..., force=True)`, and `force` skips Frappe's linked-document check. A component that is used on submitted Salary Slips is deleted anyway, and those slips keep rows that point at a component that no longer exists. Back up the site before uninstalling. Salary Slips themselves are not deleted.
