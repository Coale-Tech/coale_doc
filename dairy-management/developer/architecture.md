---
title: Architecture
order: 10
---

The app is a standard Frappe app (`dairy_management`) with six modules, one controller per DocType, a small set of shared helpers and two scheduler jobs. It uses stock ERPNext documents for stock (Stock Entry), buyer-initiated invoices (Purchase Invoice) and payment (Payment Entry).

## Modules

| Module | DocTypes |
|---|---|
| Collection and Quality | Collection Center, Milk Collection, Milk Collection Line, Milk Lab Sample, Milk Lab Test, Milk Pricing Plan, Milk Quality Parameter, Milk Route, Milk Supplier Profile, Quality Bonus Tier, Rejection Rule |
| Dairy Operations | Dairy Settings, Farm Site |
| Herd Management | Animal, Breed, Herd |
| Processing and Stock | Cooling Record, Milk Processing Record, Processing Parameter Detail, Temperature Reading |
| Settlements and Compliance | Cooperative Member Profile, Dairy Permit, Milk Payment Batch, Milk Payment Line, Milk Settlement, Milk Settlement Line, Settlement Deduction Detail, Supplier Advance, Supplier Advance Recovery |
| Dairy Management | Module for the workspace and reports |

## Code layout

```
dairy_management/
  hooks.py                 apps screen entry, naming series, scheduler, role fixture
  tasks.py                 check_permit_expiry (daily), check_cooling_temperature (hourly)
  api/__init__.py          whitelisted methods
  utils/milk.py            pricing, rejection rules, grading, line enrichment, settlement source query
  utils/stock.py           Material Receipt Stock Entry create/cancel
  utils/__init__.py        check_app_permission
  <module>/doctype/<name>/ DocType JSON, controller (.py), form script (.js)
  <module>/report/         script reports
  fixtures/role.json       the eleven roles
```

## Data flow

```mermaid
sequenceDiagram
  participant U as User
  participant MC as Milk Collection
  participant UM as utils/milk.py
  participant UST as utils/stock.py
  participant MS as Milk Settlement
  U->>MC: save
  MC->>UM: enrich_collection_line (each line)
  UM-->>MC: rate, grade, rejection, amount, added water
  U->>MC: submit
  MC->>UST: create_milk_stock_entry
  UST-->>MC: Stock Entry (Material Receipt)
  U->>MS: save
  MS->>UM: build_settlement_source_rows
  MS->>MS: deductions, advance recovery, WHT, totals
  U->>MS: submit
  MS->>MS: record advance recoveries, Purchase Invoices (buyer-initiated)
```

## Key functions in `utils/milk.py`

| Function | Role |
|---|---|
| `validate_pricing_plan_for_date(plan, date)` | Plan must be active and in period |
| `calculate_pricing_rate(plan, butterfat, snf, temperature)` | Base price plus matching tier amounts, rounded to 2 decimals |
| `check_rejection_rules(plan, line)` | First matching rule's reason, or none |
| `assign_quality_grade(line)` | Grade A, B or C from butterfat, SNF and organoleptic assessment |
| `enrich_collection_line(line, company, date, default_plan)` | Fills supplier, plan, rejection, rate, grade, amount and the added-water estimate |
| `build_settlement_source_rows(...)` | SQL grouping accepted submitted lines per supplier profile; used by the settlement and the preview API |

## Controller events

| DocType | Events |
|---|---|
| Milk Collection | `validate` (defaults, links, lines, totals), `on_submit` (Stock Entry), `on_cancel` |
| Milk Settlement | `validate` (rebuild everything), `on_submit` (advance recoveries, Purchase Invoices), `on_cancel`, `on_update_after_submit` (payment entry status) |
| Supplier Advance | `validate`, `on_submit`, `on_cancel` |
| Milk Processing Record | `validate` (loss), `on_submit` (Manufacture Stock Entry), `on_cancel` |
| Milk Lab Sample | `validate` (evaluate results), `on_submit`, `on_cancel` |
| Dairy Permit, Cooling Record, Milk Payment Batch | `validate` (status or totals) |
| Master DocTypes | `validate` (trim, upper-case codes and same-company link checks) |

Stock Entries and Purchase Invoices are created with `ignore_permissions=True`, so the submitting user needs the dairy document's submit right, not stock or buying rights.
