---
title: Client portal and external counsel
order: 150
---

This page covers the two groups of outside people who see the firm's data without being staff: **clients**, who follow their own cases and send requests in the client portal, and **external counsel**, other law firms the firm instructs and pays. Both work through portal users and grants. Neither group can open the Sheria web app at `/sheria`: it admits only System Manager, Legal Admin, Lawyer and Legal Assistant, and anyone else sees `You do not have permission to access Sheria`.

## Goal

- Give a client's contact a portal login that shows only that client's cases, with the level of access you choose.
- Instruct an external firm on a case, track its budget and invoices, and decide what its portal user can see.

## Prerequisites

- You hold the Legal Admin or System Manager role (see [Roles and permissions](../getting-started/roles-and-permissions.md)); a Lawyer can edit existing grants but cannot create them.
- **Enable Client Portal** is on in [Sheria Settings](../reference/sheria-settings.md).
- The client exists as a **Customer** with at least one [Legal Case](../reference/legal-case.md).
- Outgoing email works if you want the user to receive a password email.

## Part 1: Client portal

### 1. Create the portal user

1. In Desk open **User** (`/desk/user/new`).
2. Enter the client contact's email and name, and set **User Type** to **Website User**.
3. Add the **Client** role in the **Roles** table. Without it the portal pages answer `Not Permitted` with `Insufficient Permission for Legal Case` (or `Service Request`), even when a grant exists. Do not give the user any of System Manager, Legal Admin, Lawyer or Legal Assistant. A user with any of these roles is rejected on the grant (`Portal Access Grant can only be issued to external portal users, not staff`) and is treated as staff, not as a portal user.
4. Save. The user sets a password from the reset-password link on the login page or from the welcome email.

### 2. Link the user to the customer through a Contact

1. In Desk open **Contact** (`/desk/contact/new`). Enter the name and email.
2. Set the **User** field to the portal user.
3. In the **Links** table add a row with Link Document Type **Customer** and Link Name the client.
4. Save.

The portal looks up the customer through this Contact. Without it the grant is refused: `Portal user {0} has no linked Contact — cannot grant customer access` or `Portal user {0} is not linked to Customer {1} via a Contact — create the Contact Dynamic Link first`.

### 3. Create the Portal Access Grant

1. In Desk open **Portal Access Grant** (`/desk/portal-access-grant/new`).
2. Choose **Customer** and **Portal User**.
3. Leave **Legal Case** empty to cover every case of the customer, or pick one case to scope the access.
4. Choose **Access Level**:

   | Level | What the user can do |
   |---|---|
   | View Only | See cases, hearings and documents covered by the grant, and submit service requests. |
   | View and Comment | As above, plus comment on service requests. |
   | Full Collaboration | As above, plus upload documents to cases covered by the grant. |

5. Set an **Expiry Date** if the access should end by itself. Save.

![A Portal Access Grant](../images/portal-access-grant-01-form.png)

![The Portal Access Grant list](../images/portal-access-grant-02-list.png)

A grant is live when **Revoked On** is empty and **Expiry Date** is empty or in the future. **Granted By** and **Granted On** are filled automatically. See [Portal Access Grant](../reference/portal-access-grant.md).

### 4. What the client sees

The client signs in at `https://yoursite.example.com/login` and opens `https://yoursite.example.com/portal`.

1. **Client Portal** home lists **Your Cases** (case, type, status, opened, next hearing) and **Service Requests**, with the buttons **Request a Service** and **My Documents**.


2. Opening a case shows its details: case type, practice area, assigned lawyer, opened, filing date, deadline and closed date. Internal fields, the AI review and risk assessment are not shown.


3. **My Documents** lists documents on the client's cases and lets the client download them. The upload form (**Case**, **Title (optional)**, **File**, **Upload**) works only with Full Collaboration; otherwise the app answers `Your portal access level (...) does not permit uploads`. Uploading to a case that is not the client's gives `You may only upload to your own cases`.


4. **Service Requests** has a form (**Service**, **Urgency** Normal, Urgent or Critical, **Description**, **Submit Request**) and a list under **Your Existing Requests** with a **Conversation** thread and a **Post** button for comments. A request needs a service category and a description (`Service category is required`, `Description is required`). The new request has status Received and shows up in [Service Request](../reference/service-request.md) in Desk and the Sheria web app.


A staff user who opens `/portal` is sent a message to use the Sheria web app instead.

