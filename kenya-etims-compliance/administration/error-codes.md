---
title: Error Codes
order: 30
---

# Error Codes

The file `utils/error_codes.py` maps KRA eTIMS API `resultCd` values (TIS Spec §21.3, §21.6.3) and `wrnCd` warning codes (Spec §21.6.4) to human-readable messages and recommended actions. The `KRAClient._handle_response` method looks up every non-`000` result code in this table and appends the message and action to the error string that appears in the Frappe error log.

## Result codes

| Code | Category | Message | Recommended Action |
|---|---|---|---|
| `000` | Success | Success | (no action) |
| `001` | No data | No search results | The query returned no data. Try an earlier date or broader criteria. |
| `010` | No data | No data found | Verify the request parameters are correct. |
| `020` | Duplicate | Duplicate data | This transaction has already been submitted. Check for duplicate invoice numbers. |
| `030` | Validation | Invalid request | Review the payload structure and required fields. |
| `031` | Validation | Missing required field | Ensure all mandatory fields are populated. |
| `032` | Validation | Invalid field value | Check field values match KRA expected formats and code lists. |
| `033` | Validation | Invalid date format | Dates must be in `YYYYMMDDHHmmss` format. |
| `034` | Validation | Invalid number format | Verify numeric fields contain valid numbers. |
| `040` | Auth | Authentication failed | Check TIN, branch ID, and communication key in TIS Device Initialization. |
| `041` | Auth | Authorization failed | This operation is not authorized for this device/user. |
| `042` | Auth | Communication key expired | Re-initialize the device to obtain a new communication key. |
| `043` | Auth | Device not registered | Register this OSCU/VSCU device with KRA before use. |
| `044` | Auth | Device suspended | Contact KRA — this device has been suspended. |
| `045` | Auth | Branch not registered | Register this branch with KRA. |
| `050` | Item | Item not registered | Register the item with KRA using the Item Registration API before selling. |
| `051` | Item | Item classification not found | Check the item classification code against KRA code list. |
| `052` | Item | Invalid tax type code | Verify the tax type code (A/B/C/D/E) is correct. |
| `053` | Item | Invalid packaging unit code | Check the packaging unit code against KRA code list. |
| `054` | Item | Invalid quantity unit code | Check the quantity unit code against KRA code list. |
| `060` | Invoice | Invoice number mismatch | The invoice number sequence is incorrect. Check the last invoice number. |
| `061` | Invoice | Receipt number error | Receipt numbering issue — contact KRA support if persistent. |
| `062` | Invoice | Stock release number error | SAR number issue — verify SAR sequence. |
| `070` | Server | Server error | KRA server error — retry the request after a short delay. |
| `071` | Server | Service unavailable | KRA service is temporarily unavailable. Retry later. |
| `080` | Timeout | Timeout | The KRA server did not respond in time. Retry the request. |
| `090` | Integrity | Data integrity error | Data validation failed on KRA side. Review all field values. |
| `099` | Unknown | Unknown error | An unexpected error occurred. Check KRA error logs for details. |
| `900` | Auth | Missing API headers | No active TIS Device Initialization found for this branch. Check that the device is registered and active. |
| `902` | Device | Device already installed | This device is already registered with KRA. No re-initialization needed. Verify device is online using `selectOrgUsrInfo`. |
| `910` | Param | Required field is empty | One or more required fields in the request are empty. Check the payload in the Error Log for details. |
| `913` | Param | Invalid code value | A code field (`itemTyCd`, `itemClsCd`, `pkgUnitCd`, `qtyUnitCd`, `orgnNatCd`, `taxTyCd`) has a value KRA doesn't recognise. Check the payload in the Error Log and verify codes against KRA's code list (`selectCodeList`). |

## Warning codes (`wrnCd`)

Warning codes appear in the `wrnCd` field of the KRA response alongside a successful `resultCd = 000`. When `wrnCd > 0`, the `KRAClient` calls `frappe.msgprint` with an orange indicator so the user sees the warning.

| Code | Message | Action |
|---|---|---|
| `0` | Normal operation | No action required. |
| `1` | Memory capacity low | OSCU/VSCU memory is running low. Plan for maintenance. |
| `2` | Memory capacity critical | OSCU/VSCU memory is critically low. Immediate maintenance required. |

## Unrecognised codes

Any `resultCd` not in the table above produces the message `Unrecognized error code: {code}` and the action `Contact KRA support or check the TIS specification.`

## Where these codes appear

- In the Frappe **Error Log** (title `KRA API: {endpoint} error ({code}): ...`)
- In the `output` field of **Integration Request** records created by `KRAClient._log_api_call`
- In flash messages shown to users when a submission fails during `before_submit`

## Related pages

- [Error Logging](error-logging.md) — how errors are stored
- [KRA Client](../developer/kra-client.md) — how codes are looked up in code
- [Troubleshooting](troubleshooting.md) — symptom-to-fix guide using these codes
