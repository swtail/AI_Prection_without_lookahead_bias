# Earnings forecasts and valuations - as of 2026-12-02 23:59:00-05:00

Firms analyzed: 12 (of 43 announcements; 12 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury %, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CRM | Salesforce, Inc. | 34 | 0.45 | yes | 8.25 | 5.37 | 4.57 | 6.06 | 192.37 | 92.44 | 0.48 |
| SNOW | Snowflake Inc. | 34 | -0.55 | no | -2.68 | -2.21 | -2.28 | -2.39 | 298.75 | 1.59 | 0.01 |
| FIVE | FIVE BELOW, INC | 42 | 1.55 | yes | 12.18 | 9.31 | 7.77 | 9.76 | 207.26 | 148.49 | 0.72 |
| DCI | DONALDSON Co INC | 21 | 1.07 | no | 3.92 | 2.98 | 2.09 | 2.99 | 90.87 | 39.44 | 0.43 |
| M | Macy's, Inc. | 42 | 0.06 | no | 2.29 | 1.98 | 1.41 | 1.90 | 20.97 | 31.81 | 1.52 |
| AEO | AMERICAN EAGLE OUTFITTERS INC | 42 | 0.79 | no | 1.75 | 2.10 | 1.58 | 1.81 | 21.01 | 27.08 | 1.29 |
| BLBD | Blue Bird Corp | 23 | 1.34 | no | 8.85 | 8.21 | 7.82 | 8.29 | 57.77 | 67.06 | 1.16 |
| AI | C3.ai, Inc. | 34 | -0.52 | yes | -2.81 | -1.74 | -1.79 | -2.12 | 10.97 | 0.40 | 0.04 |
| CBRL | CRACKER BARREL OLD COUNTRY STO | 43 | 0.53 | no | 2.87 | 1.69 | -3.00 | 0.52 | 75.78 | 23.69 | 0.31 |
| CXM | Sprinklr, Inc. | 34 | 0.03 | yes | 0.17 | 0.17 | 0.13 | 0.15 | 6.36 | 4.20 | 0.66 |
| PHR | Phreesia, Inc. | 34 | 0.03 | no | -0.07 | 0.36 | 0.25 | 0.18 | 12.50 | 9.59 | 0.77 |
| MEI | METHODE ELECTRONICS INC | 36 | -0.32 | no | -1.09 | -2.44 | -3.34 | -2.29 | 11.74 | 8.55 | 0.73 |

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
