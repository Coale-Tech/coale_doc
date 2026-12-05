---
title: POS sessions and closing
order: 180
---

A POS session is one cashier's shift on the restaurant POS. It starts with a POS Opening Entry that records the cash and other balances in the till, collects every restaurant sale made under it, and ends with a POS Closing Entry that compares what the till should hold with what was counted. Cashiers and managers must have an open session to take payment at the [Restaurant POS](restaurant-pos.md). Waiters can take orders without one.

**Goal:** open a session at the start of the shift, and close it with a counted reconciliation at the end.

**Who can do it:** users with the Cashier Role or Manager Role set in [Restaurant Settings](../reference/restaurant-settings.md), or System Manager. A user can open a session only for a POS Profile that has **Restaurant Mode** ticked and that they are allowed to use (the profile's applicable users, when listed). See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- A POS Profile with **Restaurant Mode** ticked, a company and the payment methods used at the till (for example cash, card and room charge). The profile is the same one the POS shows in its **Profile** badge.
- The user has no other open session for the same profile. Close an earlier session first.
- For the cash difference to be posted to the books, **Cash Variance Account** is set in [Restaurant Settings](../reference/restaurant-settings.md) and the profile's **Cash** payment method has a default account.

## Steps

### 1. Open a session

1. Open **Restaurant POS** from the sidebar (`/Hotel/pos`). A cashier or manager without a session sees the **No Active POS Session** card, and the toast `You need a POS opening entry to use the POS` if the opening dialog is dismissed.
2. Click **Create POS Opening Entry** (or **Open Session** in the header). The dialog **POS Opening Entry** opens with the heading `Select company, POS profile, and set opening balances.`
3. In **Session Configuration** choose the **Company** (set for you when there is only one) and the **POS Profile**; the profiles are filtered by the company.
4. In **Opening Balance Details** enter the **Opening Amount** for each **Payment Method** of the profile (the default is 0; amounts cannot be negative). **Total Opening Balance** adds the rows.
5. Click **Create Session**. The toast is `POS session started successfully`, and the header shows **Session Active** with the start time.

![No Active POS Session card on the Restaurant POS with the opening-entry button](../images/pos-sessions-and-closing-01-no-session.png)

![POS Opening Entry dialog with company, POS profile and the opening balance of each payment method](../images/pos-sessions-and-closing-02-opening-dialog.png)

### 2. Work during the session

- Every order sent from the POS is stored with the session, and every payment is counted in it. See [Restaurant POS](restaurant-pos.md).
- After midnight the POS shows **Day Has Ended**: `It's past midnight. The current POS session needs to be closed before continuing.` Click **Close POS Session** to close it and open a new one for the new day.

### 3. Close the session

1. Make sure the cart is empty: **Close POS** is disabled while the cart has items (`Please complete or clear current order before closing POS`).
2. Click **Close POS** (or press Ctrl+Shift+C). If kitchen orders are still pending, a dialog asks `You have {n} pending kitchen orders. Are you sure you want to close the POS session?`; choose **Close Session** to continue or **Cancel**.
3. The dialog **POS Closing Entry** (**Close POS Session**) opens. The summary cards show **Total Sales**, **Net Total**, **Items Sold**, **Invoices**, **Payment Total** and **Payments**.
4. In **Payment Reconciliation** enter the **closing amount** counted for each payment method. Each row shows `Expected: {opening + expected sales}` and the difference; **Total Difference** adds them.
5. In **Posting Details** check **Posting Date** and **Posting Time** (now by default).
6. When any difference is 0.01 or more, a **Discrepancy Notes** box appears (`Explain any discrepancies...`). Describe the reason.
7. Click **Close Session**. The POS confirms `POS Closing Entry {name} submitted`, ends the session and returns to the home page.

If a closing entry for the session already exists, the POS offers it instead: `A draft POS closing entry already exists. Would you like to submit it?` or `POS session already closed. Would you like to view it?`.

A closing without differences is submitted at once. A closing with differences is saved as a **Draft** POS Closing Entry for review: a manager opens it in Desk (`/desk/pos-closing-entry`), checks the notes and submits it, or submits it through the draft prompt above.

## What the system does

- **Opening:** the POS Opening Entry is created and submitted. The opening balances are totalled, any payment method of the profile you left out is added with 0, and the session is remembered for 24 hours so the POS can find it. A previous session of the same user and profile that is still open blocks a new one.
- **Closing:** the closing entry takes its section and shift supervisor from the opening entry, calculates the session duration (`{h} hours {m} minutes`) and, when the entry is submitted, marks the opening entry **Closed**.
- **Cash difference:** on submit, a difference in the **Cash** method is posted as a journal pair: an overage debits Cash and credits **Cash Variance Account**; a shortage debits the variance account and credits Cash (remarks `Cash overage for {profile}` and `Cash shortage for {profile}`). Nothing is posted when either account is missing.
- **Variance warning:** when the cash difference as a percentage of the expected cash is above **Max Cash Variance Percentage (%)** (5 when empty), the entry shows the orange alert `Cash variance of {0:.2f}% exceeds the maximum allowed variance of {1}%. Please verify the cash count.` It is a warning and does not stop the save.
- **Cancelling** a submitted closing entry reverses these postings and reopens the session.
- Sales of the session appear in the [Daily Operations Report](daily-operations-report.md).

## Verify

- After opening, the POS header shows **Session Active**, and the POS Opening Entry in Desk has the status **Open**.
- After closing, the opening entry is **Closed** and the closing entry shows the expected and counted amount of each payment method.
- A cash shortage or overage has a journal entry with the remark `Cash shortage for {profile}` or `Cash overage for {profile}`.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `A POS session already exists for this profile. Please close the existing session first.` | You have an open session for this profile; close it or continue working in it. |
| `POS Opening Entry already exists for profile {pos_profile}` | The same, reported by the server. |
| `Previous POS session is still open. Please close it first.` | Close the earlier session of this user and profile. |
| `You don't have permission to create POS sessions for this profile.` / `User {user} does not have permission to use POS Profile {pos_profile}` | The user is not in the profile's applicable users or lacks a waiter, cashier or manager role. |
| `Opening balances are required` | Enter an opening amount, even 0, for the payment methods. |
| `Amount must be 0 or greater` | Opening amounts cannot be negative. |
| `Missing required field: {field}` | Choose the company and POS profile. |
| `POS Closing Entry {0} already exists for this shift.` / `Session already closed with entry: {name}` | The session already has a closing entry; open it from Desk. |
| `POS Closing Entry already submitted for opening entry {opening}` | The session was closed; start a new session. |
| `No active POS session found` | Close POS was pressed without a session. |
| `Cannot cancel opening entry. Sales transactions exist for this session.` | An opening entry with submitted sales cannot be cancelled; close it instead. |

## Related pages

- [Restaurant POS](restaurant-pos.md), [Daily operations report](daily-operations-report.md).
- [Restaurant Settings](../reference/restaurant-settings.md), [Hotel Settings](../reference/hotel-settings.md).
