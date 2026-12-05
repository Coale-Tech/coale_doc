---
title: Dairy Settings
order: 20
---

Dairy Settings is a single record (`/desk/dairy-settings`) that holds the defaults every other DocType reads: the raw milk item, whether collections post stock, the withholding tax rate and the cooling alert limits. Open it once after installation and review it whenever the buying policy changes. The field-by-field table is in the [reference page](../reference/dairy-settings.md); this page explains what each group does.

![Dairy Settings form](../images/system-settings-01-form.png)

## Fields that drive processing

| Field | Used by | Effect |
|---|---|---|
| **Company** | The settings record | The company these defaults apply to. |
| **Default Raw Milk Item** | [Milk Collection](../reference/milk-collection.md), [Milk Settlement](../reference/milk-settlement.md) | Item received into stock on collection submit; item on buyer-initiated Purchase Invoices. Required. |
| **Default UOM** (`Litre`) | Milk Collection | Unit on the Stock Entry row. |
| **Auto Create Stock Entry on Collection Submit** (on) | Milk Collection | When on, submit creates a Material Receipt for the accepted litres. When off, no stock is posted. |
| **Withholding Tax Rate (%)** (2 in the sample) | Milk Settlement | Percentage of each supplier's gross applied as withholding tax, unless the supplier profile is tax exempt. 0 applies none. |
| **Temperature Alert Threshold (°C)** (8) | Hourly cooling check | Limit above which a cooling record in status Cooling raises an alert. |
| **Alert After Minutes Above Threshold** (30) | Hourly cooling check | How long the record must have been unchanged before the alert is raised. |

## Fields stored for reference

These fields are saved with the settings and can be used in your own print formats and scripts. No built-in process reads them.

| Group | Fields |
|---|---|
| Dairy board registration | **KDB Registration No**, **KDB Licence Expiry** |
| Tax accounts | **Withholding Tax Account**, **Tax Withholding Category** |
| Payment accounts | **Mobile Money Provider**, **Mobile Money Payment Account**, **Default Supplier Payment Account** |
| SMS | **Enable SMS Notifications**, **Collection SMS Template**, **Settlement SMS Template**, **Payment SMS Template** |
| eTIMS | **Enable eTIMS Integration**, **eTIMS Branch ID**, **eTIMS API URL**, **eTIMS API Key**, **eTIMS Device Serial** |

The Collection SMS Template defaults to a text with the placeholders `{supplier_name}`, `{qty}`, `{date}`, `{shift}`, `{grade}`, `{rate}` and `{amount}`.

## Steps

1. Open **Dairy Settings**.
2. Pick the **Company** and the **Default Raw Milk Item** (a stock item in the unit you buy, for example litres).
3. Leave **Auto Create Stock Entry on Collection Submit** on if raw milk is to appear in your warehouse.
4. Enter the **Withholding Tax Rate (%)** that applies to your supplier payments.
5. Adjust the temperature threshold and minutes if your cooling policy differs from 8 °C and 30 minutes.
6. Save.

Changes apply to the next document you save or submit; existing settlements are recalculated when they are next saved as drafts.
