---
title: Supplier custom fields
order: 430
---

# Supplier custom fields

The app adds 10 fields to the ERPNext **Supplier**. They hold four things:

- the supplier's KRA PIN and eTIMS branch, which are sent with every purchase
- the result of [Supplier PIN Verification](../workflows/supplier-pin-verification.md)
- the [supplier compliance score](../workflows/supplier-scoring.md)
- two manual flags meant for invoice auto-verification

There is no separate eTIMS section on the Supplier form. All 10 fields sit in the first column of the **Details** tab, below **Supplier Name in Arabic**.

![Supplier Details tab with the eTIMS fields, sandbox supplier DOCS-Purchases-Supplier](../images/supplier-custom-fields-02-form.png)

The screenshot shows the sandbox supplier `DOCS-Purchases-Supplier`, which has the dummy PIN `P000000000A`. **PIN Verified Date** is hidden in the screenshot because Frappe hides empty read-only fields.

## Fields

The list is read from the Custom Field records on the documentation site, in form order.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Supplier Pin | `custom_supplier_pin` | Data | No | The supplier's KRA PIN, placed after `supplier_name`. It is sent as `spplrTin` in the purchase payload and used by the Invoice Checker, PIN verification and scoring. The server validation uppercases it and rejects anything that does not match `^[AP]\d{9}[A-Z]$`. |
| KRA PIN Verified | `custom_kra_pin_verified` | Check, read-only | No | 1 only when the PIN Checker reports `StatusOfPIN` = `Active`. Written by **Verify KRA PIN** and by the weekly job `verify_supplier_pins`. When it is 0, the Purchase Invoice form shows the orange headline "Supplier KRA PIN not verified — input VAT may be rejected". |
| PIN Verified Date | `custom_kra_pin_verified_date` | Datetime, read-only | No | Time of the last verification attempt that reached the update step. The weekly job processes the oldest dates first. |
| eTIMS Compliance Status | `custom_etims_compliance_status` | Select, read-only | No | `Unknown` (default), `Compliant`, `At Risk`, `Non-Compliant`. A standard list filter. Written by the weekly job `calculate_supplier_scores`. |
| Compliance Score | `custom_etims_compliance_score` | Int, read-only | No | 0–100, written by the same job. |
| Transmission Rate | `custom_etims_transmission_rate` | Percent, read-only | No | The share of this supplier's submitted Purchase Invoices whose **KRA Match Status** is `Matched` or `Mismatched`. Written by the scoring job. |
| Branch ID | `custom_branch_id` | Data | No | The supplier's eTIMS branch (`bhfId`). It is sent as `spplrBhfId` in the purchase payload and fetched into the Purchase Invoice's **Branch ID**. |
| Registered in eTIMS | `custom_registered_in_etims` | Check | No | Default 0. Description: "Supplier is registered in KRA eTIMS and transmits invoices". You set it by hand after confirming with the supplier. It drives the **Registered in eTIMS** indicator and the **Verify Supplier Registration** button. |
| Auto-Verify Invoices | `custom_auto_verify_invoices` | Check | No | Default 0. Description: "Verify this supplier's invoices automatically (requires Registered in eTIMS)". It has no effect, because `auto_verify_invoice` is not attached to any event (see [Invoice Checker](../workflows/invoice-checker.md#automatic-verification-not-active)). |
| Verification Notes | `custom_verification_notes` | Small Text | No | Free text. No code reads it. |

## Naming, permissions and events

The fields belong to the standard Supplier DocType. Its naming and its role permissions (Purchase User, Purchase Manager and so on) are ERPNext's own and are not changed by the app. The read-only fields are written only by code using `frappe.db.set_value(..., update_modified=False)`, so these updates do not change the Supplier's **Last Modified**.

| Event | Handler | Behaviour |
|---|---|---|
| `validate` | `custom_methods.supplier.validate` | Checks both `tax_id` (labelled "Tax ID" in the error) and `custom_supplier_pin` ("Supplier PIN"). It strips and uppercases each value and throws **Invalid KRA PIN**: "{label} **{pin}** is not a valid KRA PIN. Expected format: letter (A or P) + 9 digits + uppercase letter (e.g. P051234567T)." |
| Form script | `custom_methods/supplier.js` (`doctype_js`) | Adds the buttons, indicators and format warnings described in [Supplier PIN Verification](../workflows/supplier-pin-verification.md). |

## Discrepancy with `custom_fields/supplier_etims_fields.json`

The app also ships `kenya_etims_compliance/custom_fields/supplier_etims_fields.json`. No code or hook loads that file. Its definitions differ from the live fields:

- It has a section break `custom_etims_section` "eTIMS Information" after `supplier_group`. The live site has no such section.
- It labels the PIN "Tax PIN", with a length of 11 and the description "(Format: A000000000)". The live label is "Supplier Pin".
- It gives the Branch ID a length of 2.

Treat the live Custom Field records, shown in the table above, as authoritative. The form script and the Invoice Checker messages still say "Tax PIN" in places, for example "Please set the Tax PIN for this supplier in the Supplier master."

## Related pages

- [Supplier PIN Verification](../workflows/supplier-pin-verification.md)
- [Supplier Scoring](../workflows/supplier-scoring.md)
- [Purchase Invoice custom fields](purchase-invoice-custom-fields.md)
- [eTIMS Supplier Compliance report](../reports/etims-supplier-compliance.md)
