---
title: Transport
order: 60
---

This workflow covers school transport from start to finish: registering vehicles, defining routes with dated fares, subscribing students, applying approved discounts and sending the term fare to the Bursar as a draft invoice. The Transport Manager runs the routes and vehicles, the Bursar prices and invoices subscriptions, and the Head Teacher may approve discounts.

## Goal

Every vehicle has its papers on record, every route has a fare schedule that keeps its history, every transport student has one subscription whose fare was chosen by the system, and each fare reaches the Accounts team as a draft Sales Invoice.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Transport Manager** for vehicles and routes, **Bursar** for subscriptions, discounts and invoicing, **Head Teacher** for discounts. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Switch | **Enable Transport Module** is ticked on the **School** tab of [Education Settings](../getting-started/education-settings.md). The **Kenya → Transport Subscription** button on a Student only shows while it is on. |
| Finance settings | On the **Finance** tab: **Company**, **Cost Center**, **Transport Invoice Item**, **Default Transport Account** and **Default Currency**. They are needed only for invoicing. |
| Accounts | The transport item is an enabled, non-stock sales item. The transport account is an enabled, non-group Income account of the company. The default currency equals the company currency. |
| Students | An enabled **Student** with a linked **Customer** before an invoice is created. A student whose **Boarder Status** is `Boarder` cannot hold an **Active** subscription. |
| Invoicing user | The **Bursar** role plus a role that can create Sales Invoices, such as **Accounts User**. |
| Price list | A default selling price list in Selling Settings for the company. |

## Steps

### 1. Switch transport on and check the finance settings

Open **Education → Education Settings**. On the **School** tab tick **Enable Transport Module**. On the **Finance** tab set the five finance settings above and save.

![Finance tab of Education Settings with the transport item and account](../images/education-settings-03-finance.png)

### 2. Register the vehicles

Open **Education → Kenya Transport → Transport Vehicle** and choose **Add Transport Vehicle**. Enter the **Vehicle Registration (Number Plate)**, **Vehicle Type**, **Vehicle Status** and **Seating Capacity**. In **Compliance & Documentation** enter the insurance provider, policy number and **Insurance Expiry Date**, the **Last NTSA Inspection** and the **NTSA Inspection Expiry**, and attach the certificates. Under **Assignment** choose the driver and the routes. Save. Field by field: [Transport Vehicle](../reference/transport-vehicle.md).

![Transport Vehicle list](../images/transport-02-vehicles-list.png)

### 3. Define the routes and their fares

1. Open **Education → Kenya Transport → Transport Route** and choose **Add Transport Route**.
2. Enter the **Route Code**, **Route Name** and **Route Status**, and choose the **Assigned Vehicle** and **Assigned Driver**.
3. In **Effective Transport Fares** add one row for each trip type you sell (`One Way Morning`, `One Way Evening`, `Two Way`), with the **Term Fare** and the **Effective From** date.
4. In **Pickup/Drop-off Points** list the stops with their **Sequence Order** and **Est. Arrival Time**.
5. Save. Each fare row needs a trip type and a date, and a trip type cannot have two rows with the same date.

![Transport Route list](../images/transport-01-routes-list.png)

To change a price later, do not edit the old row. Add a new row for the same trip type with the new **Effective From** date. Subscriptions that start on or after that date take the new fare; earlier ones keep the old one. Field by field: [Transport Route](../reference/transport-route.md).

### 4. Subscribe a student

1. Open the Student and press **Kenya → Transport Subscription**, then **Add Transport Subscription**. Or open **Education → Kenya Transport → Transport Subscription** and choose **Add Transport Subscription**.
2. Choose the **Student**, the **Route**, the **Trip Type**, the **Pickup Point** (free text), the **Academic Term** and the **Start Date**. **Gross Fare** is filled in from the route's fare schedule as soon as the route, trip type and start date are set.
3. Set **Subscription Status** to `Active` and **Payment Status** to `Unpaid`.
4. Save. The name is `TRANS-SUB-<year>-<number>` and **Net Fare** is calculated.

![Transport Subscription list](../images/transport-03-subscriptions-list.png)

If the route has no fare for the trip type on the start date, the save stops with `No fare is effective for this trip type on the subscription start date.` Add the fare row or change the start date.

### 5. Apply a discount (Bursar or Head Teacher)

