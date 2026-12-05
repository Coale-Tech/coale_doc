---
title: Reference
order: 40
---

One page per DocType family of the Dairy Management app (`dairy_management`). Each page gives the purpose, form screenshots, every non-layout field (type, required, default, options, notes), naming, permissions from the DocType JSON, linked DocTypes, controller behaviour and the exact validation messages. Child tables are documented on their parent page.

## Settings and sites

- [Dairy Settings](dairy-settings.md) - The single settings record for the Dairy Management app: the default raw milk item and unit, whether collections post stock, the withholding tax rate used by settlements, and the temperature alert threshold.
- [Farm Site](farm-site.md) - A physical site such as a farm, hub or depot, with company, territory, default warehouse, cost center and map coordinates.
- [Collection Center](collection-center.md) - A milk reception point such as a chilling plant or buying centre.
- [Milk Route](milk-route.md) - A collection route that groups suppliers under a collection center, with optional vehicle, driver, field officer and schedule days.

## Suppliers and pricing

- [Milk Supplier Profile](milk-supplier-profile.md) - The dairy-side profile of an ERPNext Supplier: type, collection center and route, payment details, KRA PIN, withholding tax exemption and the buyer-initiated invoice flag.
- [Cooperative Member Profile](cooperative-member-profile.md) - A membership record for a cooperative or SACCO supplier: member number, joining date, share capital, savings and share deduction settings, and bank or mobile money details.
- [Milk Pricing Plan](milk-pricing-plan.md) - The price list for raw milk: a base price per litre, quality bonus and penalty tiers, and auto-rejection rules, with an effective period per company.
- [Milk Quality Parameter](milk-quality-parameter.md) - A catalogue entry for a laboratory test (butterfat, SNF, acidity, alcohol stability, antibiotic residue) with unit, category, test method and the KEBS minimum and maximum acceptable values.

## Collection and quality

- [Milk Collection](milk-collection.md) - One collection run: the day, shift, center and route, with one line per supplier giving litres and quality readings.
- [Milk Lab Sample](milk-lab-sample.md) - A laboratory sample with a table of test results.

## Advances, settlement and payment

- [Supplier Advance](supplier-advance.md) - A cash or in-kind advance paid to a supplier, with the recovery rule the settlement engine uses to deduct it from milk earnings.
- [Milk Settlement](milk-settlement.md) - The payment calculation for a period: it totals each supplier's accepted litres and amount, adds deductions and advance recoveries, applies withholding tax and shows the net payable.
- [Milk Payment Batch](milk-payment-batch.md) - A disbursement list built from a posted settlement: one line per supplier with the net amount, payment method and the mobile money number or bank account to pay.

## Processing and cooling

- [Cooling Record](cooling-record.md) - A tank cooling log: reception and target temperature, a table of timed temperature readings, the latest reading and the time taken to reach the target.
- [Milk Processing Record](milk-processing-record.md) - A processing batch such as pasteurization: input and output item, quantities and warehouses, the measured process parameters, and the loss.

## Compliance

- [Dairy Permit](dairy-permit.md) - A licence or permit (for example a KDB licence or public health permit) attached to a farm site or collection center, with its issue and expiry dates and an automatic status.

## Herd

- [Breed](breed.md) - A breed master (name, species, productivity notes) used by animals.
- [Herd](herd.md) - A group of animals kept together at a farm site, with type, production stage and supervisor.
- [Animal](animal.md) - An individual animal identified by a tag, with herd, breed, sex, birth date, origin, lineage and current stage.

