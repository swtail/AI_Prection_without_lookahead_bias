# Earnings forecasts and valuations - as of 2026-11-23 23:59:00-05:00

Announcements (8-K Item 2.02) processed: 15  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.92%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CRWD | CrowdStrike Holdings, Inc. | 34 | 0.02 | no | 0.41 | 0.34 | 0.37 | 0.37 | 208.97 | 7.43 | 0.04 |
| HPE | Hewlett Packard Enterprise Co | 35 | 1.26 | yes | 2.64 | 3.50 | 3.29 | 3.14 | 48.02 | 27.22 | 0.57 |
| A | AGILENT TECHNOLOGIES, INC. | 37 | 1.59 | yes | 5.06 | 3.20 | 1.70 | 3.32 | 176.04 | 39.37 | 0.22 |
| ZS | Zscaler, Inc. | 34 | -0.02 | no | -0.30 | -1.91 | -1.87 | -1.36 | 229.24 | 15.58 | 0.07 |
| ZM | Zoom Communications, Inc. | 34 | 1.05 | yes | 9.36 | 6.37 | 6.56 | 7.43 | 86.03 | 78.69 | 0.91 |
| SYM | Symbotic Inc. | 21 | 0.09 | no | 0.21 | 0.27 | 0.15 | 0.21 | 34.97 | 4.16 | 0.12 |
| J | JACOBS SOLUTIONS INC. | 18 | 1.40 | no | 3.56 | 3.64 | 2.31 | 3.17 | 157.53 | 66.79 | 0.42 |
| SMTC | SEMTECH CORP | 36 | 0.97 | yes | 0.29 |  |  | 0.29 | 104.13 | 3.64 | 0.03 |
| AMTM | Amentum Holdings, Inc. | 34 | 0.71 | yes | 1.95 | 1.86 | 1.93 | 1.92 | 20.65 | 52.00 | 2.52 |
| CMP | COMPASS MINERALS INTERNATIONAL | 28 | -0.19 | yes | -0.18 | -0.90 | -0.64 | -0.57 | 20.33 | 2.65 | 0.13 |
| FLNC | Fluence Energy, Inc. | 22 | -0.77 | no | -1.83 | -1.13 | -1.16 | -1.37 | 3.80 | 0.02 | 0.00 |
| VREX | Varex Imaging Corp | 36 | -0.14 | no | 0.02 | -1.28 | -1.40 | -0.89 | 18.15 | 9.77 | 0.54 |
| ALCO | ALICO, INC. | 46 | -0.44 | no | 0.18 | -0.82 | -0.86 | -0.50 | 35.18 | 9.51 | 0.27 |

## Not forecast

- PennantPark Floating Rate Capital Ltd. (CIK 1504619): insufficient EPS history in XBRL
- PENNANTPARK INVESTMENT CORP (CIK 1383414): insufficient EPS history in XBRL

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
