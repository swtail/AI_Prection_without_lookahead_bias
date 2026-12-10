# Earnings forecasts and valuations - as of 2026-12-09 23:59:00-05:00

Firms analyzed: 13 (of 41 announcements; 16 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.92%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AVGO | Broadcom Inc. | 36 | 3.22 | yes | 9.60 | 7.65 | 7.45 | 8.23 | 316.37 | 55.11 | 0.17 |
| ADBE | ADOBE INC. | 34 | 4.80 | yes | 18.26 | 12.11 | 12.39 | 14.25 | 208.10 | 95.85 | 0.46 |
| CHWY | Chewy, Inc. | 42 | 0.19 | no | 0.75 | 0.47 | 0.44 | 0.55 | 26.38 | 3.73 | 0.14 |
| CPB | CAMPBELL'S Co | 2 | 0.30 | no | 1.32 | 1.11 | 1.05 | 1.16 | 21.83 | 25.19 | 1.15 |
| MTN | VAIL RESORTS INC | 7 | -5.83 | no | 3.60 | 1.45 | 1.32 | 2.12 | 137.15 |  |  |
| PLAB | PHOTRONICS INC | 36 | 0.49 | no | 2.84 | 2.08 | 1.80 | 2.24 | 19.50 | 28.63 | 1.47 |
| DAKT | DAKTRONICS INC /SD/ | 48 | -0.01 | no | 0.48 | -0.11 | -0.11 | 0.08 | 16.74 | 3.79 | 0.23 |
| MEI | METHODE ELECTRONICS INC | 36 | -0.59 | no | -1.44 | -2.79 | -2.93 | -2.39 | 10.17 | 6.23 | 0.61 |
| OXM | OXFORD INDUSTRIES INC | 10 | -1.61 | yes | 2.29 | 0.47 | -0.91 | 0.61 | 21.74 | 31.78 | 1.46 |
| JILL | J.Jill, Inc. | 10 | 0.57 | no | 1.13 | 1.78 | 1.43 | 1.45 | 13.46 | 18.52 | 1.38 |
| JACK | JACK IN THE BOX INC | 43 | 0.18 | no | 2.01 |  |  | 2.01 | 12.33 |  |  |
| USAU | U.S. GOLD CORP. | 28 | -0.28 | no | -1.49 | -0.89 | -0.81 | -1.06 | 8.89 | 0.32 | 0.04 |
| SPWH | SPORTSMAN'S WAREHOUSE HOLDINGS | 42 | 0.16 | no | -1.03 | -0.04 | -0.18 | -0.42 | 1.63 | 8.44 | 5.18 |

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
