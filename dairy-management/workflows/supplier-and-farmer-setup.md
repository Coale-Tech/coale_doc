---
title: Supplier and farmer setup
order: 10
---

Every collection, advance and settlement line points to a [Milk Supplier Profile](../reference/milk-supplier-profile.md): the dairy-side record of an ERPNext **Supplier**. This page covers creating farmers, a tax-exempt commercial farm and a cooperative.

## Prerequisites

- The farmer exists as an ERPNext **Supplier** (the profile takes its name from the supplier).
- A [Collection Center](../reference/collection-center.md) and, optionally, a [Milk Route](../reference/milk-route.md) exist. See [Sites, centers and routes](sites-centers-and-routes.md).

## 1. Create the profile

Open `/desk/milk-supplier-profile` and choose **Add Milk Supplier Profile**.

![Milk Supplier Profile list](../images/milk-supplier-profile-01-list.png)

1. Pick the **Supplier**. Each supplier can have one profile.
2. Pick the **Company** and the **Supplier Type**: Smallholder, Commercial Farm, Cooperative, Aggregator or Other.
3. Pick the **Collection Center** and, if the supplier is on a fixed round, the **Milk Route**. When set, these must match the collection header on every [Milk Collection](milk-collection-and-quality.md) line.
4. Enter the payment details: **Mobile Money No** (at least 8 characters) for M-Pesa payments, and/or a **Bank Account**.
5. Under tax and compliance, enter the **KRA PIN** if you hold it, and tick **Active**.
6. Save.

![Milk Supplier Profile form](../images/milk-supplier-profile-02-form.png)

## 2. Tax-exempt suppliers

Tick **Withholding Tax Exempt** and enter the **WHT Exemption Certificate No** (the field appears once the box is ticked). The [settlement engine](settlement-engine.md) then applies a 0 rate to this supplier's line instead of the rate in [Dairy Settings](../getting-started/system-settings.md). In the sample, Mwangi Kariuki is exempt with certificate `WHT-EX-0001`.

![Tax-exempt commercial farm](../images/milk-supplier-profile-03-tax-exempt.png)

## 3. Buyer-initiated invoices

Tick **Buyer Initiated Invoice Required** for suppliers (typically cooperatives) that do not invoice you. When their settlement is submitted, the app creates and submits a Purchase Invoice for the supplier's line, using the **Default Tax Template** if one is chosen. The sample cooperative has this ticked.

## 4. Cooperative members

For cooperatives and SACCO suppliers you can also keep a [Cooperative Member Profile](../reference/cooperative-member-profile.md): member number, joining date, share capital and savings settings and payout details.

![Cooperative Member Profile](../images/cooperative-member-profile-01-form.png)

The savings and share-capital deduction settings are validated and stored. They do not generate deductions in a settlement; record contributions as manual deduction lines (see [Settlement engine](settlement-engine.md)).

## Verify

Open the list view: the supplier appears with its center, type and active flag. Starting a new Milk Collection and adding the supplier should fill the name and pricing on save.

## Common errors

| Message | Fix |
|---|---|
| Mobile Money No must contain a valid phone number. | Enter at least 8 characters. |
| Milk Route {0} is not assigned to Collection Center {1}. | Choose a route that belongs to the same center, or change the center. |
| Bank Account {0} belongs to company {1}, not {2}. | Pick a bank account of the profile's company. |
| Milk Supplier Profile {0} is inactive. (at collection time) | Tick **Active** on the profile. |
