---
title: Reference
order: 40
---

This section contains one page per DocType introduced by Coale POS, plus a page documenting the custom fields that the app adds to existing ERPNext DocTypes.

## Configuration DocTypes

- [Coale POS Settings](./coale-pos-settings.md) — site-wide settings single document: offline mode, receipt layout, security, pricing, eTIMS, AI
- [POS Store](./pos-store.md) — physical retail location grouping one or more POS Profiles
- [POS Section](./pos-section.md) — named area within a store (front counter, restaurant, drive-through)
- [POS Role Permission](./pos-role-permission.md) — fine-grained cashier-UI permission flags per Frappe role
- [POS Secret Key](./pos-secret-key.md) — PIN credential for identifying cashiers on shared terminals
- [Territory Price Lists](./territory-price-lists.md) — child table on Territory that maps territories to price lists

## Audit and logging DocTypes

- [POS Auth Log](./pos-auth-log.md) — record of every PIN authentication attempt

## Promotions and payments DocTypes

- [Coale POS Offer](./coale-pos-offer.md) — promotion rules (discount %, fixed amount, free item, loyalty points)
- [Gift Card](./gift-card.md) — issued gift card with balance tracking
- [Gift Card Transaction](./gift-card-transaction.md) — audit child table for gift card top-ups and redemptions
- [Store Credit](./store-credit.md) — per-customer store credit balance

## Pricing DocTypes

- [Global Item Pricing](./global-item-pricing.md) — cost-based price calculation sheet with minimum, retail and maximum price tiers

## Inventory and devices

- [Stock Alert](./stock-alert.md) — threshold-based low-stock notification per item/warehouse
- [Offline Sync Log](./offline-sync-log.md) — record of each offline sync batch
- [IoT Device](./iot-device.md) — registration of barcode scanners, customer displays and payment terminals

## Custom fields on ERPNext DocTypes

- [Custom fields on stock DocTypes](./custom-fields-on-stock-doctypes.md) — fields added to Item, POS Profile, Sales Invoice, POS Opening Entry, POS Closing Entry, POS Secret Key, Item Price, Territory, and POS Invoice

## eTIMS integration fields

- [eTIMS fields](./etims-fields.md) — the eTIMS-related flags on POS Profile and Sales Invoice that connect Coale POS to the Kenya eTIMS Compliance app
