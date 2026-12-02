"""Construct a restricted review copy of the integrated synthetic theory manuscript.

The source tree stays immutable; author-facing provenance is kept outside the
review ZIP. No raw biological observations or sealed holdouts are included.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
REL = Path("manuscript/unified_eog")
HERE = ROOT / REL
MANIFEST = HERE / "REVIEW_MANIFEST_V2.json"
EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
ORCID = re.compile(r"\b\d{4}-\d{4}-\d{4}-[\dX]{4}\b", re.I)
ABS_PATH = re.compile(r"(?<![A-Za-z0-9])/(?:home|Users|mnt/data)/[^\s'\"<>]*")
GITHUB = re.compile(r"https?://(?:api\.)?github\.com/(?:repos/)?zuizui0223/[^\s'\"<>\])},;]+", re.I)
COMMIT = re.compile(r"(?<![a-fA-F0-9])[a-fA-F0-9]{40}(?![a-fA-F0-9])")
PR = re.compile(r"(?i)\b(?:PR|pull request)\s+#\d+(?:[–-]#?\d+)?")
OWNER = re.compile(r"zuizui0223|zhang[\s_-]+ruiqi|ruiqi[\s_-]+zhang|張\s*瑞琪|张\s*瑞琪", re.I)


def blob(b):
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def findings(t):
    return [name for name, pattern in [
        ("owner", OWNER), ("email", EMAIL), ("orcid", ORCID),
        ("local_path", ABS_PATH), ("owner_url", GITHUB)
    ] if pattern.search(t)]


def scrub(t):
    for pattern, repl in [
        (GITHUB, "[repository link withheld for review]"),
        (OWNER, "[identity withheld for review]"),
        (EMAIL, "[email withheld for review]"),
        (ORCID, "[ORCID withheld for review]"),
        (ABS_PATH, "[local path withheld for review]"),
        (COMMIT, "[source revision withheld for review]"),
        (PR, "the corresponding development record"),
    ]:
        t = pattern.sub(repl, t)
    return t


def scrub_json(obj):
    # Remove only direct provenance identifiers; scientific counts, seeds,
    # model parameters, and scientific result fingerprints remain unchanged.
    if isinstance(obj, list):
        return [scrub_json(x) for x in obj]
    if isinstance(obj, dict):
        return {k: scrub_json(v) for k, v in obj.items()}
    if isinstance(obj, str):
        return scrub(obj)
    return obj


def run(cmd, cwd, *, capture=False, env=None, timeout=180):
    return subprocess.run(cmd, cwd=cwd, check=True, text=True,
                          stdout=subprocess.PIPE if capture else None,
                          stderr=subprocess.PIPE if capture else None,
                          env=env, timeout=timeout).stdout


def write(root, rel, data):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def safe_rel(p):
    path = Path(p)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("unsafe archive path")
    return path


def build(stage, manifest):
    dropped, adapted, sources = [], [], []
    original_v2 = json.loads((HERE / "FIGURE_DATA_V2.json").read_text())
    for row in manifest["files"]:
        p = ROOT / safe_rel(row["path"])
        rel = safe_rel(row["archive_path"])
        assert p.is_file() and not p.is_symlink(), row["path"]
        raw = p.read_bytes()
        assert blob(raw) == row["blob_sha"], row["path"]
        t = raw.decode("utf-8")
        if row["kind"] in ("code", "test"):
            # Code remains unchanged, except the explicitly adapted pin registry.
            # Exclude incidental implementation files with identity literals.
            # Required imports are then tested in the isolated review copy.
            if findings(t) and rel.name != "extract_figure_data_v2.mjs":
                if row["kind"] == "test":
                    raise ValueError(f"test contains identity: {rel}")
                dropped.append(str(rel))
                continue
            new = raw
        elif rel.suffix == ".json":
            obj = json.loads(t)
            new = (json.dumps(scrub_json(obj), ensure_ascii=False, indent=2)
                   + "\n").encode("utf-8")
        elif row["kind"] == "figure":
            new = raw
        else:
            new = scrub(t).encode("utf-8")
        if new != raw:
            adapted.append(str(rel))
        write(stage, rel, new)
        sources.append({"path": str(rel), "source_blob_verified": True,
                        "review_copy_changed": new != raw})
    # Re-anchor the exact figure extractor to review-copy inputs. Do not
    # pretend their redacted bytes match the original Git blobs.
    pins = {}
    for key, item in original_v2["sources"].items():
        p = item["local_path"]
        data = (stage / p).read_bytes()
        pins[key] = {"ref": "review-copy", "path": item["path"],
                     "blob_sha": blob(data), "local_path": p}
    extractor_path = stage / REL / "extract_figure_data_v2.mjs"
    extractor = extractor_path.read_text()
    left, sep, rest = extractor.partition("const pins=")
    assert sep
    _, sep, right = rest.partition(";\nconst raw={};")
    assert sep
    extractor_path.write_text(left + "const pins=" + json.dumps(pins, indent=2)
                              + ";\nconst raw={};" + right, encoding="utf-8")
    adapted.append(str(REL / "extract_figure_data_v2.mjs"))
    run(["node", str(REL / "extract_figure_data_v2.mjs")], stage)
    actual = json.loads((stage / REL / "FIGURE_DATA_V2.json").read_text())
    assert {k:v for k,v in actual.items() if k!="sources"} == {
        k:v for k,v in original_v2.items() if k!="sources"}
    # Retain the unchanged SVGs; byte-for-byte replay is a required check.
    run(["node", str(REL / "build_figures_v2.mjs"), "--check"], stage)
    # Amend review-copy availability statement only. It does not say every
    # historical raw output has been regenerated.
    manuscript = stage / REL / "MANUSCRIPT_V2_JBI.md"
    text = manuscript.read_text()
    old = ("The V2 figure sources and new anonymised review archive must be "
           "assembled and verified before submission.")
    assert old in text
    text = text.replace(old, "The accompanying review archive includes the "
                        "figure inputs, source code, frozen result summaries, "
                        "protocols and selected exact replay tests. Its "
                        "reproduction guide distinguishes full reruns from "
                        "summary-based reconstruction.")
    manuscript.write_text(text, encoding="utf-8")
    adapted.append(str(REL / "MANUSCRIPT_V2_JBI.md"))
    readme = """# Review reproduction bundle — integrated theory manuscript

