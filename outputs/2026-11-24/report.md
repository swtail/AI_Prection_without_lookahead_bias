# Earnings forecasts and valuations - as of 2026-11-24 23:59:00-05:00

Announcements (8-K Item 2.02) processed: 21  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.91%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DELL | Dell Technologies Inc. | 35 | 6.34 | no | 17.51 |  |  | 17.51 | 295.28 |  |  |
| ADI | ANALOG DEVICES INC | 36 | 3.38 | no | 11.61 | 9.59 | 8.95 | 10.05 | 312.95 | 105.58 | 0.34 |
| ADSK | Autodesk, Inc. | 34 | 2.68 | yes | 8.83 | 6.39 | 6.51 | 7.24 | 255.70 | 51.74 | 0.20 |
| WDAY | Workday, Inc. | 34 | 0.96 | no | 4.59 | 3.46 | 3.61 | 3.89 | 179.23 | 49.90 | 0.28 |
| HPQ | HP INC | 35 | 0.71 | no | 2.71 |  |  | 2.71 | 27.94 |  |  |
| BBY | BEST BUY CO INC | 42 | 1.66 | yes | 6.90 | 5.46 | 4.90 | 5.75 | 99.62 | 47.21 | 0.47 |
| BURL | Burlington Stores, Inc. | 42 | 1.67 | no | 9.72 | 9.07 | 7.80 | 8.86 | 244.34 | 76.15 | 0.31 |
| DKS | DICK'S SPORTING GOODS, INC. | 42 | 1.87 | yes | 10.87 | 8.96 | 6.74 | 8.86 | 153.17 | 150.10 | 0.98 |
| SJM | J M SMUCKER Co | 2 | 2.32 | no | 1.41 | 5.77 | 5.47 | 4.22 | 130.85 | 92.19 | 0.70 |
| NTNX | Nutanix, Inc. | 34 | 0.21 | yes | 5.58 | 118.85 | 132.34 | 85.59 | 54.59 | 3,128.13 | 57.30 |
| ANF | ABERCROMBIE & FITCH CO /DE/ | 42 | 0.40 | yes | 9.34 | 6.09 | 4.96 | 6.80 | 168.10 | 82.52 | 0.49 |
| URBN | URBAN OUTFITTERS INC | 42 | 2.78 | no | 6.74 | 7.33 | 5.54 | 6.54 | 85.58 | 76.17 | 0.89 |
| DY | DYCOM INDUSTRIES INC | 18 | 3.19 | no | 10.63 | 10.44 | 7.03 | 9.37 | 179.01 | 105.58 | 0.59 |
| KSS | KOHLS Corp | 42 | 2.15 | yes | 3.90 | 5.43 | 4.13 | 4.49 | 25.33 | 61.49 | 2.43 |
| AMBA | AMBARELLA INC | 36 | -0.15 | no | -1.13 | -1.87 | -2.03 | -1.68 | 44.47 | 3.86 | 0.09 |
| CLSK | CLEANSPARK, INC. | 44 | 0.00 | no | -0.99 | -0.55 | -0.61 | -0.72 | 5.12 | 0.30 | 0.06 |
| GDRX | GoodRx Holdings, Inc. | 34 | 0.05 | no | 0.06 | 0.18 | 0.19 | 0.14 | 3.00 | 2.09 | 0.70 |
| MOV | MOVADO GROUP INC | 9 | 0.56 | no | 1.71 | 1.47 | -0.63 | 0.85 | 28.01 | 26.71 | 0.95 |
| TITN | Titan Machinery Inc. | 42 | 0.05 | yes | -2.30 | 0.15 | -0.67 | -0.94 | 20.38 | 24.71 | 1.21 |
| EMBC | Embecta Corp. | 12 | 1.17 | yes | 2.66 |  |  | 2.66 | 8.08 |  |  |
| SHOE | SHOE STATION GROUP INC | 42 | -0.46 | yes | -0.26 | -4.15 | -4.83 | -3.08 | 11.58 | 17.91 | 1.55 |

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
