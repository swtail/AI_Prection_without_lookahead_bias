# Earnings forecasts and valuations - as of 2026-12-01 23:59:00-05:00

Firms analyzed: 16 (of 29 announcements; 19 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury %, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MRVL | Marvell Technology, Inc. | 36 | 0.75 | no | 1.38 | 2.24 | 1.13 | 1.58 | 153.67 | 19.76 | 0.13 |
| OKTA | Okta, Inc. | 34 | 0.69 | yes | 2.47 | 3.12 | 2.46 | 2.68 | 206.28 | 85.84 | 0.42 |
| NTAP | NetApp, Inc. | 35 | 2.27 | no | 7.42 | 8.35 | 7.44 | 7.73 | 179.74 | 46.61 | 0.26 |
| CPRT | COPART INC | 42 | 0.35 | no | 1.58 | 1.32 | 0.84 | 1.25 | 30.23 | 27.56 | 0.91 |
| MDB | MongoDB, Inc. | 34 | 0.74 | no | 1.74 | 2.81 | 2.20 | 2.25 | 336.00 | 38.85 | 0.12 |
| GTLB | Gitlab Inc. | 34 | -0.12 | yes | -0.26 | -0.84 | -0.91 | -0.67 | 47.57 | 5.08 | 0.11 |
| HQY | HEALTHEQUITY, INC. | 34 | 0.86 | no | 3.21 | 2.75 | 2.34 | 2.77 | 94.27 | 84.92 | 0.90 |
| BOX | BOX INC | 34 | 0.09 | no | 0.78 |  |  | 0.78 | 45.67 |  |  |
| ASAN | Asana, Inc. | 34 | -0.14 | no | -0.37 | -0.26 | -0.26 | -0.30 | 9.63 | 0.02 | 0.00 |
| NCNO | nCino, Inc. | 34 | 0.06 | no | 0.30 | 0.57 | 0.42 | 0.43 | 20.19 | 15.01 | 0.74 |
| VSTS | Vestis Corp | 41 | 0.12 | no | 0.03 | 0.36 | 0.37 | 0.25 | 15.78 | 7.81 | 0.50 |
| OOMA | OOMA INC | 34 | 0.13 | yes | 0.48 | 0.42 | 0.36 | 0.42 | 18.06 | 7.04 | 0.39 |
| CRNC | Cerence Inc. | 34 | 0.05 | no | -0.86 | 0.21 | 0.15 | -0.17 | 7.16 | 1.75 | 0.24 |
| DCI | DONALDSON Co INC | 21 | 1.07 | yes | 3.92 | 2.84 | 1.98 | 2.91 | 85.51 | 37.66 | 0.44 |
| NNE | Nano Nuclear Energy Inc. | 31 | -0.26 | no | -0.84 | -0.59 | -0.78 | -0.74 | 10.55 | 1.97 | 0.19 |
| TREX | TREX CO INC | 17 | 0.52 | no | 1.77 | 1.56 | 1.64 | 1.65 | 53.92 | 19.49 | 0.36 |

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
