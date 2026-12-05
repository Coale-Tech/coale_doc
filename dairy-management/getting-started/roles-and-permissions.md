---
title: Roles and permissions
order: 30
---

The app installs eleven roles from its fixture. Permissions are set on each DocType; the matrix below is read from the DocType definitions. Child tables inherit access from their parent. System Manager has full access to every DocType, shown in the last column.

Legend: **R** read, **W** write, **C** create, **D** delete, **S** submit, **X** cancel. A blank cell means the role has no access. Report, export and print rights are listed on each [reference page](../reference/README.md).

| DocType | Dairy System Manager | Dairy Operations Manager | Farm Supervisor | Milk Collection Clerk | Quality Lab User | Settlement Officer | Animal Health Officer | Herd Records Officer | Dairy Compliance Officer | Dairy Executive | Processing Manager | System Manager |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Animal | RWCD | RWCD | RWC | R | R | R | R | RWC | R | R |  | RWCD |
| Breed | RWCD | RWCD | RWC | R | R | R | R | RWC | R | R |  | RWCD |
| Collection Center | RWCD | RWCD |  | R | R | R |  |  | R | R |  | RWCD |
| Cooling Record | RWCD | RWCD |  | RWC | R |  |  |  |  | R |  | RWCD |
| Cooperative Member Profile | RWCD | R |  |  |  | RWC |  |  |  | R |  | RWCD |
| Dairy Permit | RWCD | R | R |  |  |  |  |  | RWCD | R |  | RWCD |
| Dairy Settings | RWCD | RW |  |  |  |  |  |  |  | R |  | RWCD |
| Farm Site | RWCD | RWCD | RWC | R | R | R | R | RWC | R | R |  | RWCD |
| Herd | RWCD | RWCD | RWC | R | R | R | R | RWC | R | R |  | RWCD |
| Milk Collection | RWCDSX | RWCDSX |  | RWCSX | R |  |  |  |  | R |  | RWCDSX |
| Milk Lab Sample | RWCDSX | R |  |  | RWCS |  |  |  |  | R |  | RWCDSX |
| Milk Payment Batch | RWCD |  |  |  |  | RWC |  |  |  | R |  | RWCD |
| Milk Pricing Plan | RWCD | RWCD |  | R |  | RWC |  |  |  | R |  | RWCD |
| Milk Processing Record | RWCDSX | RWCSX |  |  |  |  |  |  |  | R |  | RWCDSX |
| Milk Quality Parameter | RWCD | R |  |  | RWC |  |  |  |  | R |  | RWCD |
| Milk Route | RWCD | RWCD |  | R | R | R |  |  | R | R |  | RWCD |
| Milk Settlement | RWCDSX | RWCDSX |  |  |  | RWCDSX |  |  |  | R |  | RWCDSX |
| Milk Supplier Profile | RWCD | RWCD |  | RWC | R | RWC |  |  |  | R |  | RWCD |
| Supplier Advance | RWCDSX | RWCSX |  |  |  | RWCS |  |  |  | R |  | RWCDSX |

## Typical assignments

| Role | What the matrix lets it do |
|---|---|
| Dairy System Manager | Full access to every dairy DocType, including settings. |
| Dairy Operations Manager | Run collections, settlements, pricing, advances and processing; edit settings but not delete them. |
| Milk Collection Clerk | Create, save, submit and cancel Milk Collections; create supplier profiles and cooling records. |
| Quality Lab User | Create and submit lab samples; create quality parameters; read collections. |
| Settlement Officer | Create, submit and cancel settlements; create advances, payment batches, pricing plans, supplier profiles and cooperative member profiles. |
| Dairy Compliance Officer | Full access to Dairy Permit; read access to sites, centers and routes. Receives the permit reminder ToDos. |
| Farm Supervisor, Herd Records Officer | Create farm sites, herds, animals and breeds. |
| Animal Health Officer | Read access to herd and site records. |
| Dairy Executive | Read access to every dairy DocType. |
| Processing Manager | The role is installed, but no DocType in the app grants it a permission. Assign it together with Dairy Operations Manager for processing work. |

## Notes

- Submitting needs the **S** right on the DocType; cancelling needs **X**. A Milk Collection Clerk can submit collections but cannot submit settlements.
- The whitelisted method `get_milk_settlement_preview` requires read permission on Milk Settlement. See [API reference](../developer/api-reference.md).
- The hourly cooling alert and the daily permit reminders create ToDos for every user holding the Dairy Operations Manager and Dairy Compliance Officer roles respectively.
