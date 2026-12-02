import json

import pandas as pd

from earnings.export import export
from earnings.report import write_report


def _meta(d):
    (d / "run_meta.json").write_text(json.dumps({
        "as_of": "2026-11-27 23:59:00-05:00", "n_announcements": 0, "n_announcements_all": 12,
        "n_in_r3000_proxy": 0, "train_end_quarter": "2026Q3", "macro": {}, "sources": ["SEC EDGAR"]}))


def test_zero_firm_day_writes_report_and_exports(tmp_path):
    d = tmp_path / "2026-11-27"
    d.mkdir()
    _meta(d)
    for name in ("firm_summary.csv", "eps_forecasts.csv", "valuations.csv"):
        (d / name).write_text("")  # what an old run wrote: no columns at all
    report = write_report(d).read_text()
    assert "No firms in the sample today" in report
    files = export(d, tmp_path / "upload")
    assert any(p.name.endswith("_report.md") for p in files)


def test_header_only_csvs(tmp_path):
    d = tmp_path / "2026-11-27"
    d.mkdir()
    _meta(d)
    pd.DataFrame(columns=["cik", "ticker", "status"]).to_csv(d / "firm_summary.csv", index=False)
    pd.DataFrame(columns=["ticker", "info_set", "window_years", "horizon_q", "eps", "period_end_est"]) \
        .to_csv(d / "eps_forecasts.csv", index=False)
    pd.DataFrame(columns=["ticker", "info_set", "window_years"]).to_csv(d / "valuations.csv", index=False)
    assert "No firms" in write_report(d).read_text()
    export(d, tmp_path / "upload")
