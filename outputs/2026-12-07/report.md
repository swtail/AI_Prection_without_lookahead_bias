# Earnings forecasts and valuations - as of 2026-12-07 23:59:00-05:00

Firms analyzed: 2 (of 13 announcements; 6 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 5.01%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TOL | Toll Brothers, Inc. | 18 | 4.58 | yes | 12.94 | 12.80 | 8.37 | 11.37 | 144.64 | 157.23 | 1.09 |
| BKV | BKV Corp | 30 | 0.27 | no | 2.82 | 1.61 | 0.89 | 1.77 | 11.44 | 21.41 | 1.87 |

## Notes

- Values for firms with negative book equity are not computed (ROE-based models undefined).
- Residual income book growth is capped at long-run growth (steady-state payout).
- 5-year-window panel models (especially the country model) are estimated on a short, post-2020 sample and can extrapolate macro effects; compare with the 10-year window and analyst consensus in firm_summary.csv.

## Sources

- Nasdaq/Zacks earnings calendar (announcement dates) and analyst estimates
- SEC EDGAR XBRL companyfacts/frames/submissions, 8-K Item 2.02 text
- U.S. Treasury par yield curve
- Philadelphia Fed RTDSM (ROUTPUT, P)
- Damodaran implied ERP
- Kenneth French FF48 SIC definitions
- Nasdaq public quote API (daily close)

Files: `firm_summary.csv` (all variables), `eps_forecasts.csv` (by information set, window and horizon), `valuations.csv` (RIM, DCF, EP-RIM, composite, V/P), `run_meta.json`, `run_spec.json`.
