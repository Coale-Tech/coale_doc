---
title: Bursary Sponsor
order: 220
---

A **Bursary Sponsor** is the organisation or person that funds [Bursary Awards](bursary-award.md): an alumni fund, a church, a county committee, a company. It is a small master record that ties the sponsor's name to an ERPNext **Customer** and a contact note. It has no controller logic and posts nothing: the sponsor is chosen on each award so the school can report who funds whom.

![Bursary Sponsor form](../images/bursary-sponsor-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sponsor Name | `sponsor_name` | Data | Yes | The sponsor's display name. It is the title of the record and a list column. |
| Customer | `customer` | Link → Customer | Yes | The ERPNext Customer that represents the sponsor, so the school can raise sponsor-level invoices or statements in standard ERPNext if it needs to. |
| Contact | `contact` | Small Text |  | Free-text contact person, phone and email. |

## Naming and linked DocTypes

- Name: `EDK-BS-#####`; the form title shows **Sponsor Name**. Not submittable; track changes is on.
- Links to Customer. Referenced by **Sponsor** on [Bursary Award](bursary-award.md).

> **Note:** the award does not post anything to the sponsor's Customer. When an award is allocated, the draft Payment Entry is made against the *student's* Customer (or Student) and invoice. The sponsor's Customer is for your own records and reports.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Bursar | Yes | Yes | Yes |  | report, export, print |
| Head Teacher | Yes |  |  |  | report, export, print |

There is no Guardian access. Roles are described on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

None: the controller class is empty, so the only checks are the standard required-field checks (**Sponsor Name**, **Customer**).

## Related pages

- [Bursary Award](bursary-award.md)
- [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md)
