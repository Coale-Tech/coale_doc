---
title: Tank Calibration Chart
order: 120
---

A Tank Calibration Chart turns a dip-stick reading into litres for one fuel tank, either from the tank's dimensions or from a table of measured points.

![Formula-based chart for a vertical cylindrical tank with its dimensions and capacity](../images/tank-calibration-chart-01-form-formula.png)

- DocType: `Tank Calibration Chart` (module Fleet Management), standard.
- Naming: `field:chart_name`.
- Track changes: yes.
- Linked DocTypes: Warehouse, [Tank Calibration Point](tank-calibration-chart.md).

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Chart Name | `chart_name` | Data | Yes | Name of the chart. Unique. Shown in list view. |
| Tank (Warehouse) | `warehouse` | Link | Yes | Fuel storage tank the chart belongs to. Links to Warehouse. Shown in list view. |
| Status | `status` | Select |  | Only an Active chart is used. When several are Active for a tank, the one with the latest Effective From wins. Options: `Active`, `Inactive`, `Expired`. Default `Active`. Shown in list view. |
| Effective From | `effective_from` | Date | Yes | Date from which the chart applies. Default `Today`. |
| **Tank Details** | | Section | | |
| Tank Type | `tank_type` | Select | Yes | Shape of the tank: Cylindrical Horizontal, Cylindrical Vertical or Rectangular. Options: `Cylindrical Horizontal`, `Cylindrical Vertical`, `Rectangular`. Shown in list view. |
| Calibration Method | `calibration_method` | Select | Yes | Formula-Based computes volume from the dimensions. Measured interpolates between the calibration points. Options: `Formula-Based`, `Measured`. Default `Formula-Based`. |
| Measurement Unit | `measurement_unit` | Select | Yes | Unit of dip readings and dimensions: cm or mm. Options: `cm`, `mm`. Default `cm`. |
| **Tank Dimensions** | | Section | | |
| Tank Diameter | `tank_diameter` | Float |  | Internal diameter. Required for cylindrical tanks. Shown when `eval:['Cylindrical Horizontal', 'Cylindrical Vertical'].includes(doc.tank_type)`. Required when `eval:doc.calibration_method=='Formula-Based' && ['Cylindrical Horizontal', 'Cylindrical Vertical'].includes(doc.tank_type)`. |
| Tank Length | `tank_length` | Float |  | Internal length. Required for horizontal cylindrical tanks. Shown when `eval:['Cylindrical Horizontal', 'Rectangular'].includes(doc.tank_type)`. Required when `eval:doc.calibration_method=='Formula-Based' && ['Cylindrical Horizontal', 'Rectangular'].includes(doc.tank_type)`. |
| Tank Width | `tank_width` | Float |  | Internal width. Required for rectangular tanks. Shown when `eval:doc.tank_type=='Rectangular'`. Required when `eval:doc.calibration_method=='Formula-Based' && doc.tank_type=='Rectangular'`. |
| Tank Height | `tank_height` | Float |  | Internal height. Required for vertical cylindrical and rectangular tanks. Shown when `eval:['Cylindrical Vertical', 'Rectangular'].includes(doc.tank_type)`. Required when `eval:doc.calibration_method=='Formula-Based' && ['Cylindrical Vertical', 'Rectangular'].includes(doc.tank_type)`. |
| Total Capacity (Liters) | `total_capacity_liters` | Float |  | Capacity in litres. For Formula-Based charts it is calculated from the dimensions; for Measured charts it is the largest point volume. Read-only. |
| **Calibration Points** | | Section | | |
| Calibration Points | `calibration_points` | Table |  | Dip and volume pairs for Measured charts. At least 2 are required. Child table of [Tank Calibration Point](tank-calibration-chart.md). Shown when `eval:doc.calibration_method=='Measured'`. |
| **Calibration Information** | | Section | | |
| Calibration Date | `calibration_date` | Date |  | Date the tank was calibrated. |
| Calibrated By | `calibrated_by` | Data |  | Who calibrated the tank. |
| Calibration Certificate | `calibration_certificate` | Attach |  | Attach the calibration certificate. |
| Notes | `notes` | Small Text |  | Free text. |

### Child table: Tank Calibration Point

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Dip Reading | `dip_reading` | Float | Yes | Dip reading measured from the bottom of the tank, in the chart's unit. Shown in list view. |
| Volume (Liters) | `volume_liters` | Float | Yes | Litres in the tank at that dip reading. Must increase as the dip reading increases. Shown in list view. |

![Measured chart with its dip and volume points](../images/tank-calibration-chart-02-form-measured.png)

## How volume is calculated

| Method and tank type | Calculation |
|---|---|
| Formula-Based, Cylindrical Horizontal | Area of the circular segment filled to the dip, multiplied by the tank length |
| Formula-Based, Cylindrical Vertical | Linear in the dip: base area multiplied by the dip |
| Formula-Based, Rectangular | Linear in the dip: length times width times the dip |
| Measured | Linear interpolation between the two nearest points; below the first point or above the last it is clamped to the end values |

Dimensions in mm are converted to cm first. The result in cm³ is divided by 1000 to give litres. **Total Capacity (L)** is the formula volume of a full tank, or the largest point volume for a Measured chart.

## What happens when you save

- Cylindrical tanks need a diameter: `Tank Diameter is required for cylindrical tanks`.
- Horizontal cylinders need a length: `Tank Length is required for horizontal cylindrical tanks`.
- Vertical cylinders need a height: `Tank Height is required for vertical cylindrical tanks`.
- Rectangular tanks need all three: `Length, Width, and Height are required for rectangular tanks`.
- A Measured chart needs at least two points: `At least 2 calibration points are required for measured calibration`.
- Dip readings must be unique: `Duplicate dip readings are not allowed`.
- Volume must rise with the dip: `Volume must increase with dip reading. Check point at 20`.

![Validation message for a measured chart with one point](../images/fuel-pumps-and-tank-calibration-06-chart-validation.png)

## Which chart is used

A reconciliation uses the Active chart of the tank with the latest **Effective From**. Without one, `No active calibration chart found for warehouse {0}. Please create one first.` stops the reconciliation. Set an old chart to Inactive or Expired when you replace it.

## Test Dip Calculation

On a saved, Active chart choose **Test Dip Calculation**, enter a dip reading and choose **Calculate**. A message shows the volume in litres. See [Fuel pumps and tank calibration](../workflows/fuel-pumps-and-tank-calibration.md).

The form header also shows a blue indicator with the total capacity.

![Tank Calibration Chart list](../images/tank-calibration-chart-03-list.png)

## Server methods

`get_active_chart_for_warehouse` returns the chart of a tank and `calculate_volume_from_dip` returns litres for a dip. The reconciliation form calls the second as soon as you enter the closing dip.

## See also

- [Daily Fuel Reconciliation](daily-fuel-reconciliation.md)
- [Fuel Pump](fuel-pump.md)
- [Fuel pumps and tank calibration](../workflows/fuel-pumps-and-tank-calibration.md)
