---
title: Supplier advances
order: 70
---

A [Supplier Advance](../reference/supplier-advance.md) records money or inputs advanced to a supplier and the rule for taking it back from milk earnings. When you create a [Milk Settlement](settlement-engine.md), the engine looks for active advances of the suppliers being settled and adds a **Loan Recovery** deduction for each.

## Prerequisites

- A [Milk Supplier Profile](supplier-and-farmer-setup.md).

## 1. Record the advance

Open `/desk/supplier-advance` and choose **Add Supplier Advance**.

![Supplier Advance list](../images/supplier-advance-01-list.png)

1. Pick the **Supplier Profile** (the supplier is filled), the **Company** and the **Advance Date**.
2. Enter the **Amount** and the **Purpose** (Feeds, Veterinary, AI Services, Transport, General or Other).
3. Choose the **Recovery Type** and enter the **Recovery Amount / Rate**.
4. Save and **Submit**. The status becomes **Active** and the outstanding balance equals the amount.

![New Supplier Advance form](../images/supplier-advance-02-new-form.png)

## 2. Recovery types

| Recovery Type | Recovery Amount / Rate means | Recovery taken per settlement |
|---|---|---|
| Fixed Amount Per Settlement | An amount | That amount |
| Percentage of Gross | A percentage, 100 at most | Percentage of the supplier's remaining gross in the settlement |
| Lump Sum | Not used for the calculation, but must be above 0 | The whole outstanding balance |

In every case the recovery is capped by the advance's outstanding balance and by the supplier's remaining gross (gross less deductions already entered). If the cap is 0 or less, no row is added.

The sample advances and the recoveries they produced in settlement `MST-2026-0001`:

| Advance | Supplier | Amount | Recovery type | Recovered in the settlement |
|---|---|---|---|---|
| `ADV-2026-0001` | Wanjiru Njoroge | 6,000.00 | Fixed, 1,500.00 | 1,500.00 |
| `ADV-2026-0002` | Mwangi Kariuki | 20,000.00 | Percentage of Gross, 10% of 27,574.50 | 2,757.45 |
| `ADV-2026-0003` | Kipchoge Mutai | 3,000.00 | Lump Sum | 3,000.00 |

## 3. Recovery history

When a settlement that includes a recovery is submitted, a row is written to the advance's **Recovery History** with the settlement, its date, the amount recovered and the balance after. Cancelling the settlement removes the row.

![Recovery History table of an advance](../images/supplier-advance-03-recovery-history.png)

## Cancelling an advance

An advance that has recovery rows cannot be cancelled. An advance without recoveries can be cancelled and its status becomes **Cancelled**.

## Common errors

| Message | Fix |
|---|---|
| Advance Amount must be greater than zero. | Enter the amount. |
| Recovery Amount must be greater than zero. | Enter an amount or rate, including for Lump Sum. |
| Recovery percentage cannot exceed 100%. | Use 100 or less. |
| Cannot cancel an advance with existing recoveries. Write it off instead. | The advance already has Recovery History rows. |
