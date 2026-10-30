---
title: Demo Data Generator
order: 50
---

`payroll_africa/demo/setup_demo_data.py` creates a realistic multi-company, multi-country demonstration dataset. It is designed for showcasing the app or documenting features; it should not be run on a production site.

## What it creates

The script covers 20 companies across 20 countries (the original 11 + 9 Tier-1 expansion countries). For each company it creates:

| Record type | Count per company | Details |
|---|---|---|
| Company | 1 | Named `<CompanyName>`, with matching country, currency, and abbreviation |
| Customers | 5 | Fictional local enterprises (e.g. "Safaricom PLC" for Kenya, "MTN Uganda" for Uganda) |
| Suppliers | 5 | Fictional local vendors |
| Bank | 1 | Local commercial bank |
| Bank Account | 1 | Linked to the bank |
| Employees | 5 | Realistic local names per country, with `payroll_country` set |
| Salary Structure | 1 | `Demo Payroll - <Country>` with earnings (Basic Salary) and deductions |
| Payroll Period | 1 | FY 2026 (`2026-01-01` to `2026-12-31`) |
| Salary Structure Assignments | 5 | One per employee, from 2026-01-01 |
| Salary Slips | 5 | January 2026, submitted (with statutory deductions applied) |
| Sales Invoices | 5 | Posted 2026-01-15 |
| Purchase Invoices | 5 | Posted 2026-01-20 |

The 20 companies and their currencies:

| Company | Country | Currency |
|---|---|---|
| Demo Kenya | Kenya | KES |
| Demo Uganda | Uganda | UGX |
| Demo Nigeria | Nigeria | NGN |
| Demo Angola | Angola | AOA |
| Demo Tanzania | Tanzania | TZS |
| Demo Rwanda | Rwanda | RWF |
| Demo Zambia | Zambia | ZMW |
| Demo Mozambique | Mozambique | MZN |
| Demo Malawi | Malawi | MWK |
| Demo DRC | Congo, The Democratic Republic of the | CDF |
| Demo Burundi | Burundi | BIF |
| Demo Ethiopia | Ethiopia | ETB |
| Demo Botswana | Botswana | BWP |
| Demo Ghana | Ghana | GHS |
| Demo South Africa | South Africa | ZAR |
| Demo Egypt | Egypt | EGP |
| Demo Morocco | Morocco | MAD |
| Demo Ivory Coast | Ivory Coast | XOF |
| Demo Tunisia | Tunisia | TND |
| Demo Namibia | Namibia | NAD |
| Demo Madagascar | Madagascar | MGA |

(Company names in the source script are fictional; screenshots use the sample company naming convention from the STANDARD.md masking rules.)

## How to run it

The script exposes two functions: `execute()` to create data and `teardown()` to remove it.

### Create demo data

```bash
bench --site <your-site> execute payroll_africa.demo.setup_demo_data.execute
```

Running `execute()` is **idempotent per company**: if salary slips for January 2026 already exist for a company, that company is skipped. Other record types use `ignore_if_duplicate=True` or existence checks to avoid duplicates.

The function runs these steps in order:

1. `_ensure_fiscal_year()` — creates Fiscal Year 2026 if absent
2. `create_items()` — creates 5 service items (`SVC-GUARD`, `SVC-ESCORT`, `SVC-CONSULT`, `SVC-CIT`, `SVC-SURVEIL`)
3. `create_customers()` — 5 customers per company
4. `create_suppliers()` — 5 suppliers per company
5. `create_banks()` — 1 bank + bank account per company
6. `create_employees()` — 5 employees per company with DOB and gender
7. `create_salary_structures()` — `Demo Payroll - <Country>` with Basic Salary earning + country deductions
8. `create_payroll_periods()` — `FY 2026 - <ABBR>` period
9. `create_salary_structure_assignments()` — submitted SSAs from 2026-01-01
10. `create_payroll_entries()` — submitted January 2026 salary slips (statutory deductions applied at save)
11. `create_sales_invoices()` — submitted SI per customer
12. `create_purchase_invoices()` — submitted PI per supplier

### Tear down demo data

```bash
bench --site <your-site> execute payroll_africa.demo.setup_demo_data.teardown
```

`teardown()` cancels then deletes: salary slips, payroll entries, sales invoices, purchase invoices, salary structure assignments, salary structures, payroll periods, employees, bank accounts, GL accounts, banks, customers, suppliers, and items. It calls `frappe.db.commit()` at the end.

> **Warning:** `teardown()` permanently deletes records from the site. Do not run it on a production site or any site where the demo company names are in use for real business data.

## Running with console

If `bench execute` is unavailable, run the script through the bench console:

```python
# bench --site <site> console
import frappe
frappe.set_user("Administrator")
from payroll_africa.demo.setup_demo_data import execute
execute()
frappe.db.commit()
```

## Items created

The five service items are shared across all companies:

| Item Code | Item Name |
|---|---|
| `SVC-GUARD` | Armed Guarding Services |
| `SVC-ESCORT` | Executive Protection & Escort |
| `SVC-CONSULT` | Risk Consulting |
| `SVC-CIT` | Cash-in-Transit |
| `SVC-SURVEIL` | Surveillance & Monitoring |

Invoice amounts are scaled by a per-currency multiplier so that figures look realistic in local currency.
