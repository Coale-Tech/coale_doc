---
title: Customers and Sales People
order: 30
---

Assigning a customer and a sales person to an order is optional but recommended. The customer record drives loyalty-point accrual, store-credit lookups, and the address printed on the receipt. The sales person is recorded on the invoice for commission reporting.

## Selecting a customer

The **Customer** field occupies the left two-thirds of the row at the top of the cart panel (`CustomerSelectorInline.vue`).

![Customer selector dropdown open showing Search/Recent/New tabs](../images/customers-01-selector-open.png)

### Steps

1. Click anywhere on the **Customer** card (the row labelled "Select").
2. The inline dropdown opens with three tabs: **Search**, **Recent**, and **New**.

**Search tab (default)**:
1. Type part of the customer's name, phone number, or any searchable field.
2. After 150 ms the component calls `frappe.client.get_list` with the search term and returns matching Customer records.
3. Each result shows the customer's name (bold) and phone or email below.
4. Click a result to select the customer and close the dropdown.

**Recent tab**:
1. Click **Recent** to list customers from the most recent invoices in the current session (stored in `localStorage`).
2. Click a name to select.

The **Search** tab shows "Type to search customers" when the input is empty. It shows "No customers found" if no records match the search term.

### Keyboard navigation

Once the dropdown is open, use **↑ / ↓** to highlight results and **Enter** to select. Press **Escape** to close without selecting.

### Customer group badge and address

After selecting a customer, the card shows:
- A **customer group** badge below the name (grey).
- An **address** dropdown if the customer has one or more linked addresses. Selecting an address stores it on the cart for the invoice.

### Customer stats

Click the bar-chart icon (![bar-chart](../images/customers-03-selected.png)) on the selected customer card to toggle the stats bar:

| Stat | Source |
|------|--------|
| Orders | `customerStats.total_orders` from `coale_pos.api.pos.get_customer_stats` |
| Total spent | `customerStats.total_spent` |
| Loyalty points | `customerStats.loyalty_points` (hidden if 0) |
| Overpayment credit | `customerStats.overpayment_credit` (hidden if 0) |

### Clearing a customer

Click the **×** button inside the customer card to clear the selection. The customer field reverts to "Select".

---

## Quick-create a new customer

![New customer inline form](../images/customers-04-create-new.png)

To create a customer without leaving the POS:

1. Open the customer dropdown and click **New**.
2. Fill in the inline form:

| Field | Required | Notes |
|-------|----------|-------|
| **Name** | Yes | Customer's full name or business name |
| **Phone** | No | Mobile number; used for SMS receipts |
| **Email** | No | Used for email receipts |
| **Customer Group** | No | Defaults to "Individual"; sets pricing, loyalty tier |
| **Tax ID** | No | KRA PIN for B2B invoices |

3. Click **Create**. The component calls `frappe.client.insert` with `doctype: 'Customer'`.
4. On success the new customer is selected automatically and the dropdown closes.

Validation: **Name** is the only required field. The form shows inline error text if the field is left blank on submit.

---

## Sales person

![Sales person selector dropdown](../images/customers-05-sales-person.png)

The **Sold by** dropdown (`SalesPersonSelector.vue`) occupies the right third of the customer/sales-person row. It is a native `<select>` element populated from `posStore.salesPersons`, which comes from the POS Profile's **Sales Team** child table.

| UI element | Behaviour |
|-----------|-----------|
| "Select" placeholder | No sales person assigned (default) |
| Sales person name | Optional `(X% commission)` suffix when `commission_rate` is set |
| **×** clear button | Appears when a person is selected; clears the assignment |

The selected sales person's name is stored in `posStore.selectedSalesPerson` and written to `custom_created_by_sales_person` on the draft or `Sales Person` child table row on the submitted invoice.

### Who can be selected

Only sales persons listed in the POS Profile's **Sales Team** child table appear in the dropdown. To add a sales person, open the POS Profile in Desk, go to the **Sales Team** table, and add a row.

---

## Walk-in sales (no customer)

If no customer is selected when the cashier clicks **Checkout**, the system uses the POS Profile's **Customer** field (the default walk-in customer). This is typically a generic record such as "Walk-in Customer". The sales person field is left blank.

---

## Background behaviour

- On customer selection, the component fetches addresses via `frappe.client.get_list` (`doctype: 'Address'`, linked to the customer) and populates the address dropdown.
- Customer stats are fetched from `coale_pos.api.pos.get_customer_stats` only when the stats button is clicked (lazy load).
- The selected customer is stored in `posStore.customer` (reactive). Clearing it sets `posStore.customer = null` and clears `posStore.selectedAddress`.
- `recentCustomers` is stored in `localStorage` under the key `coale-pos-recent-customers` and updated on each customer selection.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "No customers found" | Customer name not in the system | Create the customer via the **New** inline form or in Desk |
| Customer stats show 0 orders | Customer has no past POS invoices | Expected for new customers |
| Sales person dropdown is empty | POS Profile's Sales Team table is empty | Add sales persons to the POS Profile in Desk |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [POS Profile](../getting-started/pos-profiles-and-stores.md)
- [Loyalty Points](loyalty-points.md)
- [Store and Customer Credit](store-and-customer-credit.md)
