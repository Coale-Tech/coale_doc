---
title: Error messages
order: 30
---

Every message the app raises, grouped by DocType. `{0}`, `{1}` and `{2}` are replaced with names or values at run time. The message text is quoted exactly as the code raises it.

## Farm Site

| Message | When |
|---|---|
| Latitude must be between -90 and 90 degrees. | `latitude` outside the range |
| Longitude must be between -180 and 180 degrees. | `longitude` outside the range |
| Default Warehouse {0} belongs to company {1}, not {2}. | Warehouse company differs |
| Default Cost Center {0} belongs to company {1}, not {2}. | Cost center company differs |

See [Farm Site](../reference/farm-site.md).

## Collection Center

| Message | When |
|---|---|
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Warehouse {0} belongs to company {1}, not {2}. | Warehouse company differs |
| Permit {0} belongs to company {1}, not {2}. | Permit company differs |

See [Collection Center](../reference/collection-center.md).

## Milk Route

| Message | When |
|---|---|
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |

See [Milk Route](../reference/milk-route.md).

## Milk Supplier Profile

| Message | When |
|---|---|
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |
| Milk Route {0} not found. | Route no longer exists |
| Milk Route {0} belongs to a different company. | Route company differs |
| Milk Route {0} is not assigned to Collection Center {1}. | Route belongs to another center |
| Bank Account {0} belongs to company {1}, not {2}. | Bank account company differs |
| Mobile Money No must contain a valid phone number. | Fewer than 8 characters |

See [Milk Supplier Profile](../reference/milk-supplier-profile.md).

## Cooperative Member Profile

| Message | When |
|---|---|
| Share Capital Target ({0}) cannot be less than current Share Capital ({1}). | Share capital deduction is enabled and the target is below the current share capital |
| Savings Deduction Rate must be between 0 and 100. | Savings deduction is enabled and the rate is outside 0 to 100 |

See [Cooperative Member Profile](../reference/cooperative-member-profile.md).

## Milk Pricing Plan

| Message | When |
|---|---|
| Effective To date cannot be earlier than Effective From date. | Dates reversed |
| Base Price Per Litre cannot be negative. | Negative base price |
| Row {0}: Max Value must be greater than or equal to Min Value. | A tier has a non-zero maximum below its minimum |
| Row {0}: Rejection Reason is required. | A rejection rule has no reason |
| Another active Milk Pricing Plan overlaps this effective period for the same company. | Two active plans overlap |
| Milk Pricing Plan {0} is inactive. | A collection uses an inactive plan |
| Milk Pricing Plan {0} is not yet effective on {1}. | Collection date before Effective From |
| Milk Pricing Plan {0} expired before {1}. | Collection date after Effective To |

See [Milk Pricing Plan](../reference/milk-pricing-plan.md).

## Milk Collection

| Message | When |
|---|---|
| Collection Date cannot be in the future. | Date after today |
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |
| Milk Route {0} is not assigned to this Collection Center. | Route belongs to another center |
| At least one Milk Collection Line is required. | No lines |
| A supplier profile can only appear once per collection. Duplicate: {0} | Same profile on two lines |
| Quantity (Litres) must be greater than zero for supplier profile {0}. | Zero or negative litres |
| Rejection Reason is required for rejected line {0}. | Line ticked Is Rejected without a reason |
| Supplier profile {0} is assigned to Collection Center {1}, not {2}. | Profile belongs to another center |
| Supplier profile {0} is assigned to Milk Route {1}, not {2}. | Profile belongs to another route |
| Milk Supplier Profile {0} is inactive. | Profile not active |
| A pricing plan is required for supplier profile {0}. | No plan on the line or header |
| Please set the Default Raw Milk Item in Dairy Settings before submitting collections. | Stock posting is on and no raw milk item is set |
| Collection Center {0} does not have a Default Raw Milk Warehouse configured. | Stock posting is on and the center has no warehouse |

See [Milk Collection](../reference/milk-collection.md).

## Supplier Advance

| Message | When |
|---|---|
| Advance Amount must be greater than zero. | Amount is 0 or negative |
| Recovery Amount must be greater than zero. | Recovery amount is 0 or negative |
| Recovery percentage cannot exceed 100%. | Percentage type above 100 |
| Cannot cancel an advance with existing recoveries. Write it off instead. | Cancel after a recovery was recorded |

See [Supplier Advance](../reference/supplier-advance.md).

## Milk Settlement

| Message | When |
|---|---|
| Settlement To cannot be earlier than Settlement From. | Dates reversed |
| Collection Center {0} belongs to a different company. | Center company differs |
| Milk Route {0} is not assigned to the selected Collection Center. | Route belongs to another center |
| Milk Pricing Plan {0} belongs to a different company. | Plan company differs |
| An overlapping Milk Settlement already exists for the same filters. | Same company, center, route and plan with overlapping dates, not cancelled |
| Deduction Amount must be greater than zero for supplier profile {0}. | Deduction row of 0 or less |
| No submitted Milk Collections were found for the selected settlement range and filters. | Nothing to settle |
| Deduction supplier profile {0} has no matching submitted Milk Collection in this settlement range. | Deduction for a supplier with no collections in the period |
| Linked Payment Entry must be submitted. | Payment Entry is draft or cancelled |

See [Milk Settlement](../reference/milk-settlement.md).

## Milk Payment Batch

| Message | When |
|---|---|
| Please select a Settlement first. | Populate pressed with no settlement |

See [Milk Payment Batch](../reference/milk-payment-batch.md).

## Dairy Permit

| Message | When |
|---|---|
| A Dairy Permit must be linked to either a Farm Site or a Collection Center. | Neither link is set |
| Expiry Date cannot be earlier than Issue Date. | Dates reversed |
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |

See [Dairy Permit](../reference/dairy-permit.md).

## Herd

| Message | When |
|---|---|
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |

See [Herd](../reference/herd.md).

## Animal

| Message | When |
|---|---|
| Birth Date cannot be in the future. | Birth date after today |
| Herd {0} belongs to company {1}, not {2}. | Herd company differs |
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Supplier is required when Source Type is Purchased. | Purchased without a supplier |
| Mother Animal cannot be the same record. | Mother is the animal itself |

See [Animal](../reference/animal.md).

## Collection line checks

Raised while a [Milk Collection](../reference/milk-collection.md) is saved.

| Message | When |
|---|---|
| Milk Supplier Profile {0} was not found. | The profile on a line does not exist |
| Supplier profile {0} belongs to company {1}, not {2}. | The profile's company differs from the collection's company |

## API

| Message | When |
|---|---|
| Not permitted | `get_milk_settlement_preview` called by a user without read permission on Milk Settlement |
