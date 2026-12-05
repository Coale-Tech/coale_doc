---
title: Guests
order: 50
---

The Guests page is the hotel's guest register. Every reservation belongs to a guest, and a guest keeps their identity details, preferences and stay history between visits. This page shows how to find a guest, add a new one, edit a profile and read the history.

**Goal:** keep one complete record per guest, with a verified ID, so that bookings and check-in go quickly.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role.

## Before you start

- Have the guest's passport or ID document to hand. A guest cannot be saved without a first name, last name, email, phone, passport or ID number and a photo of the document.
- Email, phone and passport number must each be unique across guests. Search first so you do not create a second record for a returning guest.

## Steps

### 1. Find a guest

1. Open **Front Desk > Guests** (`/Hotel/guests`).
2. The **Guest Statistics** cards show total guests, guests currently staying, VIP guests and returning guests.
3. Type a name, email or phone in the search box. The list shows contact, type (new or returning), nationality, stay history and status.
4. Click **Book** on a row to start a reservation for that guest, or click the row to open the guest.

![Guests list, searching for a guest](../images/guests-01-list-search.png)

**Export** downloads the list; **Refresh** reloads it.

### 2. Read a guest's profile

The profile page shows personal information, contact information, preferred payment method, **Stay History** and **Guest Statistics** (total stays, total nights, total spent and last stay). **Edit Guest** opens the edit form.

![Guest profile page](../images/guests-02-detail.png)

### 3. Add a guest

1. Click **Add Guest**.
2. On **Personal Info**, fill first name, last name, email, phone and passport or ID number. Date of birth, gender, nationality and a linked customer are optional; tick **Create Customer** to create an ERPNext customer for the guest at the same time.
3. Under **Passport Documentation**, click **Upload Passport Image** and choose a JPG or PNG photo of the passport information page.
4. Click **Create Guest**.

![New guest form](../images/guests-03-new-form.png)

You can also add a guest from the first step of a new reservation ([Reservations](reservations.md)).

### 4. Edit a guest

1. Open the guest and click **Edit Guest**. The form has four tabs.
2. **Personal Info** holds the names, contact details and passport image. Use **Replace Passport Image** to upload a new photo, or **View** and **Download** to see the old one.

   ![Edit guest, Personal Info](../images/guests-04-edit-form.png)

3. **Address & Professional** holds the address, company, designation and loyalty programme.

   ![Edit guest, Address & Professional](../images/guests-05-edit-address.png)

4. **Preferences** holds the preferred room type and payment method, special requests, dietary restrictions, accessibility needs, a note of the last 4 card digits, an emergency contact and the **VIP Status** and **Blacklist Status** flags. A blacklisted guest needs a reason.

   ![Edit guest, Preferences](../images/guests-06-edit-preferences.png)

5. **History** summarises total stays, total nights, total spent and last visit.

   ![Edit guest, History](../images/guests-07-edit-history.png)

6. Click **Update Guest**. **Delete Guest** removes the record after you confirm.

### 5. Verify a guest's ID

At check-in, compare the document with the record and click **Mark ID verified** on the check-in page ([Check-in](check-in.md)). Hoteli stores who verified it and when.

## What the system does

- The full name is built from first and last name each time you save.
- Duplicate email, phone or passport number is refused.
- At check-out the guest's total stays, nights, spend and last visit are recomputed.
- A blacklisted guest is blocked from new reservations, confirmation and check-in.

Every field and rule is in [Hotel Guest](../reference/hotel-guest.md).

## Verify

- Searching for the guest returns one row with the details you entered.
- After a stay, the profile shows the stay in **Stay History** and the totals have increased.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Phone number <n> already exists for another guest` | Open the existing guest instead. |
| `Email <address> already exists for another guest` | The same email belongs to another guest; use that record or a different email. |
| `Passport number <n> already exists for another guest` | The guest is already registered. |
| `First Name is required`, `Last Name is required`, `Email is required`, `Phone is required` | Fill the field. |
| `Passport Number is required` / `Passport Image is required` | Enter the number and upload the image. |
| `Invalid email address format` | Check the address for typing mistakes. |
