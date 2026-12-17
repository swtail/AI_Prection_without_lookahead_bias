# Earnings forecasts and valuations - as of 2026-12-16 23:59:00-05:00

Firms analyzed: 5 (of 21 announcements; 6 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.90%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JBL | JABIL INC | 36 | 0.30 | yes | 8.65 | 4.34 | 4.19 | 5.73 | 287.42 | 41.54 | 0.14 |
| LEN | LENNAR CORP /NEW/ | 18 | 0.06 | yes | 2.23 | 4.96 | 0.82 | 2.67 | 69.93 | 85.81 | 1.23 |
| TTC | TORO CO | 21 | 1.01 | no | 3.96 | 2.56 | 2.05 | 2.86 | 95.81 | 32.25 | 0.34 |
| ABM | ABM INDUSTRIES INC /DE/ | 34 | 1.11 | yes | 3.14 | 3.39 | 3.59 | 3.37 | 51.19 | 68.35 | 1.34 |
| MLKN | MILLERKNOLL, INC. | 38 | 0.30 | yes | 1.25 | 0.50 | -0.54 | 0.41 | 16.55 | 17.37 | 1.05 |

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
