# Earnings forecasts and valuations - as of 2026-12-10 23:59:00-05:00

Firms analyzed: 12 (of 36 announcements; 13 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.93%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| COST | COSTCO WHOLESALE CORP /NEW | 42 | 4.50 | yes | 19.06 | 16.82 | 12.90 | 16.26 | 1,066.32 | 230.34 | 0.22 |
| CIEN | CIENA CORP | 36 | 1.47 | yes | 5.42 | 4.43 | 4.25 | 4.70 | 233.57 | 38.15 | 0.16 |
| PL | Planet Labs PBC | 36 | -0.05 | no | -0.90 | -0.64 | -0.65 | -0.73 | 12.36 | 0.08 | 0.01 |
| UEC | URANIUM ENERGY CORP | 28 | -0.12 | no | -0.40 | -0.43 | -0.33 | -0.39 | 5.05 | 0.97 | 0.19 |
| RH | RH | 42 | -0.41 | no | 3.57 | 2.40 | 2.25 | 2.74 | 83.29 | 17.50 | 0.21 |
| MITK | MITEK SYSTEMS INC | 35 | 0.07 | no | 0.42 | 0.44 | 0.40 | 0.42 | 16.60 | 6.90 | 0.42 |
| NX | Quanex Building Products CORP | 19 | 0.52 | yes | 0.89 | 1.27 | 1.47 | 1.21 | 16.87 | 19.70 | 1.17 |
| LOVE | Lovesac Co | 42 | -0.93 | no | 1.23 | -2.32 | -2.66 | -1.25 | 5.83 | 6.85 | 1.17 |
| HUCK | Huckleberry.ai, Inc. | 34 | -0.21 | no | 3.64 |  |  | 3.64 | 3.15 |  |  |
| LAKE | LAKELAND INDUSTRIES INC | 12 | -0.27 | no | -1.08 | -2.69 | -3.33 | -2.37 | 7.92 | 2.88 | 0.36 |
| CMTL | COMTECH TELECOMMUNICATIONS COR | 36 | -0.67 | no | -2.12 | -0.44 | -0.44 | -1.00 | 0.99 | 0.00 | 0.00 |
| BZAI | Blaize Holdings, Inc. | 36 | -0.21 | no | 0.52 | -0.31 | -0.31 | -0.03 | 0.12 | 0.34 | 2.78 |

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
