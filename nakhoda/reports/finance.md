---
title: Finance
order: 40
---

The Finance dashboard (route `/nakhoda/financial-intelligence`) reads your General Ledger, Payment Ledger and Asset register to show where the money is, how long customers and suppliers take to pay, and where cash is heading. It also absorbs the former Strategic Finance and Budget Variance pages: `/strategic-finance-intelligence` and `/budget-variance-intelligence` redirect here.

![Finance dashboard with net profit, revenue, liquid cash, receivables, payables and net profit by month](../images/finance-01-overview.png)

## Who uses it

Finance directors, accountants and credit controllers.

## Filters

| Control | Detail |
|---|---|
| Period | `FINANCE_DATE_RANGES`: **This Fiscal Year** (`fy`, from the Fiscal Year record, the default), MTD, QTD, YTD, TTM, and custom |
| Tab groups | **Actuals** and **Planning** |
| **Refresh** | See [Shared controls](shared-controls.md) |

The planning tabs are computed by background jobs. On a cold cache they show a warming state without blanking the actuals tabs. The three ledger-heavy tabs load from a separate endpoint only when one of them is opened.

## Actuals tabs

### Overview

Hero tiles: Net profit, Revenue, Liquid cash, Receivables, Payables. Each shows its change against the preceding period of equal length. Receivables, payables and liquid cash compare with 30 days earlier.

Charts: **Monthly net profit** (with change against the same month a year earlier), **Receivables and payables outstanding by age**, **Financial health** (score out of 100 with Liquidity, Profitability and Efficiency sub-scores), **Expenses by category** (Direct, Indirect, Other). **Needs attention** lists over-90-day receivables, 31 to 60 day receivables and gross margin.

**Financial health.** (`strategic_finance/summary.py`, `calculate_health_scores`.) Each sub-score starts from a base and is adjusted:

| Sub-score | Base | Adjustment |
|---|---|---|
| Liquidity | Runway: none or at least 12 months 90; at least 6, 70; at least 3, 50; otherwise 30 | Debt to equity under 0.5 adds 10 (cap 100); over 2 subtracts 20 |
| Profitability | Net margin: at least 20% 90; at least 10% 70; at least 5% 55; above 0 40; otherwise 20 | Return on equity at least 15% adds 10; under 5% subtracts 10 |
| Efficiency | Return on assets: at least 10% 85; at least 5% 65; at least 2% 50; otherwise 35 | Revenue growth at least 20% adds 10; negative subtracts 10 |

The overall word is Excellent (80 or more), Good (60 or more), Fair (40 or more) or Poor.

### Cash

Cash position, runway, monthly inflow, outflow and closing balance, where the cash is held, fixed deposits (placed, released, interest and implied yield), cash receipts and payments by party type, and large cash transactions in the last 30 days.

- **Runway** (`_runway`). Net burn is the ledger's net movement of the cash accounts over the last six complete months, divided by 6. Liquid cash is total cash less fixed deposits. No burn gives no runway. Liquid cash of zero or less with a burn gives 0 months. Otherwise runway is liquid cash divided by burn, to one decimal place.
- **Severity** (`cash_runway_severity`): critical if liquid cash is zero or less, or runway is under 3 months; high under 6; medium under 12; otherwise none.
- Footnote: "Closing balance is the running ledger balance at month end; negative balances are plotted below zero. PY is the same month a year earlier; ΔPY is actual less PY."

### Receivables and Payables

Receivables: total outstanding, overdue over 90 days, DSO, average overdue days, average invoice age, open invoices, ageing buckets, collections by month ("Receipts applied to invoices per month"; advances excluded) and top overdue customers.

Payables mirror this with DPO, and add liquid cash against bills due within 7 days (`_cash_adequacy_7d`), concentration, bills falling due soon, a payment schedule and top suppliers by outstanding.

**DSO and DPO** (`finance_days.py`, one function for every dashboard). Open invoice balance on the end date divided by average daily billing. Billing runs from the start date (default 90 days) to the last posted invoice on or before the end date. The window never starts before the first invoice. The balance today is the invoice `outstanding_amount` in base currency; a past date is rebuilt from the Payment Ledger Entry.

