"""Reproduce the course's chapter and integration checks in a disposable copy."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def execute(root, args, env, python=sys.executable):
    if os.path.abspath(python) != os.path.abspath(sys.executable):
        env = env.copy()
        env.pop("PYTHONPATH", None)
    command = [python, *args]
    p = subprocess.run(command, cwd=root, env=env, capture_output=True, timeout=900)
    if p.returncode:
        if args[0] == "tools/check_lessons.py" and p.stdout:
            try:
                failures = [r for r in json.loads(p.stdout) if r["status"] in {"failed", "missing code"}]
            except (ValueError, KeyError, TypeError):
                failures = []
            if failures:
                raise RuntimeError(f"{args} failed: {json.dumps(failures, indent=2)}")
        raise RuntimeError(f"{args} exited {p.returncode}\n" + (p.stderr + p.stdout)[-4000:].decode("utf-8","replace"))
    return p.stdout


def verify(root, jobs, advanced_python, tracking_python):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MPLBACKEND="Agg",
               PYTHONIOENCODING="utf-8")
    plan = json.loads((root / "tools/verification-plan.json").read_bytes())
    # Check every archive fingerprint before regenerating platform-specific contact sheets.
    integrity = json.loads(execute(root, ["tools/check.py"], env))
    outcomes = {}
    # Some exercises generate platform-specific plot bytes. Check archive fingerprints first.
    initial_checks = plan.pop("archive_presentation", [])
    presentation = {}
    for script in initial_checks:
        out = execute(root, [script], env)
        presentation[script] = {"status": "passed", "stdout_sha256": hashlib.sha256(out).hexdigest()}
    outcomes["archive_presentation"] = presentation
    structure = execute(root, ["tools/check_structure.py"], env).decode().strip()
    links = json.loads(execute(root, ["tools/check_markdown_links.py"], env))
    archived = {r["node"]:r for r in json.loads((root / "evidence/lesson-runs.json").read_bytes())}
    def chapter(i):
        return json.loads(execute(root, ["tools/check_lessons.py","--chapter",str(i)],env))
    with ThreadPoolExecutor(jobs) as pool:
        rows = [r for chapter_rows in pool.map(chapter,range(41)) for r in chapter_rows]
    assert len(rows) == len(archived) == 538, (len(rows), len(archived))
    assert {row["node"] for row in rows} == set(archived), "Inline coverage differs"
    for row in rows:
        prior = archived[row["node"]]
        assert row["source_sha256"] == prior["source_sha256"] and row["status"] == prior["status"],row["node"]
    print(f"PASS {len(rows)} inline checks", file=sys.stderr, flush=True)
    interpreters = {"advanced_applications": advanced_python, "local_tracking": tracking_python}
    for group, scripts in plan.items():
        results = {}
        for script in scripts:
            out = execute(root,[script],env, interpreters.get(group, sys.executable))
            results[script] = {"status":"passed","stdout_sha256":hashlib.sha256(out).hexdigest()}
            print("PASS", script, file=sys.stderr, flush=True)
        outcomes[group] = results
    return dict(python=sys.version,platform=platform.platform(),structure=structure,
                integrity=integrity,markdown=links,inline_checks=len(rows),suites=outcomes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,choices=range(1,9),default=4)
    parser.add_argument("--report",type=Path,help="Save the JSON run record here")
    parser.add_argument("--advanced-python",default=sys.executable,help="Interpreter with ONNX Runtime and PocketSphinx installed")
    parser.add_argument("--tracking-python", default=sys.executable, help="Interpreter with DVC and MLflow installed")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="ml-course-") as work:
        copy = Path(work)/ROOT.name
        shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns("__pycache__",".git",".venv",".pytest_cache",".ipynb_checkpoints"))
        result = verify(copy,args.jobs,os.path.abspath(args.advanced_python),os.path.abspath(args.tracking_python))
    text = json.dumps(result,indent=2)+"\n"
    if args.report:
        args.report.write_text(text,encoding="utf-8")
    else:
        print(text,end="")


if __name__ == "__main__":
    main()
