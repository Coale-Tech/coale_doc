---
title: First-run checklist
order: 40
---

Follow this order the first time. Each step names the page with the detail. A first cycle (one collection day, one settlement) takes about an hour with a handful of suppliers.

## 1. Prepare ERPNext

1. Create the raw milk **Item** (a stock item in litres) and, if you will process milk, the output item.
2. Create two **Warehouses** under your company: one for raw milk at the center, and one for finished goods if you will record processing.
3. Make sure each warehouse has an inventory account (company default or on the warehouse).

## 2. Configure Dairy Management

1. [Dairy Settings](system-settings.md): company, default raw milk item, withholding tax rate.
2. [Farm Site](../reference/farm-site.md) (optional) and [Collection Center](../reference/collection-center.md), with the raw milk warehouse. See [Sites, centers and routes](../workflows/sites-centers-and-routes.md).
3. [Milk Route](../reference/milk-route.md) for each collection round.
4. [Milk Quality Parameter](../reference/milk-quality-parameter.md) entries for your laboratory tests.
5. [Milk Pricing Plan](../reference/milk-pricing-plan.md) with base price, bonus tiers and rejection rules. See [Pricing plans and bonus tiers](../workflows/pricing-and-bonus-tiers.md).
6. A [Milk Supplier Profile](../reference/milk-supplier-profile.md) for each farmer, one ERPNext Supplier each. See [Supplier and farmer setup](../workflows/supplier-and-farmer-setup.md).

## 3. Run a first cycle

1. Record a [Milk Collection](../reference/milk-collection.md) and submit it. Check the lines, grades and the Stock Entry. See [Milk collection and quality](../workflows/milk-collection-and-quality.md).
2. Optionally register a [Supplier Advance](../reference/supplier-advance.md) and a [Milk Lab Sample](../reference/milk-lab-sample.md).
3. Create a [Milk Settlement](../reference/milk-settlement.md) for the period, use **Preview Collections**, save, review the totals and submit. See [Settlement engine](../workflows/settlement-engine.md).
4. Build a [Milk Payment Batch](../reference/milk-payment-batch.md) from the posted settlement. See [Payment batches](../workflows/payment-batches.md).
5. Pay the suppliers, create the ERPNext Payment Entry and link it on the settlement to mark it Paid.
6. Open the [Settlement Register](../reports/settlement-register.md) to confirm the period totals.

## 4. Assign roles

Give users the roles from [Roles and permissions](roles-and-permissions.md) and make sure users who should receive [reminders and alerts](../administration/scheduled-jobs.md) hold the Dairy Compliance Officer or Dairy Operations Manager role.
