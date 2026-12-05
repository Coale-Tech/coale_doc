---
title: Milk Quality Parameter
order: 80
---

A catalogue entry for a laboratory test (butterfat, SNF, acidity, alcohol stability, antibiotic residue) with unit, category, test method and the KEBS minimum and maximum acceptable values.

**Module:** Collection and Quality. **Kind:** standard.

![Milk Quality Parameter list](../images/milk-quality-parameter-01-list.png)

![Milk Quality Parameter form](../images/milk-quality-parameter-02-form.png)

## Naming

Named by the value of the `parameter_name` field. Title field: `parameter_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Parameter Name** | `parameter_name` | Data | v |  |  | List view. Unique. |
| **Unit of Measure** | `unit` | Data |  |  |  | List view. |
| **Category** | `category` | Select | v |  | Compositional, Hygienic, Adulteration, Antibiotic | List view. |
| **Test Method** | `test_method` | Data |  |  |  |  |
| **KEBS Minimum** | `kebs_min` | Float |  |  |  |  |
| **KEBS Maximum** | `kebs_max` | Float |  |  |  |  |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Quality Lab User | v | v | v |  |  |  |  |  |  |  |
| Dairy Operations Manager | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- None.

## Behaviour

- The parameters are the rows you pick in the Tests table of a [Milk Lab Sample](milk-lab-sample.md); the sample takes the acceptable range from the parameter.
- The parameter list is separate from the `Parameter` choices of a pricing plan (Butterfat, SNF, Temperature, Acidity, Lactometer, Alcohol Test, Clot on Boiling), which are fixed options.

## Related pages

- [Laboratory samples](../workflows/lab-samples.md)
