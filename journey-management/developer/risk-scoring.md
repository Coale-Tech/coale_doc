---
title: Risk Scoring Algorithm
order: 30
---

Journey Management turns a [Journey Plan](../reference/journey-plan.md) into one number between 0 and 100 and a five-level rating. The arithmetic lives in `utils/risk_scoring.py` and `DestinationRiskProfile.get_average_risk_score`; the orchestration lives in `JourneyPlan._create_risk_assessment` (`journey_plan.py`). This page states the algorithm exactly, then works one example through with real sandbox records.

For the business view (who reviews a High rating, what happens next) see [Risk-scored journey plan](../workflows/risk-scored-journey-plan.md).

## When scoring runs

Scoring runs once, in `JourneyPlan.on_submit`. It creates a [Risk Assessment](../reference/risk-assessment.md), submits it, and writes `risk_assessment` and `overall_risk_rating` back to the Journey Plan with `db_set`. There is no re-scoring: changing a Destination Risk Profile, a Traveler Profile or the Travel Policy later does not change an existing Risk Assessment. To re-score a journey, cancel and amend it. (The daily provider sync updates profiles, not assessments.)

## Inputs

| Input | Source | Used for |
|---|---|---|
| `destination_risk_weight`, `traveler_risk_weight` | [Travel Policy](../reference/travel-policy.md) (single) | Weights of the two components. Default 0.6 and 0.4 |
| `low_risk_threshold`, `moderate_risk_threshold`, `medium_risk_threshold`, `high_risk_threshold` | Travel Policy | Rating boundaries. Default 20, 40, 60, 80 |
| Six sub-scores of every [Destination Risk Profile](../reference/destination-risk-profile.md) linked from a row of `destinations` | `political_stability_score`, `security_threat_score`, `crime_level_score`, `health_risk_score`, `natural_disaster_risk_score`, `infrastructure_quality_score` (integers 1-10; a value outside 1-10 is rejected on save, `0` or empty means "no data") | Destination score |
| `threat_profile` and `risk_score_modifier` of every [Traveler Profile](../reference/traveler-profile.md) linked from a row of `client_travelers` | Standard, Elevated, High-Profile, VIP; modifier is a Float (default 0) | Traveller score |

If the Travel Policy cannot be read, or a weight or threshold is `0`/empty, the code falls back to the defaults (`value or default`). A weight of exactly `0` is therefore treated as the default, not as zero.

## Step 1: destination score (0-100)

For each destination row that has a `destination_risk_profile`, the controller calls `profile.get_average_risk_score()` and multiplies by 10:

$$d_i = 10 \times \frac{1}{n}\Big(P + S + C + H + N + (11 - I)\Big)$$

where $P$ political stability, $S$ security threat, $C$ crime level, $H$ health risk, $N$ natural disaster, $I$ infrastructure quality. Rules from the code:

- All six fields are "higher is more dangerous" except infrastructure, which is inverted with `11 - I` (10 = best infrastructure becomes 1 danger point, 1 becomes 10).
- A sub-score that is `0` or empty is skipped, and $n$ is the number of sub-scores that were present. An empty profile returns 0.
- The journey's destination score is the plain average of the $d_i$ of all destinations that have a linked profile. Destination rows without a profile are ignored. If no row has a linked profile, the destination score is **50.0**. A profile that raises while loading is silently skipped (`except Exception: pass`).

`utils/risk_scoring.calculate_destination_risk_score(scores_dict)` implements the same formula on a dictionary. `on_submit` imports it but does not call it; the result is identical (verified below: 46.666666666666664 from the helper, 46.66666666666667 from the document method).

## Step 2: traveller score

`calculate_traveler_risk_score(threat_profile, risk_modifier)` returns the base value plus the modifier:

| Threat profile | Base |
|---|---|
| Standard | 10 |
| Elevated | 30 |
| High-Profile | 50 |
| VIP | 70 |
| anything else | 10 |

The journey's traveller score is the **maximum** across the travellers that have a linked profile, not the average: one VIP raises the whole journey. If no traveller has a profile the traveller score is **10.0**. The modifier is added without clamping, so the traveller score can exceed 100 and a negative modifier can pull it below the base. The `Traveler Profile` field `threat_profile` defaults to `Standard`.

## Step 3: overall score

```python
overall = destination_score * destination_weight + traveler_score * traveler_weight
```

The score is not clamped to 100. With the default weights a traveller score above 100 or a modifier above the range can push a journey over 100; nothing in the code prevents it.

## Step 4: rating

`get_risk_rating(score, thresholds)` compares strictly with `<` against the thresholds in order:

| Condition | Rating |
|---|---|
| `score < low` (20) | Low |
| `score < moderate` (40) | Moderate |
| `score < medium` (60) | Medium |
| `score < high` (80) | High |
| otherwise | Extreme |

Boundaries belong to the higher band. Verified helper results with the default thresholds: 19.99 Low, 20 Moderate, 39.99 Moderate, 40 Medium, 59.99 Medium, 60 High, 79.99 High, 80 Extreme. Risk Assessment gets `risk_treatment_required = 1` for High and Extreme, 0 otherwise. The Travel Policy controller validates the thresholds on save: all four are required (`All risk threshold fields are required`) and they must ascend (`Risk thresholds must be in ascending order: Low < Moderate < Medium < High`), so a saved policy cannot produce inconsistent bands.

