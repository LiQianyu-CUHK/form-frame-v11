"""Checks for the public edition's data coverage and subpath-safe packaging."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
read = lambda p: json.loads(p.read_text())
bootstrap = read(ROOT / "data/bootstrap.json")
index = read(ROOT / "data/graph_index.json")
assert len(index) == len(bootstrap["creative"]["references"]) == 230
assert len(bootstrap["creative"]["candidates"]) == 40
for video_id, relative in index.items():
    graph = read(ROOT / "data" / relative)
    assert graph["video_id"] == video_id
    assert len(graph["nodes"]) == graph["node_count"]
    assert len(graph["edges"]) == graph["edge_count"]
assert bootstrap["publication"] == {"mode": "static", "new_generation": False, "live_inference": False}
for key in ["breakfast", "older", "repair"]:
    plan = read(ROOT / "data/examples" / (key + ".json"))
    assert plan["publication"]["live_generated"] is False
    assert len(plan["options"]) == 2
    for option in plan["options"]:
        assert len(option["storyboard"]) == 5
        for ref in option["references"]:
            assert ref["video_id"] in bootstrap["creative"]["references"]
    for lang, translated in plan["translations"].items():
        assert translated["plan_id"] == plan["plan_id"]
        assert translated["language"] == lang
for path in ROOT.glob("*.html"):
    text = path.read_text()
    assert "site-mode.js" in text
    for link in re.findall(r'(?:src|href)="([^"]+)"', text):
        if link.startswith("./"):
            assert (ROOT / link).is_file(), (path.name, link)
        assert not link.startswith("/"), (path.name, link)
for path in list(ROOT.glob("*.js")) + list((ROOT / "data").rglob("*.json")):
    text = path.read_text()
    assert not re.search(r'(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|sk-[A-Za-z0-9]{30,}|-----BEGIN .*PRIVATE KEY-----)', text)
    assert "/Users/apple/" not in text, path.name
source = ROOT.parent / "website_v11"
baseline = read(ROOT / "source_manifest.sha256.json")
for relative, expected in baseline["files"].items():
    assert hashlib.sha256((source / relative).read_bytes()).hexdigest() == expected, relative
print(json.dumps({"passed": True, "graphs": 230, "creative_pairs": 40, "saved_examples": 3,
                  "subpath_safe_html": 3, "source_files_unchanged": len(baseline["files"]),
                  "credential_and_absolute_path_scan": "passed"}))
