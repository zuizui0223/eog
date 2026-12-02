"""Regression audit for the integrated theoretical manuscript (no new ecological scoring)."""
import hashlib
import json
from pathlib import Path
import runpy
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "manuscript" / "unified_eog"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def git_blob(path):
    content = path.read_bytes()
    return hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()


def test_unified_figure_source_pins_and_numbers():
    d = read_json(HERE / "FIGURE_DATA_V1.json")
    for source in d["sources"]:
        p = ROOT / source["path"]
        if source["path"] == "validation/continuous_schedule_theory_v1/result.json":
            p = HERE / "schedule_reference_result.json"
        assert git_blob(p) == source["blob_sha"], source["path"]
    a = read_json(ROOT / "validation/known_truth_bam_v3/result_summary_v3.json")
    assert d["f2"]["denominator"] == a["eligible_truth_count"] == 768
    assert d["f2"]["stage_counts"] == [a["pooled_unique_counts"][f"E{i}"] for i in range(7)]
    b = read_json(ROOT / "validation/bam_counterfactual_identifiability_v1/result_summary_v1.json")
    h = b["identifiability_hierarchy"]
    assert d["f3"]["counts"] == [h[k]["count"] for k in (
        "full_bam_state_identified",
        "joint_three_probe_exact_counterfactual_signature_identified",
        "all_three_binary_release_decisions_identified")]
    assert sum(d["f3"]["unresolved_counts"]) == 768 - d["f3"]["counts"][0]
    c = read_json(ROOT / "validation/bam_ecological_expansion_margin_v1/result_summary_v1.json")
    assert d["f4"]["release_identification"] == [
        [c["nested_universe_identifiability"][k][f] for f in (
            "declared_64_world_universe_identified",
            "structured_2592_world_same_G_expansion_identified",
            "complete_same_G_decomposition_closure_identified")]
        for k in ("A", "B", "M")]
    s = read_json(ROOT / "validation/bam_structured_counterfactuals_v1/result_summary_v1.json")
    keys = ("climate_shift", "biotic_stress", "barrier_restoration")
    for field, source_field in (("structured_identification", "binary_decision_identified"),
                                ("structured_exact_map_identification", "exact_map_identified")):
        assert d["f4"][field] == [
            [s["identification_counts"][w][k][source_field] for w in ("W0", "W1")] for k in keys]
    assert d["f4"]["dormant"] == s["dormant_alias_activation"]["example"]
    e = read_json(ROOT / "validation/bam_future_target_evidence_v1/result_summary_v1.json")
    for field, sf in (("present_state_resolvable", "state_only_resolvable"),
                      ("present_state_insufficient", "state_only_insufficient")):
        assert d["f6"][field] == [e["by_transformation"][k]["binary"][sf] for k in keys]
    assert d["f6"]["parameter_maxima"] == [
        max(map(int, e["by_transformation"][k]["binary"]["minimum_parameter_assay_distribution"])) for k in keys]
    assert d["f6"]["full_parameter_burden"] == e["parameter_world_identification"]["minimum_parameter_assay_distribution"]
    assert sum(d["f6"]["full_parameter_burden"].values()) == 768


def test_unified_schedule_reference_replay():
    assert git_blob(HERE / "schedule_reference.py") == "c888f707a0f2d560825476bbf16087b8d9034bf5"
    actual = runpy.run_path(str(HERE / "schedule_reference.py"))["audit"]()
    assert actual == read_json(HERE / "schedule_reference_result.json")
    first = actual["cases"][0]
    d = read_json(HERE / "FIGURE_DATA_V1.json")["f5"]["schedule"]
    for key in ("possible", "adaptive", "fixed"):
        assert first[key] == d[key]


def test_unified_manuscript_and_figures():
    t = (HERE / "MANUSCRIPT_V1_JBI.md").read_text(encoding="utf-8")
    abstract = t.split("## Abstract\n", 1)[1].split("**Keywords:**", 1)[0]
    main = t.split("## 1. Introduction", 1)[1].split("## Data availability", 1)[0]
    assert len(abstract.split()) <= 300
    assert len(main.split()) <= 6000
    for i in range(1, 7):
        p = HERE / "figures" / f"figure_{i}.svg"
        root = ET.parse(p).getroot()
        assert root.tag.endswith("}svg") and root.attrib.get("viewBox")
        assert f"**Figure {i}." in t
    assert len(list((HERE / "figures").glob("*.svg"))) == 6
