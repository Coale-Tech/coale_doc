---
title: Legal Service
order: 200
---

A **Legal Service** is one offering in the service catalogue, with a price and terms. Clients choose it on a [Service Request](service-request.md). Untick **Is Active** to retire a service without deleting it.

![Legal Service form](../images/client-intake-and-services-07-legal-service-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Service Code | `service_code` | Data | Yes | Unique. |
| Service Name | `service_name` | Data | Yes |  |
| Category | `category` | Link |  | Links to `Service Category`. |
| Is Active | `is_active` | Check |  | Default: `1`. |
| Featured | `featured` | Check |  |  |
| Description | `description` | Text Editor |  |  |
| Requirements | `requirements` | Text |  |  |
| Terms and Conditions | `terms_and_conditions` | Text |  |  |
| Price | `price` | Currency |  |  |
| Billing Type | `billing_type` | Select |  | Options: `Fixed`, `Hourly`, `Retainer`, `Contingency`, `Pro Bono`. |
| Estimated Duration | `estimated_duration` | Data |  |  |

## Naming and type

- DocType: `Legal Service` (module Client Services), standard.
- Naming: `field:service_code`.
- Linked DocTypes: `Service Category`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
