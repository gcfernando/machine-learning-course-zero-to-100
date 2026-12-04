"""Audit the checkpoint offline. Use --release to also require complete scope."""
from pathlib import Path
import argparse
from release_decision import evaluate
import hashlib
import json
import re
import subprocess
import sys
import urllib.parse

ROOT = Path(__file__).resolve().parents[1]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate(release):
    manifest = json.loads((ROOT / "course-manifest.json").read_text(encoding="utf-8"))
    errors = []
    observed = {}
    for page in sorted(ROOT.rglob("*.md")):
        relative = page.relative_to(ROOT).as_posix()
        if relative.startswith("docs/reference/"):
            continue
        body = page.read_text(encoding="utf-8-sig")
        body = re.sub(r"^`{3}[^\n]*\n.*?^`{3}[ \t]*$", "", body, flags=re.M | re.S)
        for node,role in re.findall(r"<!--\s*node-id:\s*([^; ]+);\s*role:\s*(\w+)\s*-->\s*\n#+ ", body):
            if node in observed:
                errors.append("Duplicate ID "+node)
            observed[node] = (relative,role)
        for target in re.findall(r"\]\(([^ )]+)\)",body):
            url = urllib.parse.urlsplit(target)
            if url.scheme or not url.path:
                continue
            if not (page.parent / urllib.parse.unquote(url.path)).exists():
                errors.append(f"{relative} links to missing {target}")
    records = {row["id"]:row for row in manifest["nodes"]}
    for node,(path,role) in observed.items():
        row = records.get(node,{})
        if (row.get("path"),row.get("role")) != (path,role):
            errors.append("Marker mismatch "+node)
    for row in records.values():
        if row.get("path") and row["id"] not in observed:
            errors.append("Missing marker "+row["id"])
    for filename,expected in manifest["sha256"].items():
        path = ROOT / filename
        if not path.is_file() or digest(path) != expected:
            errors.append("Missing or changed file "+filename)
    runs = []
    for script,expected in manifest["smoke_outputs"].items():
        result = subprocess.run([sys.executable,script],cwd=ROOT,text=True,capture_output=True,timeout=60)
        passed = result.returncode == 0 and result.stdout.strip() == expected
        runs.append({"script":script,"passed":passed,"output":result.stdout.strip(),"stderr":result.stderr})
        if not passed:
            errors.append("Unexpected output "+script)
    pending = [row["id"] for row in records.values() if not row.get("path")]
    decision = evaluate(ROOT)
    if decision["status"] != manifest["release_status"]:
        errors.append("Stale editorial acceptance status")
    if release and (pending or decision["status"] != "passed"):
        errors.append("Full course release gates are pending")
    return dict(status="failed" if errors else "passed", mode="release" if release else "checkpoint", editorial_decision=decision,numbered_and_added_nodes=len(records),published_markers=len(observed),pending_pages=len(pending),file_checks=len(manifest["sha256"]),runs=runs,errors=errors)

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release",action="store_true")
    args=parser.parse_args()
    report=validate(args.release)
    print(json.dumps(report,indent=2))
    sys.exit(report["status"]!="passed")
