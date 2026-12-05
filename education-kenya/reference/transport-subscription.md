---
title: Transport Subscription
order: 140
---

A **Transport Subscription** puts one student on one [Transport Route](transport-route.md) for a term. It picks the fare from the route's fare schedule, applies an optional approved discount, and can produce a draft Sales Invoice for the net fare. The process is described in [Transport](../workflows/transport.md).

![Transport Subscription with a 10 percent discount and the Create Draft Invoice button](../images/transport-subscription-01-form-discount.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student | `student` | Link → Student | Yes | The learner. Shown in the list. |
| Student Name | `student_name` | Data | | Read-only, copied from the student. |
| Route | `route` | Link → [Transport Route](transport-route.md) | Yes | The route. Shown in the list. |
| Route Name | `route_name` | Data | | Read-only, copied from the route. |
| Trip Type | `trip_type` | Select | Yes | `One Way Morning`, `One Way Evening` or `Two Way` (default). Selects which fare rows apply. Shown in the list. |
| Pickup Point | `pickup_point` | Data | | Free text, normally one of the route's pickup points. Not validated. |
| Academic Term | `subscription_term` | Link → Academic Term | Yes | The term the subscription is for. Informational: the fare is chosen from **Start Date**, not from the term. |
| Subscription Status | `subscription_status` | Select | Yes | `Active`, `Suspended`, `Cancelled` or `Expired`. Shown in the list. Set by hand. |
| Gross Fare | `fee_amount` | Currency | | Read-only. The route fare for the trip type on the start date. |
| Net Fare | `net_amount` | Currency | | Read-only. Gross Fare less the discount. Shown in the list. This is the amount invoiced. |
| Discount Type | `discount_type` | Select | | `None` (default), `Percent` or `Amount`. Permission level 1. |
| Discount Value | `discount_value` | Currency | | Default 0. A percentage when the type is `Percent`, an amount when it is `Amount`. Permission level 1. |
| Discount Reason | `discount_reason` | Small Text | | Mandatory when **Discount Value** is above 0. Permission level 1. |
| Discount Approved By | `discount_approved_by` | Link → User | | Read-only. Set to the user who saved the discount. Permission level 1. |
| Payment Status | `payment_status` | Select | Yes | `Unpaid`, `Partially Paid`, `Paid` or `Waived`. Set by hand. Shown in the list. |
| Sales Invoice | `sales_invoice` | Link → Sales Invoice | | Read-only. Filled in by **Create Draft Invoice**. |
| Start Date | `start_date` | Date | Yes | First day of the subscription. Chooses the fare. |
| End Date | `end_date` | Date | | Optional. Cannot be before the start date. |
| Notes | `notes` | Text | | Free text. |

## Naming and child tables

- Name: `TRANS-SUB-{YYYY}-{#####}`, for example `TRANS-SUB-2026-00040`. Not submittable; track changes is on. No child tables.
- Linked from: the Student form's **Kenya → Transport Subscription** button, which opens this list filtered to the student (shown when **Enable Transport** is on in [Education Settings](../getting-started/education-settings.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Transport Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Bursar | Yes | Yes | Yes | | report, export, print, email, share |
| Head Teacher | Yes | Yes | | | |

The four discount fields have **permission level 1**, so a role needs a level-1 row to see or change them:

| Role (level 1) | Read | Write |
|---|---|---|
| Bursar | Yes | Yes |
| Head Teacher | Yes | Yes |
| Transport Manager | Yes | |

The row-level rule on the other transport DocTypes does not apply here, so a **Bursar** can open and create subscriptions. The **Create Draft Invoice** action needs more than the rows above: see [Create Draft Invoice](#create-draft-invoice). Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

Every save runs the checks below, in this order, and recalculates the fares from the route.

| Message | Meaning |
|---|---|
| `Discount approval is set by the server.` | **Discount Approved By** was edited directly. It is only filled in by the save. |
| `Only a Bursar or Head Teacher may change discount fields.` | The user changed a discount field without holding **Bursar** or **Head Teacher**. |
| `Invoice linkage is set by the invoice action.` | **Sales Invoice** was edited by hand. |
| `An invoiced subscription cannot change its student, fare selection or discount.` | After an invoice is linked, **Student**, **Route**, **Trip Type**, **Start Date** and the discount fields are fixed. |
| `End date cannot be before start date.` | **End Date** is earlier than **Start Date**. |
| `A full boarder cannot have an Active transport subscription.` | The student's **Boarder Status** is `Boarder` and the status is `Active`. Use another status, or change the student's boarder status. |
| `No fare is effective for this trip type on the subscription start date.` | The route has no fare row for the trip type on or before the start date. See [Transport Route](transport-route.md#controller-behaviour). |
| `The fare of an invoiced subscription cannot change. Keep its effective fare history.` | The recalculated gross or net fare differs from the one that was invoiced. |

**Discount.** After the fare is chosen, the net fare is calculated as follows:

| Discount Type | Net Fare |
|---|---|
| `None` | Gross Fare. **Discount Value** must be 0. |
| `Percent` | Gross Fare × (1 − value ÷ 100). |
| `Amount` | Gross Fare − value. |

For example a `Two Way` fare of 15,000 with `Percent` 10 gives a net fare of 13,500, and with `Amount` 2,000 gives 13,000. These messages come from the discount rules:

| Message | Meaning |
|---|---|
| `Select a discount type before entering a discount.` | A value is entered while the type is `None`. |
| `Discount cannot exceed 100 percent.` | `Percent` above 100. |
| `Discount cannot exceed the fare.` | `Amount` larger than the gross fare. |
| `Invalid discount type.` | A type other than `None`, `Percent` or `Amount`. |
| `A reason is required for a discount.` | A positive discount without **Discount Reason**. |
| `Discount must be a finite non-negative amount.` | The value is not a number. A negative or very large value gives `Discount must be finite and between 0 and 999999999999.` |

When a discount field changes and the value is above zero, **Discount Approved By** is set to the user who saved it. Changing the discount back to zero clears the approver.

**On the form.** Changing **Route**, **Trip Type** or **Start Date** asks the server for the fare (`frappe_education_kenya.transport.get_fare`, GET, which needs read access to the route) and shows it in **Gross Fare**. The value is always recalculated on save. For a saved, invoiced subscription a **View Invoice** button opens the Sales Invoice.

### Create Draft Invoice

On a saved subscription whose status is `Active` and which has no invoice yet, a user with the **Bursar** role sees **Create Draft Invoice**. If the form has unsaved changes the message is `Save the subscription before creating an invoice.` Otherwise a confirmation asks `Create a draft invoice for the selected net fare?`. The action (`frappe_education_kenya.transport.create_invoice`, POST) is only available to the **Bursar** role, and also needs write permission on the subscription and create permission on Sales Invoice. The **Bursar** role itself carries read access to Sales Invoice, so give the invoicing user an accounts role that can create invoices (for example **Accounts User**) in addition to **Bursar**.

The invoice is created from the finance settings in [Education Settings](../getting-started/education-settings.md) (Finance tab). If one is missing the message is `Configure <setting> in Education Settings (Finance tab) before invoicing.`, where the setting is **Company**, **Cost Center**, **Transport Invoice Item**, **Default Transport Account** or **Default Currency**. Further checks:

| Message | Meaning |
|---|---|
| `Invoice already linked.` | The subscription already has a Sales Invoice; nothing is created. |
| `Only an active subscription with a positive net fare can be invoiced.` | The status is not `Active` or the net fare is 0. |
| `The student must have a linked Customer before invoicing.` | The Student's **Customer** field is empty. |
| `Transport income account must be an enabled ledger account in the configured company.` | **Default Transport Account** must be an enabled, non-group Income account of the company. |
| `Transport cost center must belong to the configured company and cannot be a group.` | **Cost Center** belongs to another company or is a group. |
| `Transport item must be an enabled non-stock sales item.` | **Transport Invoice Item** is disabled, stock-maintained or not a sales item. |
| `Transport currency must match the configured company's currency.` | **Default Currency** differs from the company currency. |

On success the action creates a **draft** Sales Invoice for the student's Customer: one line of the transport item, quantity 1, rate equal to the **Net Fare**, posting date and due date today, pricing rules ignored, and the company, cost centre, income account and currency from the settings. It stores the invoice name in **Sales Invoice** and shows `Draft transport invoice created.` The invoice stays a draft until a user submits it. The price list on the invoice follows the normal Sales Invoice defaults (the Customer's or Customer Group's default price list, then the default **Selling Price List** in Selling Settings), so keep a default selling price list set for the invoicing company.

![Draft Sales Invoice created from a subscription](../images/transport-04-draft-invoice.png)

The subscription's **Payment Status** is not updated from the invoice; change it by hand when the invoice is paid.

![Invoiced subscription showing the Sales Invoice link and View Invoice button](../images/transport-subscription-02-form-invoiced.png)

## Related pages

- [Transport](../workflows/transport.md)
- [Transport Route](transport-route.md)
- [Transport Vehicle](transport-vehicle.md)
- [Education Settings](../getting-started/education-settings.md)
- [Fees and billing](../workflows/fees-and-billing.md)