A second code path exists: `RiskAssessment.validate` calls `set_overall_rating`, which sets the rating from `overall_risk_score` with the same thresholds, but only when the rating is empty. When created by `on_submit` the rating is already supplied, so this path matters only when someone creates a Risk Assessment by hand.

## Worked example from sandbox data

Settings in force on the sandbox (read from the Travel Policy single): destination weight 0.6, traveller weight 0.4, thresholds 20/40/60/80, provider Mock.

### Journey JG-JP-2026-00021 (Kisumu, two travellers)

One destination row linked to the Destination Risk Profile `Kenya-Kisumu`:

| Sub-score | Value | Counted as |
|---|---|---|
| Political stability | 4 | 4 |
| Security threat | 4 | 4 |
| Crime level | 5 | 5 |
| Health risk | 5 | 5 |
| Natural disaster | 4 | 4 |
| Infrastructure quality | 5 | 11 - 5 = 6 |

Average = (4 + 4 + 5 + 5 + 4 + 6) / 6 = 28 / 6 = 4.6667, destination score = **46.67**.

Two travellers:

| Traveler Profile | Threat profile | Modifier | Score |
|---|---|---|---|
| Otieno Odhiambo | Elevated (30) | 5 | 35 |
| Wanjiru Mwangi | Standard (10) | 0 | 10 |

Traveller score = max(35, 10) = **35**.

Overall = 46.6667 x 0.6 + 35 x 0.4 = 28.0 + 14.0 = **42.0**, which is `>= 40` and `< 60`: **Medium**.

The submitted Risk Assessment `JG-RA-2026-00034` stored exactly these values (`destination_risk_score` 46.666666667, `traveler_risk_score` 35.0, `overall_risk_score` 42.0, rating Medium, `risk_treatment_required` 0), and the Journey Plan shows `overall_risk_rating = Medium`. Running the helpers from `risk_scoring.py` on the same inputs printed `OVERALL 42.0 Medium`.

### Other journeys, computed the same way

| Journey | Destination profile (score) | Highest traveller | Overall | Rating | Source |
|---|---|---|---|---|---|
| JG-JP-2026-00017 | Kenya-Kisumu (46.67) | Standard 10 | 32.0 | Moderate | stored Risk Assessment `JG-RA-2026-00031` |
| JG-JP-2026-00018 | Somalia-Mogadishu (83.33; sub-scores 9, 10, 8, 8, 6, infra 2 -> 9) | VIP 70 | 78.0 | High (`risk_treatment_required` = 1) | stored `JG-RA-2026-00032`; helper call printed `MOG 83.33333333333334 78.0 High` |
| JG-JP-2026-00019 | Tanzania-Arusha (36.67) | Elevated + 5 = 35 | 36.0 | Moderate | stored `JG-RA-2026-00033` |
| JG-JP-2026-00020 (draft, not submitted) | Uganda-Kampala (55.0) | High-Profile + 10 = 60 | 57.0 | Medium | calculated with the helpers only; no assessment exists yet |

For the Mogadishu journey 83.33 x 0.6 = 50.0 and 70 x 0.4 = 28.0, giving 78.0: two points under the Extreme threshold. Raising the traveller modifier by 5 would make it 80.0 and the rating Extreme.

## Where the rating is consumed

| Consumer | Uses |
|---|---|
| [Journey Risk Summary](../reports/journey-risk-summary.md), Compliance Dashboard `high_risk_journeys` and `risk_distribution`, Number Card **High Risk Journeys** | `Journey Plan.overall_risk_rating` |
| TRM Command Center | `overall_risk_rating` badge per active journey |
| Approvals | The Journey Approval workflow (if imported) is the intended gate; see [Risk-tiered approval](../workflows/risk-tiered-approval.md) |

The Travel Policy fields `check_in_frequency_low`, `check_in_frequency_high` and `risk_appetite` are not read by any code in the app (grep of `journey_management` finds no use outside the DocType JSON), so changing them does not alter scoring or check-in behaviour. The same is true of the Alert Configuration fields `applies_to_risk_rating`, `custom_condition`, `escalate_to_role` and `escalation_minutes` in the scoring and tracking code (apart from the failing `_get_grace_period_minutes` query, see [Check-ins and geofence tracking](./check-ins-and-geofences.md#overdue-check-ins)).

## Reproducing the numbers

From the bench root, read-only:

```python
from journey_management.utils.risk_scoring import (
    calculate_traveler_risk_score, calculate_overall_risk_score, get_risk_rating)

d = frappe.get_doc("Destination Risk Profile", "Kenya-Kisumu")
dest = d.get_average_risk_score() * 10                    # 46.666...
trav = calculate_traveler_risk_score("Elevated", 5.0)     # 35.0
overall = calculate_overall_risk_score(dest, trav, 0.6, 0.4)   # 42.0
get_risk_rating(overall, {"low": 20, "moderate": 40, "medium": 60, "high": 80})  # 'Medium'
```

## Changing the algorithm

Keep the pure functions in `utils/risk_scoring.py` and change `_create_risk_assessment` only to call them. Unit tests for the pure functions are in `utils/test_risk_scoring.py` (see [Testing](./testing.md)). A new input (for example a transport mode factor) needs a new parameter to `calculate_overall_risk_score`, a new field on Risk Assessment to store it, and an update to the worked example above.
