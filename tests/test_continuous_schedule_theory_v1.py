"""Replay exact constructive witnesses, not an ecological experiment."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parents[1] / "validation/continuous_schedule_theory_v1"


def test_continuous_schedule_reference():
    ns = runpy.run_path(str(HERE / "run.py"))
    actual = ns["audit"]()
    assert actual == json.loads((HERE / "result.json").read_text(encoding="utf-8"))
    assert actual["independent_arrangement_checks"] == 18
    assert actual["mismatches"] == 0