### Working capital

Cash conversion cycle (DSO plus days inventory outstanding minus DPO, shown as three cards), net working capital, current ratio, quick ratio, current assets and liabilities, and working capital and current ratio by month with 1.0 marked.

### Ratios

Computed over 90-day windows: gross margin (gross profit / revenue), net margin (net income / revenue), return on assets (net income / total assets, annualised), ROCE (EBIT / (total assets less current liabilities), annualised), current ratio (current assets / current liabilities), asset turnover and working capital turnover (revenue over assets or working capital, annualised), EBITDA margin and interest coverage.

### Cost structure

Cost ratios graded against your **ideal** and **risky** benchmarks (`cost_ratios._classify(value, ideal, risky, higher_is_better)`). Which accounts count as salary, marketing and so on comes from the keyword lists in settings, and fixed or variable behaviour comes from the cost-centre lists. Set these in [Finance and report settings](../workflows/finance-and-report-settings.md).

> **Code mismatch:** the Ratios and Cost structure tabs say "Benchmarks come from Insights Settings" and "Thresholds set in Insights Settings". The record is `Nakhoda Intelligence Settings`.

### Forex

Net forex exposure; foreign receivables and payables (long means net receivable, short means net payable); exposure by currency; at-risk invoices with days to due; realised forex gain or loss by month for the last 12 months.

## Planning tabs

| Tab | What it shows and how |
|---|---|
| Cash forecast | A 90-day projection by scenario. Optimistic and pessimistic move the base net daily flow by 20%. Includes expected receivable inflows and payable outflows. "FC: projection from the historical average daily flow and open receivables and payables." |
| 13-week cash flow | The current week plus 12. You set a minimum cash threshold; the tab lists "Weeks below threshold". AC covers closed weeks. FC projects from open receivables and payables, detected payroll and average operating expenses |
| Capital planning | Net book value by asset category, largest registered assets, ledger-only assets, scheduled depreciation for the next 12 months, capex year to date against prior year. Headline figures come from the ledger; categories and largest assets from the Asset register |
| Scenario analysis | A net profit sensitivity matrix (rows revenue change, columns expense change), a Monte Carlo of year-to-date net profit after tax (P5, P50, P95), loss probability, safety margin, break-even revenue and contribution margin. "Modelled outcomes, not ledger postings." |
| Period comparison | Month on month, quarter on quarter, year on year, for revenue, expenses and net profit. A "Partial period" flag, and key insights |
| Budget variance | Attention list, actual against budget by month (ΔPL is actual less budget), department and account variance, recommendations by priority, overall budget score, budget accuracy and variance control. "Actuals cover the budgeted account and cost-center pairs only." Needs an ERPNext Budget: the tab tells you to "Create a Budget in ERPNext" |
| Break-even overview | See below |

**Break-even** (`BreakevenEngine`). Revenue and total cost by revenue level. Break-even revenue is fixed costs divided by the contribution margin ratio, where cost behaviour comes from your fixed and variable cost centres. Also coverage, safety margin, the cash-flow break-even month, employee break-even by department (with no Salary Slips: "No Salary Slips are posted, so payroll cost, orders needed and coverage are not measured."), ROCE against your target and IRR from monthly cash flows. The engine is gated by read on Item and GL Entry (and Sales Order for employee break-even).

## Permissions

The page needs read on the ledger DocTypes; without it: "Ask an administrator for finance read access." Budget variance adds "You do not have permission to view budget variance data." and, when a section fails, "Some budget sections could not be computed:".

## Endpoints

`financial_intelligence(refresh, date_filter="12m")`, `train_financial_intelligence`, `get_financial_overview`, `get_cash_flow_analysis`, `get_receivables_analysis`, `get_payables_analysis`, `get_forex_exposure` and `get_finance_detail(metric, filters)` in `nakhoda.api.intelligence.financial`; strategic finance and break-even have their own modules (`strategic_finance.py`, `breakeven.py`).
