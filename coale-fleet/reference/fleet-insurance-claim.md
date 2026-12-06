---
title: Fleet Insurance Claim
order: 310
---

A Fleet Insurance Claim tracks an insurance claim for an accident from filing to settlement: the amount claimed, the insurer's assessment, the settlement and the excess. Settled claims update the vehicle's accident cost.

![Settled Fleet Insurance Claim with settlement details and unrecovered cost](../images/fleet-insurance-claim-01-form.png)

- DocType: `Fleet Insurance Claim` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: [Fleet Accident Report](fleet-accident-report.md), [Fleet Damage Assessment](fleet-damage-assessment.md), Vehicle, Company, [Claim Document](fleet-insurance-claim.md), Journal Entry.

## Status and sections

Status is Draft, Filed, Under Review, Assessed, Settled or Rejected. The settlement details (assessed amount, settlement amount, date, reference and excess) appear once the status is Assessed, Settled or Rejected.

1. Create the claim from the [Fleet Damage Assessment](fleet-damage-assessment.md), or by hand.
2. Enter the insurer's details, the claim number and the filing date, then set the status to Filed.
3. Record follow-ups in **Last Follow-up**, **Next Follow-up** and the notes.
4. When the insurer responds, enter the assessed amount and settlement, and set Assessed, Settled or Rejected.
5. Attach the supporting files in **Claim Documents** (Police Report, Photos, Repair Quote, Assessment, Settlement Letter or Other).
6. Submit.

## Calculations

- A settlement that is more than 110 percent of the claim shows `Settlement amount exceeds claim amount by more than 10%`. The claim still saves.
- Submitting a Settled claim with a settlement amount adds the **unrecovered cost** to the vehicle's total accident cost. Unrecovered cost is the claim amount minus the settlement plus the excess, never below zero.
- On a Settled claim the form shows the indicator `Unrecovered Cost: {amount}` when that figure is above zero.

The **Journal Entry** field is read-only and the app does not post an entry for a claim.

![Fleet Insurance Claim list](../images/fleet-insurance-claim-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select |  | Series used to name the claim. Options: `CLM-.YYYY.-.####`. Default `CLM-.YYYY.-.####`. Hidden. |
| Accident Report | `accident_report` | Link | Yes | Accident claimed for. Links to [Fleet Accident Report](fleet-accident-report.md). |
| Damage Assessment | `damage_assessment` | Link | Yes | Assessment supporting the claim. Links to [Fleet Damage Assessment](fleet-damage-assessment.md). |
| Vehicle | `vehicle` | Link |  | Vehicle, from the accident. Links to Vehicle. Read-only. Fetched from `accident_report.vehicle`. Shown in list view. |
| Status | `status` | Select | Yes | Draft, Filed, Under Review, Assessed, Settled or Rejected. Options: `Draft`, `Filed`, `Under Review`, `Assessed`, `Settled`, `Rejected`. Default `Draft`. Shown in list view. |
| Company | `company` | Link | Yes | Company. Links to Company. Default `{frappe.defaults.get_user_default('Company')}`. |
| **Insurance Details** | | Section | | |
| Insurance Company | `insurance_company` | Data |  | Insurer. Filled from the vehicle when the claim is created from the assessment. |
| Policy Number | `policy_number` | Data |  | Policy number, filled from the vehicle. |
| Claim Number (from Insurer) | `claim_number` | Data |  | Insurer claim number. |
| Claim Filed Date | `claim_filed_date` | Date |  | Date the claim was filed. |
| Claim Amount | `claim_amount` | Currency |  | Amount claimed. Starts as the assessment total. Shown in list view. |
| **Follow-up Tracking** | | Section | | |
| Insurer Contact | `insurer_contact` | Data |  | Contact at the insurer. |
| Insurer Reference | `insurer_reference` | Data |  | Insurer reference. |
| Last Follow Up | `last_follow_up` | Date |  | Date of the last follow-up. |
| Next Follow Up | `next_follow_up` | Date |  | Date of the next follow-up. |
| Follow Up Notes | `follow_up_notes` | Text Editor |  | Notes. |
| **Settlement** | | Section | | |
| Assessed Amount | `assessed_amount` | Currency |  | Amount the insurer assessed. |
| Settlement Amount | `settlement_amount` | Currency |  | Amount paid. More than 110% of the claim shows a message. |
| Settlement Date | `settlement_date` | Date |  | Date paid. |
| Settlement Reference | `settlement_reference` | Data |  | Payment reference. |
| Excess / Deductible | `excess_amount` | Currency |  | Excess the owner bears. |
| **Supporting Documents** | | Section | | |
| Claim Documents | `claim_documents` | Table |  | Supporting documents. Child table of [Claim Document](fleet-insurance-claim.md). |
| **Financial** | | Section | | |
| Journal Entry | `journal_entry` | Link |  | Journal Entry for the settlement, if one is linked. Links to Journal Entry. Read-only. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Fleet Insurance Claim](fleet-insurance-claim.md). Read-only. |

### Claim documents

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Type | `document_type` | Select |  | Kind of document. Options: `Police Report`, `Photos`, `Repair Quote`, `Assessment`, `Settlement Letter`, `Other`. Shown in list view. |
| Document | `document` | Attach | Yes | File. Shown in list view. |
| Description | `description` | Data |  | Short description. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

Claim documents: access follows the parent document.

## See also

- [Fleet Accident Report](fleet-accident-report.md) and [Fleet Damage Assessment](fleet-damage-assessment.md)
- [Accident Claims Summary](../reports/accident-claims-summary.md)
- [Accidents, damage and claims workflow](../workflows/accidents-damage-and-claims.md)
