# Earnings forecasts and valuations - as of 2026-12-08 23:59:00-05:00

Firms analyzed: 25 (of 44 announcements; 26 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 5.01%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SNPS | SYNOPSYS INC | 34 | 0.84 | yes | 4.91 | 10.01 | 11.56 | 8.83 | 419.81 | 182.53 | 0.43 |
| AZO | AUTOZONE INC | 42 | 37.51 | yes | 142.85 |  |  | 142.85 | 3,018.95 |  |  |
| CASY | CASEYS GENERAL STORES INC | 42 | 5.95 | no | 21.21 | 20.87 | 16.92 | 19.67 | 720.50 | 360.07 | 0.50 |
| SAIL | SailPoint, Inc. | 34 | -0.09 | no | 3.13 | -1.51 | -1.42 | 0.07 | 26.19 | 14.61 | 0.56 |
| GME | GameStop Corp. | 42 | 0.06 | no | 0.59 | 1.51 | 1.08 | 1.06 | 25.41 | 19.46 | 0.77 |
| NAVN | Navan, Inc. | 34 | -0.04 | yes | 5.34 | -0.74 | -0.69 | 1.30 | 28.75 | 11.89 | 0.41 |
| CNM | Core & Main, Inc. | 41 | 0.77 | no | 2.41 | 1.79 | 1.08 | 1.76 | 40.01 | 19.57 | 0.49 |
| OLLI | Ollie's Bargain Outlet Holding | 42 | 0.80 | no | 4.28 | 4.09 | 3.04 | 3.80 | 92.87 | 109.81 | 1.18 |
| BRZE | Braze, Inc. | 34 | -0.24 | no | -0.83 | -1.14 | -1.10 | -1.02 | 46.64 | 3.10 | 0.07 |
| AVAV | AeroVironment Inc | 24 | 0.25 | yes | -2.67 | 4.36 | 11.00 | 4.23 | 104.64 | 84.90 | 0.81 |
| KFY | KORN FERRY | 34 | 0.80 | yes | 4.56 | 4.04 | 4.41 | 4.34 | 73.16 | 57.07 | 0.78 |
| ASO | Academy Sports & Outdoors, Inc | 42 | 1.18 | no | 6.31 | 5.37 | 4.21 | 5.30 | 60.19 | 89.50 | 1.49 |
| THO | THOR INDUSTRIES INC | 23 | 0.03 | yes | 2.86 | 3.23 | 3.46 | 3.18 | 68.08 | 72.74 | 1.07 |
| UNFI | UNITED NATURAL FOODS INC | 41 | 0.82 | no | 1.49 | 2.57 | 0.99 | 1.69 | 55.39 | 30.74 | 0.56 |
| WLY | JOHN WILEY & SONS, INC. | 8 | 0.80 | yes | 3.07 | 1.59 | 2.66 | 2.44 | 53.32 | 29.94 | 0.56 |
| DRVN | Driven Brands Holdings Inc. | 33 | 0.21 | no | 0.43 | 0.63 | 0.96 | 0.67 | 11.06 | 8.18 | 0.74 |
| GIII | G III APPAREL GROUP LTD /DE/ | 10 | 0.92 | yes | 2.11 | 2.08 | 0.97 | 1.72 | 28.15 | 40.32 | 1.43 |
| YEXT | Yext, Inc. | 34 | 0.11 | yes | 0.40 | 0.23 | 0.24 | 0.29 | 8.80 | 1.88 | 0.21 |
| WOOF | Petco Health & Wellness Compan | 42 | 0.13 | no | -0.15 | 0.33 | 0.13 | 0.10 | 2.37 | 5.62 | 2.37 |
| MAMA | Mama's Creations, Inc. | 2 | -0.03 | no | 0.12 | -0.25 | -0.26 | -0.13 | 11.88 | 3.51 | 0.30 |
| BNED | Barnes & Noble Education, Inc. | 42 | -0.37 | no | 0.64 | -1.28 | -1.58 | -0.74 | 13.53 | 8.92 | 0.66 |
| ESOA | Energy Services of America COR | 18 | 0.18 | no | 0.55 | 0.40 | 0.21 | 0.39 | 8.18 | 6.16 | 0.75 |
| AVXL | ANAVEX LIFE SCIENCES CORP. | 13 | 0.08 | no | -0.07 | 0.00 | 0.00 | -0.02 | 0.72 | -3,666,392.81 | -5,090,091.37 |
| BR | BROADRIDGE FINANCIAL SOLUTIONS | 34 | 0.83 | no | 9.08 | 4.40 | 4.62 | 6.03 | 196.54 | 56.65 | 0.29 |

## Not forecast

- BRADY CORP (CIK 746598): insufficient EPS history in XBRL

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
