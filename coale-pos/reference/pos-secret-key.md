---
title: POS Secret Key
order: 50
---

`POS Secret Key` stores the PIN credential for a named POS identity on a shared terminal. One record per person (or per counter) that will be prompted for a PIN. The credential identifies who performed a sensitive action and stamps that identity on the Sales Invoice and POS Auth Log, but it does not replace Frappe role-based permission checks.

![POS Secret Key list](../images/pos-secret-key-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | No |
| Naming rule | By fieldname: `pos_user_name` |
| Allow rename | Yes |
| Submittable | No |
| Track Changes | Yes |
| Editable grid | Yes |

## Fields

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| POS User Name | `pos_user_name` | Data | ✅ | — | Unique display name for this POS identity (e.g. "Baraka", "Counter 1"). Shown in PIN prompts and stamped on documents. Becomes the document name. |
| Secret Key | `secret_key` | Password | ✅ | — | The PIN the cashier enters. Frappe's Password fieldtype never re-exposes the value in plaintext. On save, the controller hashes the key into `secret_key_hash` using SHA-256 and enforces uniqueness on that hash. |
| Secret Key Hash | `secret_key_hash` | Data (hidden, read-only) | — | — | SHA-256 hex digest of the PIN. Used to enforce uniqueness (two users cannot share the same PIN). Never displayed to users. |
| Enabled | `enabled` | Check | — | 1 | When off, PIN verification for this identity always fails. Use to temporarily disable a lost PIN without deleting the record. |
| Linked User | `user` | Link → User | — | — | Optional Frappe user linked to this POS identity. Used by `coale_pos.api.biometric_auth` to restrict who can enrol or remove biometric credentials. If blank, only POS Manager / System Manager can manage biometrics for this record. |

### Custom fields (from fixture)

| Label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Biometric Enabled | `custom_biometric_enabled` | Check | 0 | Set by the biometric enrolment API when a WebAuthn credential has been registered. Do not set manually. |
| Biometric Credentials (JSON) | `custom_biometric_credentials` | Password | — | Encrypted JSON blob of WebAuthn credential data. Managed entirely by `coale_pos.api.biometric_auth`; never edit manually. |

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | ✅ |
| POS Manager | ✅ | ✅ | ✅ | ✅ |

## Controller behaviour

`POSSecretKey.validate()` enforces two constraints:

1. **PIN uniqueness via hash:** When the `secret_key` field contains an actually-changed value (not the dummy placeholder Frappe writes when re-loading a Password field), the controller computes `SHA-256(secret_key)` and checks that no other record has the same `secret_key_hash`. Throws: *"Secret key already exists for another POS user"*.

2. **POS user name uniqueness:** Checks that no other record uses the same `pos_user_name`. Throws: *"POS user name '…' already exists"*.

> **Known issue (fixed):** An earlier version compared the plaintext PIN input against the `secret_key` database column, which stores only a `'*' * len` placeholder for Password fields. The comparison never matched, so two users could share a PIN with no error. The fix introduced the `secret_key_hash` Data column and checks that instead. The comment in `pos_secret_key.py` explains the dummy-password detection logic for subsequent saves (where the PIN field is not re-submitted) that avoids overwriting the hash with a placeholder's hash.

## Verification API

```python
# coale_pos.api.secret_key_auth_api.verify_pos_secret_key
@frappe.whitelist()
@rate_limit(key=None, limit=5, seconds=300)
def verify_pos_secret_key(secret_key, action="Payment", order_reference=None):
    ...
```

- Rate-limited to 5 attempts per 5 minutes per IP.
- Hashes the input and looks for a matching, enabled `POS Secret Key` record.
- On success: creates a `POS Auth Log` entry with `success=1` and returns the `pos_user_name`.
- On failure: creates a `POS Auth Log` entry with `success=0` and the failure reason.

## Biometric authentication

When `custom_biometric_enabled` is true, the cashier UI offers a biometric prompt before falling back to PIN entry. The flow:

1. `coale_pos.api.biometric_auth.start_biometric_authentication` — generates a WebAuthn challenge.
2. Browser presents the biometric dialog (fingerprint / Face ID).
3. `complete_biometric_authentication` — verifies the credential against `custom_biometric_credentials`.

Enrolment is done from `/coale-pos/pos/settings`. Only the linked Frappe user or a POS Manager can enrol biometrics for a given record.

## Related pages

- [Cashier authentication](../getting-started/cashier-authentication.md)
- [POS Auth Log](./pos-auth-log.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
