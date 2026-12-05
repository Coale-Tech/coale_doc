---
title: Risk Heatmap
order: 110
---

The Risk Heatmap is a Desk page that plots the risks recorded on your [Risk Assessment](../reference/risk-assessment.md) registers on a 5 by 5 grid of impact against likelihood. Each cell shows how many risks fall there and names a few of them, and the cell colour shows how severe that combination is. Risk Managers, Audit Managers, the Chief Audit Executive, Auditors and Audit Committee Members use it to see where risk is concentrated. Unlike the other pages in this section it is a page and not a report, so it has no columns, **Menu** or export.

![Risk Heatmap page showing a 5 by 5 grid of impact against likelihood with risk counts per cell](../images/risk-heatmap-01-page.png)

## Who can open it

- Roles on the page: Audit Manager, Chief Audit Executive, Risk Manager, Auditor and Audit Committee Member.
- Page name `risk-heatmap` (module Mkaguzi). Open it at `/desk/risk-heatmap`.
- The page is not a shortcut or link on any of the shipped workspaces, so add a shortcut yourself if your team needs one.
- The data comes from the whitelisted method `mkaguzi.api.risk.get_heatmap_data`.

## Controls

| Control | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Fiscal Year | `fiscal_year` | Link to Fiscal Year (page toolbar) | blank | Limits the plot to Risk Assessments for that fiscal year. Changing it reloads the grid. Blank plots all years. |

## Layout

| Part | Content |
|---|---|
| Header line | `<total> risks plotted`, then counts of `Critical`, `High`, `Medium` and `Low` risks. |
| Grid columns | Likelihood: Rare, Unlikely, Possible, Likely, Almost Certain (scores 1 to 5, left to right). |
| Grid rows | Impact: Insignificant, Minor, Moderate, Major, Catastrophic, with the highest impact at the top. |
| Cell | The number of risks, up to three risk titles (shortened to 28 characters) that link to the Risk Assessment, and `+N more` when there are more than three. |
| Legend | Low (1-3), Medium (4-8), High (9-15), Critical (16-25). |

Click a cell that has risks to open a dialog titled `<impact> × <likelihood>`. It has the columns Risk, Category, Rating and Score for every risk in that cell.

## How the numbers are calculated

- The plotted items are the rows of the **Risk Register** table (the Risk Assessment Register child table) of [Risk Assessments](../reference/risk-assessment.md) that are not cancelled, optionally limited to the chosen fiscal year. The status of the assessment does not matter.
- A row is placed by its Likelihood Score (column) and Impact Score (row), each a whole number from 1 to 5. A row whose likelihood or impact score is missing or outside 1 to 5 is skipped: it is not plotted and not counted in the total.
- The score shown for a risk is its Inherent Risk Score when filled, otherwise likelihood multiplied by impact. The rating shown is the row's Inherent Risk Rating.
- The header counts classify each plotted risk by the product of its two scores: 16 or more Critical, 9 or more High, 4 or more Medium, otherwise Low.
- Cell colour comes from the position of the cell, not from its contents: the product of the likelihood number and the impact number, with the same thresholds. Low is light green, Medium light yellow, High light orange and Critical light red, with matching dark-theme colours. Empty cells keep their position colour and show no count.
- The page does not use the colour values stored in the **Risk Heat Map Data** field of the Risk Assessment.
- **Messages:** while loading the page shows a spinner and `Loading…`. A failed request shows `Failed to load heatmap data. Please try again.` and a network failure shows `Network error. Please refresh.`
- **Empty state:** when no Risk Assessment matches, the header reads `0 risks plotted` and the grid has no filled cells.

## Export and printing

The page has no export, print or PDF action of its own. Use the browser's print function or a screenshot if you need a copy. For a table you can export, open the [Risk Assessment](../reference/risk-assessment.md) list view and use **Menu** > **Export**.

## Dashboard chart

The **Risk and Compliance** workspace shows a dashboard chart named **Risk by Rating**. It is a donut chart that counts Risk Assessment records by Overall Risk Rating for the last year. It is a separate view from the heatmap page and does not read the Risk Register rows. See [Number cards and charts](../administration/number-cards-and-charts.md).

## Related pages

- [Risk Assessment](../reference/risk-assessment.md)
- [Risk Appetite Framework](../reference/risk-appetite-framework.md)
- [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md)
- [Risk appetite and indicators](../workflows/risk-appetite-and-indicators.md)
