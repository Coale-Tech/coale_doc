---
title: Troubleshooting
order: 30
---

Find the symptom, check the cause, apply the fix. Each entry names the message, setting or log title you will see; the full list of messages is in [Error messages](error-messages.md) and the log titles are in [Logs](logs.md).

## Access and menus

### "You need one of these roles to do this: ..."

The user is signed in but holds none of the roles that the function accepts. Open the user in Desk and add a role from the list shown in the message (System Manager always passes). See [Roles and permissions](../getting-started/roles-and-permissions.md). If the user is not signed in the message is `Login required`.

### A staff member opens `/Hotel` and the sidebar is empty, or a page sends them back to the home page

The Hotel web app builds the menu from the role fields in **Restaurant Settings > User Roles Configuration**. The user's roles must include the role chosen there for their job (for example the *Receptionist Role* for the front desk). A user who holds only **Hotel Manager** passes the server role checks but has no section until the Manager Role field names a role they hold. Fix the fields in Restaurant Settings or add the role to the user, then sign out and in. See [Hotel web app](../getting-started/hotel-app-access.md).

### Event Bookings, Banquet Halls or the Reports group are missing from the sidebar

These entries are shown only to users with `all` access: the Manager Role of Restaurant Settings and System Manager. This is how the menu is defined in this release, not a permissions fault; the same pages can still be reached by address by users whose role allows them.

### `/Hotel` shows a blank page or a 404

The page is served from `hoteli/www/Hotel.html`, which the web app build creates. If the file or the built assets in `hoteli/public/Hotel` are missing, or the assets were not published to the site, rebuild with `yarn build` in `apps/hoteli/Hotel`, run `bench build --app hoteli`, clear the cache and restart ([Installation](../getting-started/installation.md)). After an upgrade the browser may keep an old copy of the application; reload the page twice, or clear the site data for the address (the app updates itself automatically in the background).

## Front desk

### "An active front desk shift is required to check in guests. Please open a shift first."

**Require Shift for Check-in** is on in Hotel Settings. The receptionist must open a front desk shift (a submitted POS Opening Entry marked as a front desk shift, status Open) before checking guests in or out. Either open the shift, or switch the setting off if your hotel does not use shifts. The message ends with *check out* when the guest is being checked out.

### "Previous POS session is still open. Please close it first."

A new shift or POS session cannot be opened while the same user's previous one is open. Close the old session first.

### "POS Closing Entry ... already exists for this shift."

Only one live closing entry is allowed per shift. Open the existing closing entry instead of creating a new one.

### Check-out is blocked: "Invoice ... has outstanding amount of ... Please process payment before checkout."

Check-out requires every non-corporate invoice of the stay to be submitted and paid (advance payments are applied first). Submit the draft invoice ("Invoice ... must be submitted before checkout (only corporate invoices can remain draft)") and record the payment, then check out again. Corporate invoices may stay unpaid.

### A room stays Occupied after the guest left

The check-out may have failed half way, or the reservation was cancelled without releasing the room. In Desk open **Hotel Settings**, go to **Room Maintenance**, press **Check for Stuck Rooms** and then **Release Stuck Rooms**: the rooms become Available and Dirty, so housekeeping picks them up. Each failure is logged as `release_stuck_rooms`. See the [Hotel Settings reference](../reference/hotel-settings.md#controller-behaviour).

### The room rate changed at noon on a day check-in

By design: a day check-in is charged the flat **Day Check-In Rate**; once the **Auto Extension Time** has passed and the guest has not checked out, the hourly job converts the reservation back to the normal room rate ([Scheduled jobs](scheduled-jobs.md#stay-extension)).

### Guests were extended without anyone asking

**Enable Auto Extension** is on: from the **Auto Extension Time** the scheduler extends every checked-in reservation whose departure date is today. Switch the setting off in Hotel Settings if you do not want it.

### Key cards cannot be encoded

Check that **Enable Key Card System** is on, that **Hotel Card ID** is the 8-character identifier of your lock system, and that **Card Bridge URL** points to the card bridge program running on the computer that has the USB reader. The default is `http://127.0.0.1:5000`, which only works from the same computer as the browser.

## Restaurant and printing

### "Table ... is already occupied. Please free the table first or add items to existing order."

A restaurant table can hold one open order. Add the items to the existing order, or free the table. A table that is booked for the time shows `Table ... is already reserved for ... at ...`.

### Kitchen and bar screens do not update by themselves

The screens receive new orders through real-time events. Make sure the site's socket.io service is running (it is part of `bench start` and of the production supervisor set) and that the browser was not blocked from the socket port by a proxy. Reload the screen to resynchronise.

### "You need to install pycups to use this feature!"

Server-side printing of kitchen tickets, bar tickets, material requests and stock entries needs `pycups`, which in turn needs the CUPS headers on the server. Install CUPS and reinstall the app's Python requirements. The printer itself is chosen in a **Network Printer Settings** record (server address, port and printer name).

### "This invoice has been merged into another invoice and cannot be submitted."

The invoice was merged into another restaurant bill. Submit the merged invoice instead.

## Payments and integrations

### "M-Pesa payments require the frappe_mpsa_payments app to be installed"

Mobile-money reconciliation needs the `frappe_mpsa_payments` app on the site. Install it, or do not use the M-Pesa functions. Everything else in Hoteli works without it.

### An M-Pesa payment is not offered for allocation

With **Enable M-Pesa Expiry Check** on, payments older than **M-Pesa Expiry Days** are treated as expired in the payment dialogs. Raise the number of days or switch the check off in Hotel Settings.

### Invoices are not sent to KRA eTIMS

Signing is done by the `tax_integration` app, not by Hoteli. Check its **Tax Integration Settings** and the **KRA Device Logs** it keeps. Hoteli only reads the pricing mode (Tax Inclusive by default) from those settings when it builds invoice taxes.

## Housekeeping

### No housekeeping tasks are created in the morning

The job acts once a day, on the first hourly run at or after the **Daily Task Creation Time**. Check that **Auto Create Daily Tasks** is on in [Housekeeping Settings](../reference/housekeeping-settings.md), that the scheduler is enabled, and look at **Scheduled Job Log** for `create_daily_housekeeping_tasks`. A cleared cache only causes one extra pass; it does not create duplicates.

### Supervisors receive no verification reminder

The reminder is sent once a day, to enabled users with the **Hotel Manager** role, only when **Enable Supervisor Verification** is on and a task has been *Pending Verification* for longer than **Verification Reminder Hours**.

## Reports and e-mail

### The Daily Operations Report e-mail did not arrive

1. In Hotel Settings, **Send Daily Report Email** must be on and **Daily Report Recipients** must contain at least one address; otherwise the job ends silently.
2. The e-mail is sent at 04:00 and contains the *previous* day's report; the report itself is built at 23:00.
3. The site needs a working outgoing **Email Account**.
4. Look in the **Error Log** for `Daily Report Email Failed`, `Daily Report Generation Failed` or `Daily Report Duplicate`.

### The "Daily Report Send Time" setting has no effect

The e-mail job runs at the fixed time 04:00; the field is only stored. See [Scheduled jobs](scheduled-jobs.md#daily-operations-report).

## Scheduler

### None of the scheduled jobs run

Check that the scheduler is enabled (`bench --site <site> scheduler status`), that a worker is running, and that the site is not in maintenance mode or paused for a migration. A site in maintenance mode answers every request with a page saying the site is unavailable.

## Related pages

- [Error messages](error-messages.md)
- [Logs](logs.md)
- [Scheduled jobs](scheduled-jobs.md)
- [APIs and integrations](apis.md)