A user holding **Bursar** or **Head Teacher** sees the discount fields. Choose the **Discount Type** (`Percent` or `Amount`), enter the **Discount Value** and a **Discount Reason**, and save. **Net Fare** is the gross fare less the discount: 15,000 less 10 percent is 13,500. **Discount Approved By** records who saved the discount and cannot be edited. Another role gets `Only a Bursar or Head Teacher may change discount fields.` See [Transport Subscription](../reference/transport-subscription.md#controller-behaviour) for the other discount messages.

### 6. Create the draft invoice (Bursar)

On a saved, **Active** subscription, press **Create Draft Invoice** and confirm `Create a draft invoice for the selected net fare?`. If the form has unsaved changes, save first.

![Invoiced subscription with the View Invoice button and the Sales Invoice link](../images/transport-subscription-02-form-invoiced.png)

The system creates a draft Sales Invoice for the student's Customer, one line of the transport item at the **Net Fare**, and links it in **Sales Invoice**. The message is `Draft transport invoice created.` Press **View Invoice** to open it. Review the invoice and **Submit** it in Accounts. The subscription is not updated when the invoice is paid: set **Payment Status** yourself. For the wider billing picture see [Fees and billing](fees-and-billing.md).

![Draft Sales Invoice created from a transport subscription](../images/transport-04-draft-invoice.png)

### 7. Keep the vehicle papers in date

Every Monday at 08:00 the compliance check reads each **Active** vehicle's insurance and NTSA expiry dates and writes an Error Log titled `Transport vehicle compliance alerts` when any are past or within 30 days. The Transport Manager should open **Error Log**, filter the **Title** and update the vehicle when papers are renewed. See [Transport Vehicle](../reference/transport-vehicle.md#controller-behaviour) and [Scheduled jobs](../administration/scheduled-jobs.md).

### 8. End or pause a subscription

Set **Subscription Status** to `Suspended`, `Cancelled` or `Expired` and, if you wish, enter an **End Date** that is not before the start date. A route's **Total Subscribers** counts only `Active` subscriptions, and these are supplied by the `route_summary` call described in [Transport Route](../reference/transport-route.md#controller-behaviour).

## What happens in the background

- Every save of a subscription re-reads the route's fares, recomputes **Gross Fare** and **Net Fare**, and checks the discount and boarder rules.
- Creating the invoice also saves the subscription once more, so a changed fare schedule cannot alter a fare that has already been invoiced: an invoiced subscription refuses changes to its student, route, trip type, start date and discount.
- The Student form's **Kenya** buttons only open a filtered list; they do not create records.

## How to verify

- The subscription shows a **Gross Fare** equal to the route fare for the start date and a **Net Fare** equal to the gross fare less the discount.
- After invoicing, the **Sales Invoice** field holds an `ACC-SINV-...` name and **View Invoice** opens a draft with the transport item at the net fare.
- The Transport Subscription list shows the **Net Fare** and **Payment Status** of every learner on a route.
- After the Monday check, the Error Log lists vehicles whose papers need renewing.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `No fare is effective for this trip type on the subscription start date.` | The route has no fare for the trip type on or before the start date. Add a fare row or move the start date. |
| `A full boarder cannot have an Active transport subscription.` | The student's **Boarder Status** is `Boarder`. Use another status, or correct the student's boarder status. |
| `Only a Bursar or Head Teacher may change discount fields.` | Sign in as a user with one of those roles. |
| `A reason is required for a discount.` | Fill in **Discount Reason**. |
| `The fare of an invoiced subscription cannot change. Keep its effective fare history.` | The route's fares changed so that the recalculated fare differs from the invoiced one. Keep the invoiced subscription as it is and start a new subscription for the new fare. |
| `Save the subscription before creating an invoice.` | Save the form first. |
| `Configure <setting> in Education Settings (Finance tab) before invoicing.` | Fill in the named setting on the Finance tab. |
| `The student must have a linked Customer before invoicing.` | Open the Student and make sure it has a Customer. |
| `Only an active subscription with a positive net fare can be invoiced.` | Set the status to `Active`, or check the fare. |
| `Invoice already linked.` | The subscription already has an invoice; use **View Invoice**. |
| `Transport income account must be an enabled ledger account in the configured company.` | Choose an enabled, non-group Income account of the company in **Default Transport Account**. |

See [Troubleshooting](../administration/troubleshooting.md) for more.

## Related pages

- [Transport Route](../reference/transport-route.md)
- [Transport Vehicle](../reference/transport-vehicle.md)
- [Transport Subscription](../reference/transport-subscription.md)
- [Education Settings](../getting-started/education-settings.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
