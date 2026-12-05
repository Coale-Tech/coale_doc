---
title: Dairy Management
order: 10
---

Dairy Management (`dairy_management`) is a Frappe app that runs a milk-buying business on ERPNext: you register farmers and cooperatives, record each collection run with quality readings, price every litre from a pricing plan with butterfat and SNF bonuses, settle suppliers for a period with advance recovery and withholding tax, and list the payments to make. It also keeps simple records for herds, cooling tanks, processing batches and dairy permits.

It requires Frappe, ERPNext and HRMS (`required_apps` in `hooks.py`). Stock is posted through ERPNext Stock Entries and buyer-initiated invoices through ERPNext Purchase Invoices.

![Milk Collection with five supplier lines, grades and rates](images/milk-collection-02-form.png)

## How the pieces fit

```mermaid
flowchart LR
  A[Dairy Settings, Farm Site, Collection Center, Route] --> B[Milk Supplier Profile]
  P[Milk Pricing Plan with bonus tiers and rejection rules] --> C
  B --> C[Milk Collection: litres and quality per supplier]
  C -->|submit| S[Stock Entry: Material Receipt]
  C --> M[Milk Settlement: period totals]
  V[Supplier Advance] -->|auto recovery| M
  M -->|submit| I[Purchase Invoice for buyer-initiated suppliers]
  M --> PB[Milk Payment Batch: who to pay and how]
  M -->|link Payment Entry| PAID[Status Paid]
```

1. **Set up** the company-level settings, sites, centers, routes and one [Milk Supplier Profile](reference/milk-supplier-profile.md) per farmer or cooperative.
2. **Price**: a [Milk Pricing Plan](reference/milk-pricing-plan.md) holds the base price per litre, bonus and penalty tiers and the rules that reject bad milk.
3. **Collect**: a [Milk Collection](reference/milk-collection.md) has one line per supplier. Saving a line prices it, grades it (KEBS A, B or C) or rejects it. Submitting posts accepted litres to stock.
4. **Settle**: a [Milk Settlement](reference/milk-settlement.md) totals each supplier for a period, deducts advances and other deductions, applies withholding tax and shows the net payable.
5. **Pay**: a [Milk Payment Batch](reference/milk-payment-batch.md) lists each supplier's net amount, method and mobile money number or bank account.

## What is in this documentation

| Section | Contents |
|---|---|
| [Getting started](getting-started/README.md) | Installation, every Dairy Settings field, roles and a first-run checklist |
| [Workflows](workflows/README.md) | One page per process, step by step, with screenshots from a sample dataset |
| [Reference](reference/README.md) | One page per DocType: fields, permissions, behaviour, validation messages |
| [Reports](reports/README.md) | The Settlement Register |
| [Administration](administration/README.md) | Scheduled jobs, statuses and numbering, error messages, troubleshooting |
| [Developer](developer/README.md) | Architecture, hooks, API methods and extension points |

## Roles

The app installs eleven roles from its fixtures: Dairy System Manager, Dairy Operations Manager, Farm Supervisor, Milk Collection Clerk, Quality Lab User, Settlement Officer, Animal Health Officer, Herd Records Officer, Dairy Compliance Officer, Dairy Executive and Processing Manager. [Roles and permissions](getting-started/roles-and-permissions.md) shows what each can do on each DocType.

## Scope of this documentation

The pages describe the milk collection, quality, pricing, settlement and payment-list features and the supporting masters, as verified on a running site with sample data. Sample records in the screenshots are fictional. Currency in the sample is Kenyan shillings, shown as `Sh`.

Open any record from the Desk search bar or by its list URL (for example `/desk/milk-collection`).
