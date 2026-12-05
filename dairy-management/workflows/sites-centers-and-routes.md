---
title: Sites, centers and routes
order: 20
---

A [Farm Site](../reference/farm-site.md) is a physical location. A [Collection Center](../reference/collection-center.md) is where milk is received and stocked. A [Milk Route](../reference/milk-route.md) is a collection round that belongs to a center. Suppliers, collections and settlements all use these as filters.

## Prerequisites

- A company, and a warehouse for raw milk (`Limuru Raw Milk - C` in the sample).

## 1. Farm site (optional)

Open `/desk/farm-site`. Enter **Site Name**, **Site Code** (stored upper-case), **Company**, and optionally territory, default warehouse, default cost center, manager and coordinates.

![Farm Site form](../images/farm-site-01-form.png)

![Farm Site list](../images/farm-site-02-list.png)

## 2. Collection center

Open `/desk/collection-center`. Enter **Center Name**, **Center Code**, **Company**, optionally the **Farm Site** and **Route Region**, and, importantly, the **Default Raw Milk Warehouse**. A collection cannot post stock without it.

![Collection Center form](../images/collection-center-01-form.png)

![Collection Center list](../images/collection-center-02-list.png)

## 3. Routes

Open `/desk/milk-route`. Enter **Route Name**, **Route Code**, **Company** and the **Collection Center** (required). Add the vehicle, driver, field officer and schedule days if you want them on the record.

![Milk Route form](../images/milk-route-01-form.png)

![Milk Route list](../images/milk-route-02-list.png)

Assign each supplier to a route on its [profile](supplier-and-farmer-setup.md). A collection with a route accepts only suppliers whose profile has no route or the same route.

## What the system checks

The three records check that linked sites, warehouses, permits and centers belong to the same company. Codes are trimmed and upper-cased on save.

## Common errors

| Message | Fix |
|---|---|
| Farm Site {0} belongs to company {1}, not {2}. | Use a site of the same company. |
| Warehouse {0} belongs to company {1}, not {2}. | Use a warehouse of the same company. |
| Collection Center {0} does not have a Default Raw Milk Warehouse configured. (on collection submit) | Set the warehouse on the center. |
| Latitude must be between -90 and 90 degrees. | Correct the coordinate. |
