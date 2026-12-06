---
title: Web app on phones and tablets
order: 430
---

Use the Coale Fleet web app in a phone or tablet browser: what the layout does at each width and which screens are practical on a small display.

## Before you start

Sign in at `https://<your-site>/coale-fleet` as described in [Web app guide](spa-guide.md). The same app serves every screen size; there is no separate mobile build. For the native-app API see [Mobile app and offline sync](mobile-offline-sync.md).

## Phone (390 px wide)

The layout switches to its narrow mode below the 768 px breakpoint. The sidebar shows as a narrow icon rail, and a **Toggle sidebar** button (hamburger) appears at the top left. Pressing it opens the sidebar as a 240 px drawer over a dark overlay; pressing the overlay closes it.

![Home page on a phone, scrolled to Recent Trips and Quick Actions, cards in one column](../images/mobile-spa-01-home-phone.png)

![Sidebar drawer open on a phone with the full list of menu entries](../images/mobile-spa-02-menu-phone.png)

The home cards and lists stack in one column. Live Tracking shows the same tabs as on a desktop, with the stat cards stacked.

![Live Tracking on a phone showing the four stat cards stacked](../images/mobile-spa-03-live-tracking-phone.png)

The icon rail is 48 px wide and sits at the left edge of the page. The phone screenshots on this page are taken without the rail so that the full content is visible; the drawer screenshot shows the full menu.

## Tablet (768 px wide)

At 768 px the full sidebar stays open and the page content uses the remaining width.

![Home page on a tablet with the full sidebar, showing Recent Trips and Quick Actions](../images/mobile-spa-04-home-tablet.png)

Use **Collapse** at the bottom of the sidebar to fold it to its icon rail and give the page more width. The screenshot below shows Live Tracking in that state: the four stat cards share the narrower width and use short labels.

![Live Tracking stat cards and tabs on a tablet with the sidebar folded to icons](../images/mobile-spa-05-live-tracking-tablet.png)

## Tips

- Use landscape orientation on a phone for the Trip Reports tables.
- The Live Tracking map needs a Google Maps key; see [Live tracking](live-tracking.md).
- Pull the data again with **Refresh**; the app does not store pages for offline use.

> **Unverified:** a physical phone or tablet was not used. The screenshots come from a desktop browser resized to 390 by 844 and 768 by 1024 pixels, so touch gestures and on-screen keyboard behaviour were not observed.

## See also

- [Web app guide](spa-guide.md)
- [Live tracking](live-tracking.md)
- [Mobile app and offline sync](mobile-offline-sync.md)
- [Frontend access](../getting-started/frontend-access.md)
