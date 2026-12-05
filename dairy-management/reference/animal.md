---
title: Animal
order: 190
---

An individual animal identified by a tag, with herd, breed, sex, birth date, origin, lineage and current stage.

**Module:** Herd Management. **Kind:** standard.

![Animal list](../images/herd-management-03-animal-list.png)

![Animal form](../images/herd-management-04-animal-form.png)

## Naming

Named by the value of the `animal_tag` field. Title field: `animal_tag`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Animal Tag** | `animal_tag` | Data | v |  |  | List view. Unique. |
| **Alternate Tag** | `alternate_tag` | Data |  |  |  |  |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Farm Site** | `farm_site` | Link |  |  | -> Farm Site | List view. |
| **Herd** | `herd` | Link |  |  | -> Herd |  |
| **Breed** | `breed` | Link |  |  | -> Breed |  |
| **Sex** | `sex` | Select | v |  | Female, Male |  |
| **Birth Date** | `birth_date` | Date |  |  |  |  |
| **Source Type** | `source_type` | Select |  |  | Born on Farm, Purchased, Transferred, Donated, Other |  |
| **Supplier** | `supplier` | Link |  |  | -> Supplier |  |
| **Mother Animal** | `mother_animal` | Link |  |  | -> Animal |  |
| **Sire Reference** | `sire_reference` | Data |  |  |  |  |
| **Status** | `status` | Select |  | Active | Draft, Active, Dry, Sold, Transferred, Culled, Dead | List view. |
| **Acquisition Value** | `acquisition_value` | Currency |  |  |  |  |
| **Current Stage** | `current_stage` | Select |  |  | Calf, Heifer, Bull, Cow, In Milk, Dry, Quarantine, Other |  |
| **Current Location** | `current_location` | Data |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Farm Supervisor | v | v | v |  |  |  |  |  |  |  |
| Herd Records Officer | v | v | v |  |  |  |  |  |  |  |
| Animal Health Officer | v |  |  |  |  |  |  |  |  |  |
| Milk Collection Clerk | v |  |  |  |  |  |  |  |  |  |
| Quality Lab User | v |  |  |  |  |  |  |  |  |  |
| Settlement Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Compliance Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Farm Site](farm-site.md): via `farm_site`
- [Herd](herd.md): via `herd`
- [Breed](breed.md): via `breed`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`

## Behaviour

- `validate()` upper-cases and trims `animal_tag`, rejects a future birth date, fills `company` and `farm_site` from the herd when empty, and checks that the herd and farm site belong to the company.
- A purchased animal needs a Supplier; an animal cannot be its own mother.

## Validation messages

| Message | When |
|---|---|
| Birth Date cannot be in the future. | Birth date after today |
| Herd {0} belongs to company {1}, not {2}. | Herd company differs |
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Supplier is required when Source Type is Purchased. | Purchased without a supplier |
| Mother Animal cannot be the same record. | Mother is the animal itself |

## Related pages

- [Herd management](../workflows/herd-management.md)
