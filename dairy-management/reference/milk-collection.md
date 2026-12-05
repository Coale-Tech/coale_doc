---
title: Milk Collection
order: 90
---

One collection run: the day, shift, center and route, with one line per supplier giving litres and quality readings. Submitting it fixes the prices and posts accepted litres to stock.

**Module:** Collection and Quality. **Kind:** submittable.

![Milk Collection list](../images/milk-collection-01-list.png)

![Submitted Milk Collection](../images/milk-collection-02-form.png)

![Milk Collection line detail](../images/milk-collection-03-line-detail.png)

![Rejected collection line](../images/milk-collection-05-rejected-line.png)

## Naming

Naming series (`naming_series` field, hidden), default `MCL-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Data |  | MCL-.YYYY.-.#### |  | Hidden. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Collection Date** | `collection_date` | Date | v | Today |  | List view. |
| **Shift** | `shift` | Select | v | Morning | Morning, Evening | List view. |
| **Collection Center** | `collection_center` | Link | v |  | -> Collection Center | List view. |
| **Milk Route** | `milk_route` | Link |  |  | -> Milk Route |  |
| **Default Pricing Plan** | `pricing_plan` | Link | v |  | -> Milk Pricing Plan |  |
| **Supervisor** | `supervisor` | Link |  |  | -> Employee |  |
| **Currency** | `currency` | Link |  |  | -> Currency | Read-only. |

### Collection Lines

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Lines** | `lines` | Table | v |  | -> Milk Collection Line |  |

### Totals

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Suppliers** | `total_suppliers` | Int |  |  |  | Read-only. |
| **Total Quantity (Litres)** | `total_quantity_litres` | Float |  |  |  | Read-only. |
| **Average Butterfat (%)** | `average_butterfat_percent` | Percent |  |  |  | Read-only. |
| **Average SNF (%)** | `average_snf_percent` | Percent |  |  |  | Read-only. |
| **Total Rejected (Litres)** | `total_rejected_litres` | Float |  |  |  | Read-only. |
| **Rejection Rate (%)** | `rejection_rate_percent` | Percent |  |  |  | Read-only. |
| **Total Amount** | `total_amount` | Currency |  |  |  | Read-only. |
| **Status** | `status` | Select |  | Draft | Draft, Submitted, Quality Reviewed, Stock Posted, Closed, Cancelled | Read-only. |
| **Stock Entry** | `stock_entry` | Link |  |  | -> Stock Entry | Read-only. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> Milk Collection | Read-only. |

## Child table: Milk Collection Line

Rows of the `lines` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile | List view. |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. List view. |
| **Supplier Name** | `supplier_name` | Data |  |  |  | Read-only. List view. |
| **Pricing Plan** | `pricing_plan` | Link |  |  | -> Milk Pricing Plan | Read-only. |
| **Quantity (Litres)** | `quantity_litres` | Float | v |  |  | List view. |
| **Butterfat (%)** | `butterfat_percent` | Percent |  |  |  |  |
| **SNF (%)** | `snf_percent` | Percent |  |  |  |  |
| **Temperature (°C)** | `temperature_c` | Float |  |  |  |  |

### Platform Tests

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alcohol Test** | `alcohol_test_result` | Select |  | Not Tested | Not Tested, Pass, Fail |  |
| **Lactometer Reading** | `lactometer_reading` | Float |  |  |  |  |
| **Clot on Boiling** | `clot_on_boiling` | Select |  | Not Tested | Not Tested, Pass, Fail |  |
| **Organoleptic Assessment** | `organoleptic_assessment` | Select |  |  | Normal, Abnormal Smell, Abnormal Color, Abnormal Taste |  |
| **Density (g/mL)** | `density` | Float |  |  |  |  |
| **Acidity (%)** | `acidity_percent` | Float |  |  |  |  |
| **Added Water (%)** | `added_water_percent` | Float |  |  |  | Read-only. |

### Quality Result

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Quality Grade** | `quality_grade` | Select |  |  | Grade A, Grade B, Grade C, Rejected | Read-only. List view. |
| **Rejection Code** | `rejection_code` | Select |  |  | R01 - Failed Alcohol Test, R02 - Adulteration Detected, R03 - High Acidity, R04 - Abnormal Organoleptic, R05 - Temperature Exceeded, R06 - Below Minimum Quality, R99 - Other | Shown when `is_rejected`. |
| **Is Rejected** | `is_rejected` | Check |  |  |  |  |
| **Rejection Reason** | `rejection_reason` | Small Text |  |  |  |  |
| **Quality Status** | `quality_status` | Data |  |  |  | Read-only. |
| **Rate** | `rate` | Currency |  |  |  | Read-only. List view. |
| **Amount** | `amount` | Currency |  |  |  | Read-only. List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy Operations Manager | v | v | v | v | v | v | v | v | v | v |
| Milk Collection Clerk | v | v | v |  | v | v | v | v | v | v |
| Quality Lab User | v |  |  |  |  |  |  | v | v | v |
| Stock Manager | v |  |  |  |  |  |  | v | v | v |
| Stock User | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Collection Center](collection-center.md): via `collection_center`
- [Milk Route](milk-route.md): via `milk_route`
- [Milk Pricing Plan](milk-pricing-plan.md): via `pricing_plan`
- `Employee` (stock Frappe/ERPNext DocType): via `supervisor`
- `Currency` (stock Frappe/ERPNext DocType): via `currency`
- `Stock Entry` (stock Frappe/ERPNext DocType): via `stock_entry`
- [Milk Supplier Profile](milk-supplier-profile.md): via `supplier_profile`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`

## Behaviour

- `validate()` sets `currency` from the company, then checks: date not in the future, the center, route and plan belong to the company, the route belongs to the center, at least one line, no supplier twice, quantity above zero on every line, and a reason on every manually rejected line.
- For every line the controller fills the supplier, applies the plan, may auto-reject the line, then sets rate, grade, quality status and amount. See [Milk collection and quality](../workflows/milk-collection-and-quality.md) and [Quality grading and rejection](../workflows/quality-grading-and-rejection.md).
- Totals use accepted lines only for litres and amount; rejected litres are totalled separately. The averages for butterfat and SNF are weighted by accepted litres.
- `on_submit()` sets `Status` to Submitted and, when `Auto Create Stock Entry on Collection Submit` is on in [Dairy Settings](dairy-settings.md), creates and submits a Material Receipt Stock Entry in the center's Default Raw Milk Warehouse for the accepted litres at an average basic rate of total amount divided by litres. The entry is linked in `Stock Entry` and `Status` becomes Stock Posted. If every line is rejected there is nothing to post, and the status stays Submitted.
- `on_cancel()` cancels the linked Stock Entry and sets `Status` to Cancelled.

## Validation messages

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

## Related pages

- [Milk collection and quality](../workflows/milk-collection-and-quality.md)
- [Quality grading and rejection](../workflows/quality-grading-and-rejection.md)
