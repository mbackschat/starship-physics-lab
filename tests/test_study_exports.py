"""Standalone comparisons must carry the context supplied interactively in the app."""

import runpy
from pathlib import Path

import labbook

ROOT = Path(__file__).resolve().parents[1]


def test_fleet_summary_retains_orbit_and_recovery_without_app_details(tmp_path, monkeypatch):
    monkeypatch.setattr(labbook, "beside", lambda _: tmp_path)
    runpy.run_path(str(ROOT / "studies" / "fleet-comparison" / "run.py"))
    summary = (tmp_path / "fleet.md").read_text()
    assert "Claim reference orbit" in summary
    assert "Model recovery" in summary
    assert "28.5°" in summary
    assert "droneship" in summary
    assert "expendable" in summary
