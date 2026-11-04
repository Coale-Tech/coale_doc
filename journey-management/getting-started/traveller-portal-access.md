---
title: Traveller Portal Access
order: 50
---

This page explains how a client employee becomes a **traveller** in Journey Management, how they sign in to the portal at `/journeyguard`, what they can do once in, and what does not work yet. Everything in "What works today" was checked against the code and the sandbox (Frappe 16.26.3).

## Goal

A traveller who can sign in, see the journey they are on, check in and (once the defects below are fixed) read briefings, see emergency numbers and press SOS.

## How a person becomes a traveller

The app has no "traveller" user type. A traveller is a chain of four ordinary records:

| Step | Record | Link | Menu |
|---|---|---|---|
| 1 | **Contact**, attached to the client **Customer** (Dynamic Link) | the person | Desk → Contact (or from the Customer) |
| 2 | **Traveler Profile** | `contact` (Link, mandatory) and `customer` (Link, mandatory); `full_name` is the record name; also threat profile, passport, medical and emergency data | Journey Management → Traveler Profile |
| 3 | **Journey Plan → Client Travelers** row | `contact` (mandatory), `traveler_profile`, `role_in_journey` | inside the Journey Plan |
| 4 | **User** account linked to the Contact | the Contact's **User** field (`Contact.user`) | Desk → Contact → User; Desk → User |

Steps 1 to 3 give the person a place in risk scoring (the Traveler Profile's threat profile and score modifier feed the traveller risk score), in the journey's reports and in the briefings (a [Briefing Assignment](../reference/briefing-assignment.md) is assigned to a Contact). Step 4 is what ties a login to the Contact: the code that decides whether a user belongs to a journey (`tracking._user_has_journey_access`) looks up `Contact` by `Contact.user` and compares it with the journey's Client Travelers.

![Traveler Profile form](../images/traveler-profile-01-form.png)

### Create the records

1. **Contact.** Desk → Contact → New. Enter the person's name and e-mail, add a row under **Links** (Link Document Type *Customer*, Link Name the client). Save. On the sandbox the contacts follow the stock naming `<person>-<customer>`, for example `Wanjiru Mwangi-DOCS Nimbus Logistics Ltd`.
2. **User.** Desk → User → New with the person's e-mail. Choose the user type that fits your policy (a *Website User* has no Desk access). Save.
3. **Link them.** Open the Contact and set **User** to that account. Save.
4. **Traveler Profile.** Journey Management → Traveler Profile → New. Pick the **Contact** and **Customer**, enter **Full Name** (it becomes the record name), **Threat Profile** (Standard, Elevated, High-Profile, VIP; default Standard), optional **Risk Score Modifier**, passport and medical details, languages and emergency contacts. Save.
5. **Add to a journey.** Open the Journey Plan and add a row in **Client Travelers** with the Contact (and Traveler Profile). See [Risk-scored journey plan](../workflows/risk-scored-journey-plan.md).

For the security-team side the link is different: a **Journey Team Member** row names an HRMS **Employee**, and the rule matches `Employee.user_id` to the signed-in user.

## How a traveller signs in

1. Open `https://<site>/journeyguard`. `www/journeyguard.py` puts the session user and a CSRF token in the page; the router guard sends any guest to `/login` (`window.location.href = "/login"`).
2. Sign in with the account from step 4 above.
3. The guard does **not** remember where the visitor wanted to go. After login Frappe opens its normal home page for the user (Desk for system users); **open `/journeyguard` again** after signing in. [INFERENCE: from the redirect code; not observed with a second account.]
4. The portal opens at `/journeyguard/journeys`. The top bar has the JourneyGuard brand, a red **SOS** pill and **Profile** (which has Sign out). Sign out calls `/api/method/logout`.

![Portal journeys list on desktop](../images/portal-desktop-01-journeys.png)

The portal can be installed on a phone as an app (an install banner appears when the browser offers it).

## What works today

Every portal call runs with the signed-in user's normal Frappe permissions, and no DocType gives the `Traveler` role any permission (see [Roles and permissions](./roles-and-permissions.md)). So:

| Portal page | Works for a user with only the Traveler role | Works for a user with Desk roles (e.g. Journey Manager) |
|---|---|---|
| Sign in, shell, SOS pill | Yes | Yes |
| **Check-in** (`/journeys/<id>/checkin`) | No: `checkin` requires read permission on the Journey Plan | Possible when the user can read the Journey Plan and the journey is `In-Progress`. The success path writes to the journey and was not run for this documentation |
| My Journeys | No (and see Known issues) | Fails: it asks for the field `start_date`, which Journey Plan does not have |
| Journey Detail | No | Fails for every user except Administrator (`AttributeError ... has_role`) |
| Briefings | No | Reads the wrong field names; the screenshot shows only the empty state |
| Emergency numbers | No | `PermissionError: Insufficient Permission for Emergency Number` |
| SOS | No | Sends an empty journey name: `Journey Plan  does not exist.` |
| Profile | No | `Failed to load profile.` (filters on a field `email` that Traveler Profile does not have) |

![Portal check-in page](../images/portal-desktop-02-check-in.png)

In plain words: **only the Check-in page can work for a signed-in non-administrator today**, and only when the user has read access to the journey and the journey is in progress. The other pages show an error or an empty state. Every item, with the exact error and the fix, is in [Traveller portal use](../workflows/traveller-portal.md) and in [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox). Do not onboard travellers to the portal before those are fixed. Use Desk (Contact, Traveler Profile, Briefing Assignment) to keep the data right so that the portal works as soon as the front end is corrected.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Redirected to the login page again and again | Not signed in, or the session cookie is not sent | Sign in at `/login`, then open `/journeyguard` |
| `You do not have permission to submit an SOS for this Journey Plan.` | The user is not Administrator, TRM Manager or Security Officer, is not on the security team and has no Contact whose `user` is theirs in the journey's Client Travelers | Complete steps 1 to 5 above. Because of the `has_role` defect, non-administrators currently get the `AttributeError` before this message can appear |
| `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.` | `journey_status` is not `In-Progress` | Set the Journey Status before submitting the journey (the three status fields are explained in [Status Field Model](../developer/status-fields.md)) |
| `Journey Plan <name> does not exist.` | Wrong journey id in the URL | Open the journey from the list |
| Portal pages show an empty list | No data the page can query, or a field mismatch | See the table above |

## Related

[Traveller portal use](../workflows/traveller-portal.md) · [Traveller portal developer page](../developer/portal.md) · [Roles and permissions](./roles-and-permissions.md)
