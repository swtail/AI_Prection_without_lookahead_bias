# Earnings forecasts and valuations - as of 2026-11-20 23:59:00-05:00

Announcements (8-K Item 2.02) processed: 3  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.92%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BJ | BJ's Wholesale Club Holdings,  | 42.0 | 1.73 | yes | 5.37 | 4.86 | 4.19 | 4.81 | 104.82 | 79.80 | 0.76 |
| MATW | MATTHEWS INTERNATIONAL CORP | 19.0 | -0.62 | yes | -0.67 | -1.10 | -1.11 | -0.96 | 19.39 | 12.85 | 0.66 |

## Not forecast

- Moog Inc. (CIK 67887): error: '<=' not supported between instances of 'numpy.ndarray' and 'Timestamp'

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
