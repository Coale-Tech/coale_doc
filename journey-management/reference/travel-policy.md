---
title: Travel Policy
order: 230
---

**Travel Policy** is a single (one-record) settings DocType holding the organisation's risk appetite, the risk scoring weights and thresholds, the default check-in frequencies and the risk-intelligence provider. It is created with defaults on installation and read every time a risk assessment is calculated.

## Field reference

### Policy Settings

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Policy Name | `policy_name` | Data | Yes | Shown in list view. |
| Policy Version | `policy_version` | Data | Yes |  |
| Effective Date | `effective_date` | Date | Yes |  |
| Risk Appetite | `risk_appetite` | Select | Yes | Options: Low, Moderate, High. |
| Approved By | `approved_by` | Link | No | Link to User. |
| Policy Document | `policy_document` | Attach | No |  |

### Risk Scoring Configuration

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Destination Risk Weight | `destination_risk_weight` | Float | Yes | Default: `0.6`. |
| Traveler Risk Weight | `traveler_risk_weight` | Float | Yes | Default: `0.4`. |

### Risk Thresholds

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Low Risk Threshold | `low_risk_threshold` | Float | Yes | Default: `20`. |
| Moderate Risk Threshold | `moderate_risk_threshold` | Float | Yes | Default: `40`. |
| Medium Risk Threshold | `medium_risk_threshold` | Float | Yes | Default: `60`. |
| High Risk Threshold | `high_risk_threshold` | Float | Yes | Default: `80`. |

### Check-in Configuration

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Check-in Frequency (Low Risk) | `check_in_frequency_low` | Select | No | Options: Daily, Every 4 Hours, Hourly. |
| Check-in Frequency (High Risk) | `check_in_frequency_high` | Select | No | Options: Daily, Every 4 Hours, Hourly. |

### Integration Settings

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Risk Intelligence Provider | `risk_intelligence_provider` | Select | No | Options: Mock, International SOS. Default: `Mock`. |

## Naming and document type

Single DocType (one record, no naming). Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | Yes | Yes |
| TRM Manager | 0 | Yes | Yes | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Security Officer | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Weights.** `validate_weights`: destination and traveller weights must sum to 1.0 (tolerance 0.01), otherwise `Destination Risk Weight and Traveler Risk Weight must sum to 1.0`.
- **Thresholds.** `validate_thresholds`: all four thresholds are required (`All risk threshold fields are required`) and must ascend (`Risk thresholds must be in ascending order: Low < Moderate < Medium < High`).
- **Defaults on install** (`install.after_install`): 0.6 / 0.4, thresholds 20 / 40 / 60 / 80, provider `Mock`.
- `check_in_frequency_low`, `check_in_frequency_high` and `risk_appetite` are stored but not read by any code path.

## Related pages

- [Reference index](./README.md)
- [Settings](../getting-started/settings.md)
- [Risk scoring algorithm](../developer/risk-scoring.md)
