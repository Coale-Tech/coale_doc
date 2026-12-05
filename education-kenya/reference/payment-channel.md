---
title: Payment Channel
order: 240
---

A **Payment Channel** describes one place the school receives electronic payments: today an M-Pesa Paybill shortcode. It links the shortcode to the bank or cash account that holds the money and to the Mode of Payment used on the resulting Payment Entry, and it holds the secret that proves a callback really comes from the registered provider URL. [Electronic Collections](electronic-collection.md) arrive through a channel and are posted into the channel's account. Setup is covered in [Electronic collections](../workflows/electronic-collections.md).

![Payment Channel form for an M-Pesa Paybill shortcode](../images/payment-channel-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Provider | `provider` | Select | Yes | `M-Pesa Paybill`, `KCB` or `Co-operative Bank`. Only `M-Pesa Paybill` has an ingress endpoint; the other two can be saved but nothing receives their callbacks yet (the code notes that KCB and Co-operative Bank ingress await provider payload samples). |
| Shortcode | `shortcode` | Data | Yes | The Paybill number (Safaricom `BusinessShortCode`). A callback is matched to its channel by provider plus this value. |
| Bank Account | `bank_account` | Link → Account | Yes | The ledger account that receives the money. Must be an enabled, non-group Bank or Cash account of the school company. |
| Mode of Payment | `mode_of_payment` | Link → Mode of Payment | Yes | Used on the Payment Entry. Must be enabled and must list **Bank Account** as its default account for the school company. |
| Ingress Token | `ingress_token` | Password |  | The shared secret for the callback URL. Stored encrypted, shown as dots. An empty token never authenticates, so an enabled channel without a token rejects every callback. |
| Enabled | `enabled` | Check |  | Default off. Only enabled channels accept callbacks and can post collections. |

## Naming and linked DocTypes

- Name: `EDK-PC-#####`. Not submittable; track changes is on.
- Links to Account and Mode of Payment. Referenced by **Channel** on [Electronic Collection](electronic-collection.md).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | report, export, print |
| Bursar |  |  |  |  | select |

The Bursar can only pick a channel on a collection (the `select` permission), not open or change it. Saving a channel runs `frappe.only_for(["System Manager"])`, so only a System Manager (or Administrator) can create or edit one. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

On save (`PaymentChannel.validate`):

| Check | Error |
|---|---|
| The user is a System Manager | plain permission error |
| **Bank Account** belongs to the company set as **Company** on the Finance tab of [Education Settings](../getting-started/education-settings.md), is not a group, is not disabled and is of type Bank or Cash | `Channel account must be an enabled school bank/cash account` |
| **Mode of Payment** is enabled and its account row for the school company equals **Bank Account** | `Mode of Payment must be enabled with the channel account as its account for the school company` |
| If **Enabled**, no other enabled channel has the same provider and shortcode | `Another enabled channel already uses this provider and shortcode` |

### Callback URLs

An enabled M-Pesa Paybill channel is reached through two public (guest) endpoints that Safaricom Daraja must be told about when you register the shortcode URLs (the **Ingress Token** goes in the query string as `?token=`, because Daraja cannot add headers or sign requests):

| Daraja URL | Path on your site |
|---|---|
| Confirmation URL | `/api/method/frappe_education_kenya.collections.ingest_paybill?token=<Ingress Token>` |
| Validation URL | `/api/method/frappe_education_kenya.collections.validate_paybill?token=<Ingress Token>` |

The paths avoid the words `mpesa` and `exec`, which Daraja refuses in registered URLs. Both endpoints compare the token with the channel's secret in constant time; a mismatch is logged (log file `education_kenya_paybill`) and answered with a permission error. Each endpoint is rate-limited to 30 requests per minute per shortcode. The full ingestion sequence is on [Electronic collections](../workflows/electronic-collections.md).

> **Unverified:** registration of the URLs with Safaricom and real Daraja traffic were not exercised. The endpoints were tested on the sandbox with locally posted payloads in the Daraja C2B format only.

## Related pages

- [Electronic collections](../workflows/electronic-collections.md)
- [Electronic Collection](electronic-collection.md)
- [Unmatched Collections report](../reports/unmatched-collections.md)
