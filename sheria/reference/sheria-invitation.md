---
title: Sheria Invitation
order: 120
---

A **Sheria Invitation** invites a person by email to join the firm's Sheria site with a role. Use it from the invitations list in Desk or the web app's user management. It is described with the first-run steps in [Roles and permissions](../getting-started/roles-and-permissions.md).

![Sheria Invitation](../images/sheria-invitation-01-form.png)

## Behaviour

| Step | What happens |
|---|---|
| Before insert | The email address is validated, a 12-character **Key** is generated, **Invited By** is set to you and the status to Pending. |
| After insert | An email is sent with a link to `/api/method/sheria.api_users.accept_invitation?key=…` and **Email Sent At** is filled. |
| Accepting | The invitee follows the link. A new person is created as a user with the invited role and is sent to set a password; an existing user is signed in and taken to `/sheria`. **Accepted At** is filled and the status becomes Accepted. An unknown or used key gives `Invalid or expired key`. |
| Expiry | The daily job `expire_invitations` sets Pending invitations older than three days to Expired. |

Roles that can be invited: System Manager, Legal Admin, Lawyer, Legal Assistant. Roles inherit downward (a Legal Admin also has Lawyer and Legal Assistant access). A Legal Assistant has other modules hidden and sees only the *Legal Practice* module.

Lawyers and Legal Assistants can read invitations; creating and editing them is for administrators.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Email | `email` | Data | Yes |  |
| Role | `role` | Select | Yes | Options: `System Manager`, `Legal Admin`, `Lawyer`, `Legal Assistant`. |
| Key | `key` | Data |  |  |
| Invited By | `invited_by` | Link |  | Links to `User`. |
| Status | `status` | Select |  | Options: `Pending`, `Accepted`, `Expired`. |
| Email Sent At | `email_sent_at` | Datetime |  |  |
| Accepted At | `accepted_at` | Datetime |  |  |

## Naming and type

- DocType: `Sheria Invitation` (module Legal Practice), standard.
- Naming: `hash`.
- Linked DocTypes: `User`.
- Track changes: no.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
| Legal Assistant | Yes |  |  |  |  |
