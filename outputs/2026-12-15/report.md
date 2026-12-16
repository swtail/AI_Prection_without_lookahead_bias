# Earnings forecasts and valuations - as of 2026-12-15 23:59:00-05:00

Firms analyzed: 6 (of 21 announcements; 8 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.84%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HEI | HEICO CORP | 24 | 1.77 | yes | 6.99 | 6.09 | 8.63 | 7.23 | 357.50 | 65.79 | 0.18 |
| NDSN | NORDSON CORP | 21 | 2.73 | no | 9.79 | 7.09 | 5.55 | 7.48 | 319.09 | 107.63 | 0.34 |
| WOR | WORTHINGTON ENTERPRISES, INC. | 19 | 0.87 | no | 3.72 | 2.34 | 2.23 | 2.76 | 54.30 | 29.82 | 0.55 |
| DRVN | Driven Brands Holdings Inc. | 33 | 0.21 | no | 0.43 | 0.63 | 0.86 | 0.64 | 10.68 | 8.52 | 0.80 |
| AVXL | ANAVEX LIFE SCIENCES CORP. | 13 | 0.08 | no | -0.07 | 0.00 | 0.00 | -0.02 | 0.59 | -3,486,198.41 | -5,946,099.96 |
| NEWT | NewtekOne, Inc. | 44 | 0.34 | no | 1.87 | 1.37 | 0.99 | 1.41 | 9.22 | 16.21 | 1.76 |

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
