---
title: Cooling and processing
order: 100
---

Two records follow the milk after collection. A [Cooling Record](../reference/cooling-record.md) logs a tank's temperature readings until it reaches the target. A [Milk Processing Record](../reference/milk-processing-record.md) records a processing batch such as pasteurization and posts the stock movement from raw milk to the finished product.

## Prerequisites

- A [Collection Center](sites-centers-and-routes.md) for cooling records.
- Raw milk and output items, and an input and an output warehouse, for processing records.

## Cooling a tank

Open `/desk/cooling-record` and choose **Add Cooling Record**.

![Cooling Record list](../images/cooling-record-02-list.png)

1. Choose the **Collection Center**, the **Date**, the **Tank ID**, the **Milk Quantity (Litres)** and the **Reception Temperature (°C)**.
2. Enter the **Target Temperature (°C)**.
3. Add a row to **Temperature Readings** for each measurement: **Reading Time**, **Temperature (°C)** and, optionally, who recorded it.
4. Save after each new reading.

On each save the form sets **Latest Temperature (°C)** to the reading with the latest time. When it is at or below the target and the status is **Cooling**, the status becomes **At Target** and **Time to Target Temperature** is set to the time from the first reading to the first reading at or below the target. The statuses Dispatch Ready and Dispatched are set by you.

![Cooling Record form](../images/cooling-record-01-form.png)

Sample `COOL-2026-0001` (tank `TANK-A`): four readings, status **At Target**.

### Temperature alerts

An hourly job creates a ToDo for every user with the Dairy Operations Manager role when a record still in status **Cooling** has a latest temperature above the **Temperature Alert Threshold** in [Dairy Settings](../getting-started/system-settings.md) and has not been saved for the configured number of minutes. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Processing a batch

Open `/desk/milk-processing-record` and choose **Add Milk Processing Record**.

![Milk Processing Record list](../images/milk-processing-record-02-list.png)

1. Choose the **Company**, **Processing Date** and **Process Type** (Pasteurization, UHT, Fermentation, Separation or Other). Enter a **Batch No** if you track one.
2. Enter the input: **Input Item (Raw Milk)**, **Input Quantity (Litres)** and **Input Warehouse**.
3. Enter the output: **Output Item**, **Output Quantity** and **Output Warehouse**.
4. Add the measured values to **Processing Parameters** if you keep them.
5. Save. **Loss Quantity** and **Loss %** are calculated.
6. **Submit**.

On submit, a Manufacture Stock Entry is created and submitted: the input quantity leaves the input warehouse and the output quantity (marked as the finished item) enters the output warehouse. It is linked in **Stock Entry** and the status becomes **Completed**. If no output item or quantity is set, nothing is posted.

![Submitted Milk Processing Record](../images/milk-processing-record-01-form.png)

Sample `MPR-2026-0002`: Pasteurization, 1,000 litres in, 985 out, loss 15 litres (1.5%), status Completed with Stock Entry `MAT-STE-2026-00018`.

**Cancel** cancels the Stock Entry and sets the status to **Cancelled**.

## Verify

- Cooling: **Latest Temperature** equals the last reading by time; the status is **At Target** once at or below the target.
- Processing: the linked Stock Entry shows both rows, and **Loss %** = (input - output) / input x 100.

## Troubleshooting

| Symptom | Cause |
|---|---|
| Submitting a processing record fails with a stock or account message | The Stock Entry could not post, for example because a warehouse has no inventory account or the input warehouse lacks stock. Fix the item or warehouse set-up in ERPNext and submit again. |
| The cooling status stays Cooling | The latest reading is above the target, or no reading has been saved with a lower value. |
