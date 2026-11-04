---
title: K9 Breed
order: 10
---

Breed master: group, typical service years, physical averages and health notes. Seeded from the `k9_breed.json` fixture.

**Module:** K9 Management. **Kind:** tracks changes.

![K9 Breed list view](../images/k9-breed-01-list.png)

![K9 Breed form](../images/k9-breed-02-form.png)

## Naming

By field `breed_name`: the document name is the value of `breed_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Breed Name** | `breed_name` | Data | v |  |  | Unique, list view, list filter. |
| **Breed Group** | `breed_group` | Select |  |  | `Herding`, `Working`, `Sporting`, `Hound`, `Terrier`, `Toy`, `Non-Sporting`, `Mixed` | List view, list filter. |
| **Avg Lifespan (Years)** | `average_lifespan_years` | Int |  | 10 |  |  |
| **Typical Service Years** | `typical_service_years` | Int |  | 8 |  |  |

### Physical Characteristics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Avg Weight Male (kg)** | `average_weight_male_kg` | Float |  |  |  |  |
| **Avg Weight Female (kg)** | `average_weight_female_kg` | Float |  |  |  |  |
| **Avg Height Male (cm)** | `average_height_male_cm` | Float |  |  |  |  |
| **Avg Height Female (cm)** | `average_height_female_cm` | Float |  |  |  |  |

### Health Considerations

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Common Health Issues** | `common_health_issues` | Small Text |  |  |  |  |
| **Recommended Health Tests** | `recommended_tests` | Small Text |  |  |  |  |

### Working Characteristics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Suitable Specializations** | `suitable_specializations` | Table |  |  | -> K9 Specialization Item | Read-only. |
| **Notes** | `breed_notes` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Veterinarian | v |  |  |  |  |  |  | v | v | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v | v |

## Linked DocTypes

- [K9 Specialization Item](k9-specialization-item.md): via `suitable_specializations (table)`

## Behaviour

- Named by `breed_name`. The controller is empty (the `average_*` fields are informational).

## Related pages

- [K9 Profile](k9-profile.md)
- [Reference index](README.md)