### Older public pages

The site also serves these pages from the same app: `/client-portal` (trust balance, cases other than Archived, last 10 requests), `/legal-services`, `/service-detail?service=...`, `/service-request` and `/legal-resources` (12 per page). They are described with the services they show in [Client intake and services](client-intake-and-services.md).

## Part 2: External counsel

### 1. Register the firm

1. In Desk open **External Counsel** (`/desk/external-counsel/new`) and enter **Firm Name**, **Contact Person**, **Contact Email**, **Practice Areas** and **Notes**.
2. If the firm's lawyer should log in, create a separate portal user (**User Type** Website User, no staff roles), and set it in **Portal Login User**. A staff user is refused: `External Counsel portal user {0} holds an internal Sheria staff role — create a separate portal-only user for the firm instead`.

![The External Counsel list](../images/external-counsel-02-list.png)

### 2. Create the engagement

1. Open **External Counsel Engagement** (`/desk/external-counsel-engagement/new`).
2. Choose the firm, set **Status** (Draft, Active, Completed or Terminated), link a **Legal Case** or a **Contract** (one is required: `External Counsel Engagement must be linked to either a Legal Case or a Contract — at least one is required`), describe the **Scope of Work**, set the **Budget** and dates. Save.

![An External Counsel Engagement](../images/external-counsel-engagement-01-form.png)

The Sheria web app also lists and opens engagements under **External Counsel**, and its detail page shows the activity timeline only.

### 3. Record and approve invoices

1. Open **External Counsel Invoice** (`/desk/external-counsel-invoice/new`) and choose the engagement, invoice number, date, amount and status Submitted. The amount must be above zero.
2. Review the invoice and change **Status** to Approved. The engagement's **Spent To Date** is recalculated as the sum of Approved and Paid invoices.
3. When you pay the firm, set the status to Paid by hand.

The method `approve_external_counsel_invoice` does the approval step from Submitted or Rejected and answers `Invoice {0} cannot be approved from status {1}` from any other status.

![The invoices in the Sheria web app](../images/client-portal-and-external-counsel-06-spa-invoices.png)

### 4. Give the firm portal access

1. Open **External Counsel Portal Grant** (`/desk/external-counsel-portal-grant/new`).
2. Choose the firm and its portal user. The user must be the firm's **Portal Login User**: otherwise `Portal user {0} does not match External Counsel {1}'s contact_user ({2}) — update the counsel record or the grant first`.
3. Optionally choose one **Engagement** or **Legal Case** to scope the grant. Choose the **Access Level**, set an **Expiry Date**, save.

![An External Counsel Portal Grant](../images/external-counsel-portal-grant-01-form.png)

The firm's portal user can then read the engagements and invoices the grant covers. Writes from the portal need Full Collaboration; the firm's own staff keep approvals.

## What happens in the background

- Every list and open of a case, service request or consultation by a portal user is filtered by their live grants. A case-scoped grant covers one case, a customer-wide grant covers all the customer's cases.
- A grant stops applying when it is revoked or passes its expiry date.
- Posting a comment requires View and Comment or Full Collaboration.
- An External Counsel user sees an engagement or invoice only if a live External Counsel Portal Grant covers it and the user is the firm's **Portal Login User**.

## Verify

- Sign in as the portal user in a private browser window. Only the customer's cases show. Try a case of another customer: the page answers `Case not found` or a permission error.
- After approving an invoice, the engagement's **Spent To Date** shows the new total.

## Common errors and fixes

| Message | Fix |
|---|---|
| `Not Permitted` / `Insufficient Permission for Legal Case` on a portal page | The portal user lacks the **Client** role. Add it on the User. |
| `Portal Access Grant can only be issued to external portal users, not staff` | Use a separate Website User with no staff roles. |
| `Portal user {0} has no linked Contact — cannot grant customer access` | Create a Contact and put the user in its **User** field. |
| `Portal user {0} is not linked to Customer {1} via a Contact — create the Contact Dynamic Link first` | Add the Customer to the Contact's **Links** table. |
| `Please log in to access the client portal` | The client must sign in first. |
| `This page is for portal users only` | Staff should use the Sheria web app. |
| `Your portal access level (View Only) does not permit uploads` | Change the grant to Full Collaboration. |
| `Invoice amount must be greater than zero` | Enter a positive amount. |

To end access, set an **Expiry Date** in the past or delete the grant.
