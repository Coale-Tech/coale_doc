---
title: Cashier authentication
order: 80
---

Coale POS uses a two-layer authentication model: Frappe's standard session-based login for access to the application, and an optional in-app PIN (called the **POS Secret Key**) for identifying individual cashiers on shared terminals and for gating sensitive operations.

## Layer 1 — Frappe login

The cashier UI lives at `/coale-pos/pos` and is gated by the Frappe session cookie. If the cookie is absent or expired, the router redirects to `/login?redirect-to=/coale-pos/pos`.

```js
// frontend/src/router.js
const isLoggedIn = document.cookie.includes('user_id=') &&
  !document.cookie.includes('user_id=Guest')
if (!isLoggedIn) {
  window.location.href = `/login?redirect-to=${encodeURIComponent(to.fullPath)}`
}
```

Each cashier logs in to Frappe with their own username and password before using the POS. The app does **not** support a shared-credential login.

## Layer 2 — POS Secret Key (PIN)

When **Enable Secret Key Authentication** is on in [Coale POS Settings](../reference/coale-pos-settings.md), the system can prompt for a short PIN before sensitive operations (discounts, voids, returns, session close, etc.). Which operations require a PIN is controlled by the `require_auth_for_*` checkboxes in the **Operation Security Settings** section of Coale POS Settings.

The PIN is stored as a named `POS Secret Key` record — not tied to a specific Frappe user account. This allows a shared terminal scenario where multiple physical staff members (each identified by their PIN name) are all logged in as the same Frappe user. See [POS Secret Key reference](../reference/pos-secret-key.md) for the full field list and security notes.

### What the PIN is and is not

From `coale_pos/api/secret_key_auth_api.py`:

> The POS secret key is an ATTRIBUTION mechanism, not an authorization gate. On a shared terminal every cashier is logged in as the same Frappe user, so the PIN exists to answer "WHICH staff member raised this order." The verified identity is stamped onto `Sales Invoice.custom_created_by_sales_person` and logged to POS Auth Log.

A valid, enabled PIN succeeds for any action; it does not check the PIN holder's `POS Role Permission`. Role-based permission checks happen separately in `require_pos_access()`.

### Setting up PINs

1. Go to **Desk → POS Secret Key → New**.
2. Enter a **POS User Name** (the identifier shown in prompts and logs, e.g. "Baraka" or "Counter 1").
3. Enter a **Secret Key** (the PIN; any string, but a 4-6 digit number is typical).
4. Optionally link a **Linked User** (Frappe user) for ownership verification when managing biometric credentials.
5. Save. The system stores a SHA-256 hash in `secret_key_hash`; the raw value is never stored in plaintext.

> **Known issue in earlier code (fixed):** The original uniqueness check compared plaintext against the `Password` field column, which stores only a dummy placeholder. Two POS users could hold the same secret key with no error. The fix stores the hash in the plain `Data` field `secret_key_hash` and checks that instead. See the comment in `pos_secret_key.py`.

### Authentication timeout

`auth_timeout_minutes` (default 3 minutes) in Coale POS Settings controls how long a successful PIN verification remains valid. After this window, the next protected operation requires re-entry. This prevents an authorised staff member from walking away and leaving the terminal unattended in an unlocked state.

### Rate limiting

`verify_pos_secret_key` is decorated with `@rate_limit(key=None, limit=5, seconds=300)` — at most 5 attempts per 5-minute window per IP. Failed attempts above this limit return a Frappe rate-limit error. All attempts (success and failure) are recorded in **POS Auth Log**.

## Biometric authentication (WebAuthn)

Coale POS supports WebAuthn-based biometric authentication (fingerprint, Face ID) as an alternative to PIN entry. Credentials are stored as JSON in a custom field (`custom_biometric_credentials`) on the `POS Secret Key` record.

### Enrolment

Biometric enrolment is performed from the **Settings** page inside the cashier UI (`/coale-pos/pos/settings`). The API calls `coale_pos.api.biometric_auth`:

1. `start_biometric_registration` — generates a WebAuthn challenge.
2. The browser prompts the user for a biometric (fingerprint / Face ID).
3. `complete_biometric_registration` — verifies and stores the credential in `POS Secret Key.custom_biometric_credentials`.

**Access control:** Only the Frappe user linked to the POS Secret Key record (or a POS Manager / System Manager) can enrol or remove biometric credentials for that record. Attempting to enrol for another user's record raises `PermissionError`.

### Supported devices

Any device and browser that implements the Web Authentication API (WebAuthn, FIDO2): Touch ID on macOS/iOS, fingerprint readers on Android, Windows Hello on Windows. Older browsers without WebAuthn support fall back to PIN entry.

## POS Auth Log

Every PIN attempt — whether successful or not — creates a `POS Auth Log` entry. Managers and System Managers can query these at **Desk → POS Auth Log** to investigate suspicious activity or troubleshoot authentication failures.

See [POS Auth Log reference](../reference/pos-auth-log.md) for field details and the available API methods for querying recent attempts.

## How Frappe login and PIN interact

```
User navigates to /coale-pos/pos
  │
  ├── Not logged in to Frappe → redirect to /login
  │
  └── Logged in to Frappe → SelectProfile.vue
        │
        └── Choose profile → open/continue session → Retail.vue (cart)
              │
              ├── Apply discount:
              │     secret key auth disabled → allowed directly
              │     secret key auth enabled, require_auth_for_discounts = 1 → PIN dialog
              │           │
              │           ├── Valid PIN → action proceeds; identity stamped on document
              │           └── Invalid PIN → POS Auth Log (success=0); retry or cancel
              │
              └── All other operations: same pattern per require_auth_for_* flag
```
