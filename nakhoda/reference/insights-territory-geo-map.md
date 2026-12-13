---
title: Insights Territory Geo Map
order: 220
---

An **Insights Territory Geo Map** row tells the customer dashboard's map which map region a territory belongs to, overriding the automatic match. It is a child table: you edit the rows in the **Territory Mapping** section of [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md), never as separate records. The DocType came from the earlier Coale Insights fork, where it was a child of the fork's `Insights Settings`; its name and fields are kept so existing mappings survive the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Territory Name | `territory_name` | Data | Yes | The ERPNext Territory name as it appears in your data. Matching ignores case and surrounding spaces. Shown in the grid. |
| Geo Code | `geo_code` | Data | Yes | The map region to use. The field help says "ISO country code (e.g., IND) or India state name". Shown in the grid. |

> **Unverified:** whether an ISO code such as `IND` paints a region. The mapper returns the stored text unchanged as the map feature name, and its own comment says the value is "a map feature NAME, not an ISO code". Enter the name the map uses (for example `Gujarat`, or the country name as the world map spells it) and check the result on the Customer dashboard map.

## Naming and type

- DocType: `Insights Territory Geo Map`, module Nakhoda, child table (`istable`).
- Parent: `Nakhoda Intelligence Settings`, field `territory_geo_mapping` (label **Territory Geo Mapping**, help "Override automatic territory-to-GeoJSON mapping").
- Naming: standard child-row hash name.
- Linked DocTypes: none. `territory_name` is text, not a link to the ERPNext Territory DocType, so a misspelt name is accepted and simply never matches.

## Permissions

A child table has no permission rows. Access follows the parent, so only users who can edit [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md) can change the mapping. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller class `InsightsTerritoryGeoMap` has no methods: no validation and no events. The DocType JSON also has no `field_order`, so the grid shows the two fields in declaration order.

**How the rows are used** (`nakhoda/intelligence/territory_geo_mapper.py`). `get_custom_mapping` reads the rows from the settings single into a lookup of lower-cased, stripped territory name to stripped geo code; rows with an empty name or code are skipped, and later rows with the same name replace earlier ones. For each territory the mapper tries, in order:

1. Your custom rows. A hit whose code is one of the built-in India state names is treated as a state; any other code is treated as a country.
2. The built-in India state name table.
3. ERPNext's Country list.

A territory that matches none of these on its own name is then tried through its ancestors in the Territory tree (up to 8 levels), and otherwise appears as unmapped in the dashboard's unmapped list.

## Who creates the records

- You, in the **Territory Mapping** table of the settings.
- The migration patch `nakhoda.patches.v1_1.copy_insights_settings`, which also runs from `after_install`. On a site converted from the fork it moves existing rows to the new settings single, only when the new single has no rows yet; it never overwrites rows you already entered.

## Related pages

- [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md)
- [Reference overview](README.md)
