# Earnings forecasts and valuations - as of 2026-12-14 23:59:00-05:00

Firms analyzed: 5 (of 26 announcements; 8 in the Russell 3000 proxy)  
Panel training data through calendar quarter: 2026Q3  
10y Treasury 4.86%, Damodaran implied ERP 4.23%, real GDP growth (yoy, real-time vintage) 2.07%

## EPS forecasts (diluted, 10-year estimation window) and target prices

| Ticker | Name | FF48 | Last EPS | Release used | Firm 4Q | Firm+Ind 4Q | +Country 4Q | All 4Q | Price | Target (all) | V/P |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | ORACLE CORP | 34 | 1.56 | no | 6.19 | 7.31 | 7.44 | 6.98 | 98.60 | 47.80 | 0.48 |
| KMTS | KESTRA MEDICAL TECHNOLOGIES, L | 12 | -0.60 | no | -1.80 | -1.81 | -1.93 | -1.84 | 28.61 | 0.15 | 0.01 |
| PLAY | Dave & Buster's Entertainment, | 43 | -1.64 | no | -2.64 | -0.46 | -0.44 | -1.18 | 5.10 | 0.00 | 0.00 |
| ESOA | Energy Services of America COR | 18 | 0.10 | no | 0.44 | 0.39 | 0.17 | 0.33 | 8.07 | 6.24 | 0.77 |
| AIN | ALBANY INTERNATIONAL CORP /DE/ | 16 | 1.46 | no | 3.02 | 2.79 | 1.84 | 2.55 | 63.74 | 36.18 | 0.57 |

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
