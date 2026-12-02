"""Offline replay from the extracted review ZIP. No download or scoring of observations."""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REL = "manuscript/unified_eog"
CONF = json.loads((ROOT/"REPLAY_CONFIG.json").read_text())


def run(cmd, timeout=240):
    return subprocess.run(cmd, cwd=ROOT, check=True, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=timeout, env=env).stdout


env = os.environ.copy()
env["PYTHONPATH"] = os.pathsep.join([str(ROOT/"src"), str(ROOT/"benchmarks"), str(ROOT)])
run(["node", REL+"/extract_figure_data_v2.mjs", "--check"])
run(["node", REL+"/build_figures_v2.mjs", "--check"])
temporal = []
for row in CONF["temporal_replays"]:
    base = row["directory"]
    args = [base+"/"+x for x in row["args"]]
    actual = json.loads(run([sys.executable, base+"/run.py", *args]))
    expected = json.loads((ROOT/base/row["result"]).read_text())
    assert actual == expected, base
    temporal.append(base)
test_output = run([sys.executable, "-m", "pytest", "-q", *CONF["focused_tests"]])
print(json.dumps({"figure_inputs":"PASS", "six_svg_replay":"PASS", 
                  "temporal_exact_result_replays":temporal,
                  "focused_test_files":len(CONF["focused_tests"]),
                  "pytest_output":test_output.strip().splitlines()[-3:],
                  "scope":"Selected exact replays and unit tests; not complete historical raw-output regeneration."}, indent=2))