This is a restricted, author-inspection copy for potential double-anonymous
review. It contains synthetic mathematical evidence only. No raw field
observations, sealed response, author/title-page data or unrelated empirical
archive is included. Direct identifying metadata was screened, not a guarantee
of anonymity against searches for previously public code or text.

## Read
- manuscript/unified_eog/MANUSCRIPT_V2_JBI.md
- manuscript/unified_eog/SUPPORTING_THEORY_ATLAS_V2.md
- manuscript/unified_eog/figures_v2/figure_1.svg through figure_6.svg

## Reproduce the six figures
Node.js 22:
    node manuscript/unified_eog/extract_figure_data_v2.mjs --check
    node manuscript/unified_eog/build_figures_v2.mjs --check

The first command reconstructs figure inputs from frozen summaries and
independently enumerates the small MRR graph fixtures. The second reconstructs
all six SVGs. Review-copy input hashes replace the original identifying Git
pins. The scientific figure payload and all six SVGs are unchanged.

## Replay selected theory
Python 3.11 or newer with numpy, scipy, pandas, matplotlib and pytest.
    python replay_review.py

The replay runs the selected original synthetic temporal references and focused
unit tests from within this archive. The source and protocols for other
synthetic studies are provided for inspection; the complete original raw-output
programmes were not all rerun. Some historical source-only or external-data
audits referenced in the atlas remain author-held provenance outside the review
archive. No empirical prediction or population-level rate is certified here.

## Copyright and release
This is a draft for confidential review, not a public software release.
Author-identifying copyright metadata remains in the unchanged original
repository. Confirm the required licence/copyright handling and author approval
before supplying the archive externally. Full public source and attribution
should be restored at the appropriate publication stage.
"""
    write(stage, "README_REPRODUCTION.md", readme)
    config = {"focused_tests": manifest["focused_tests"],
              "temporal_replays": manifest["temporal_replays"]}
    write(stage, "REPLAY_CONFIG.json", json.dumps(config, indent=2)+"\n")
    write(stage, "replay_review.py", (HERE / "replay_review_v2.py").read_bytes())
    # All bundled text scanned again, including adapted pin metadata.
    leaks = {}
    for p in stage.rglob("*"):
        if p.is_file():
            f = findings(p.read_text(encoding="utf-8"))
            if f:
                leaks[str(p.relative_to(stage))] = f
    if leaks:
        raise ValueError("direct identity scan failed: " + json.dumps(leaks))
    return {"source_files_verified": len(manifest["files"]),
            "source_files_included": len(sources),
            "excluded_identity_bearing_code": dropped,
            "review_adaptations": sorted(set(adapted)),
            "direct_identifier_findings": 0,
            "review_figure_payload_unchanged": True,
            "figures_exact_replay": 6}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text())
    with tempfile.TemporaryDirectory(prefix="eog-review-") as td:
        stage = Path(td) / "stage"
        stage.mkdir()
        receipt = build(stage, manifest)
        archive = out / "unified_eog_review_v2.zip"
        files = sorted(p for p in stage.rglob("*") if p.is_file())
        # All archive members come from the explicit allowlist or generated
        # review-only materials. No Git history, credentials or environment.
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED,
                             compresslevel=9) as z:
            for p in files:
                info = zipfile.ZipInfo(p.relative_to(stage).as_posix(), (1980,1,1,0,0,0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, p.read_bytes())
        extracted = Path(td) / "extracted"
        extracted.mkdir()
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            z.extractall(extracted)
        env = os.environ.copy()
        env["PYTHONPATH"] = os.pathsep.join([str(extracted/"src"),
                                             str(extracted/"benchmarks"),
                                             str(extracted)])
        # Reproduction from the actual ZIP, not from the repository checkout.
        raw = run([sys.executable, "replay_review.py"], extracted, capture=True,
                  env=env, timeout=420)
        replay = json.loads(raw)
        receipt.update({"archive":archive.name, "archive_sha256":sha(archive.read_bytes()),
                        "archive_bytes":archive.stat().st_size, "archive_files":len(files),
                        "isolated_replay":replay,
                        "scope":"Private review draft; direct identifier scan only; not every historical run replayed.",
                        "author_approval_required":True})
        (out / "author_only_receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
        print(json.dumps({k:v for k,v in receipt.items() if k not in ("review_adaptations","excluded_identity_bearing_code")}, indent=2))


if __name__ == "__main__":
    main()
