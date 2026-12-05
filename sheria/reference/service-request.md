---
title: Service Request
order: 170
---

A **Service Request** is a client's request for a service from the catalogue. The workflow, approval, invoicing and public intake are in [Client intake and services](../workflows/client-intake-and-services.md).

![Service Request form](../images/client-intake-and-services-01-service-request.png)

## Behaviour

| Item | Detail |
|---|---|
| Naming | `SR-.#####` |
| Priority | Set from *Urgency*: Normal gives Medium, Urgent gives High, Critical gives Critical. |
| Validation | `Preferred date cannot be in the past`. |
| Approved | A Legal Case is created for the client. |
| Completed | *Actual Completion* is stamped. |
| Buttons | Approve and Reject (Actions, for Legal Admin and System Manager while Received or Under Review); Create Invoice (Create, for Approved, In Progress or Completed requests with a fee and no invoice). |
| Payment | *Payment Status* follows the invoice: Pending, Partial or Paid. |

Statuses: Draft, Received, Under Review, Approved, In Progress, Completed, Rejected, Cancelled.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Service | `service` | Link |  | Links to `Legal Service`. |
| Client | `client` | Link | Yes | Links to `Customer`. |
| Request Date | `request_date` | Date |  | Default: `Today`. |
| Preferred Date | `preferred_date` | Date |  |  |
| Urgency | `urgency` | Select |  | Options: `Normal`, `Urgent`, `Critical`. Default: `Normal`. |
| Description | `description` | Text |  |  |
| Requirements | `requirements` | Text |  |  |
| Attachments | `attachments` | Attach |  |  |
| Status | `status` | Select |  | Options: `Draft`, `Received`, `Under Review`, `Approved`, `In Progress`, `Completed`, `Rejected`, `Cancelled`. Default: `Draft`. |
| Priority | `priority` | Select |  | Options: `Low`, `Medium`, `High`, `Critical`. |
| Assigned To | `assigned_to` | Link |  | Links to `Employee`. |
| Estimated Completion | `estimated_completion` | Date |  |  |
| Actual Completion | `actual_completion` | Date |  |  |
| Service Fee | `service_fee` | Currency |  | Fetched from `service.price`. |
| Billing Type | `billing_type` | Data |  | Fetched from `service.billing_type`. |
| Payment Status | `payment_status` | Select |  | Options: `Pending`, `Paid`, `Partial`. Read-only. |
| Invoice Reference | `invoice_reference` | Link |  | Links to `Sales Invoice`. Read-only. |
| Internal Notes | `internal_notes` | Text |  |  |
| Rejection Reason | `rejection_reason` | Text |  |  |

## Naming and type

- DocType: `Service Request` (module Client Services), standard.
- Naming: `SR-.#####`.
- Linked DocTypes: `Legal Service`, `Customer`, `Employee`, `Sales Invoice`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |
| Client | Yes |  |  |  |  |
