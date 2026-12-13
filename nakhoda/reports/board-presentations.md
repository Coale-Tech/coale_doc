---
title: Board presentations
order: 160
---

Board presentations turn the data of one dashboard into a slide deck you can step through full screen. The route is `/nakhoda/board-presentation`; there is no sidebar entry, so open it by address.

## Who uses it

Finance directors and executives preparing a board pack.

## Generate a deck

1. Open `/nakhoda/board-presentation` and choose the dashboard and the presentation type.
2. The page shows "Generating board-ready presentation". If it fails: "Failed to generate presentation". With nothing yet: "No presentation generated".
3. Step through with **Previous slide** and **Next slide**, use **Sections** or the slide navigation to jump, and **Exit fullscreen** to leave.

| Presentation type | Contents |
|---|---|
| `executive` | Key messages per section |
| `detailed` | Executive slides plus a departmental table and a plan-versus-actual chart where the data has them |
| `comparison` | **Comparison to target** |

`generate_presentation_data(dashboard_type, dashboard_data, presentation_type="executive")` in `nakhoda.api.intelligence.general` builds the slides in `intelligence/presentation_service.py`. It needs read on Sales Invoice. The slides are built from the data the page supplies (what you can see), not by re-reading the ledger. Each slide carries a key message, an agenda, who, what and when, and a source.

## Export

The export dialog has four checkboxes: **Include charts and visualizations**, **Include data tables**, **Include recommendations**, **Include company branding**.

| Format | Status |
|---|---|
| PowerPoint (.pptx) | Marked "Coming soon" and disabled. `export_presentation_powerpoint` returns `download_ready: False`; no pptx file is produced |
| PDF Document (.pdf) | The page calls `export_presentation_pdf`, which returns a structured envelope. Whether a real PDF file results was not verified |
| Web Page (.html) | Generated in the browser |
| JSON Data (.json) | Generated in the browser |

When a format cannot produce a file the page says: "This export format is not yet available as a downloadable file. Use JSON to get the underlying presentation data."

> **Unverified:** whether the PDF export returns a PDF binary; the checkboxes are accepted as `export_options` but the code does not apply them.

## Related

The emailed, scheduled report is a different feature: see [Executive reports](../workflows/executive-reports.md).
