"""Rebuild the checkpoint inventory after reviewing changes to teaching assets."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
from markdown.extensions.toc import slugify
from course_markers import units
from course_route import phases
from update_lesson_navigation import ordered_ids
from release_decision import evaluate

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return path.read_text(encoding="utf-8-sig")
def relative(path):
    return path.resolve().relative_to(ROOT).as_posix()
def anchor(title):
    return slugify(title, "-")
def tracked(path):
    return path.is_file() and not any(part in {"__pycache__", ".git", ".venv", ".pytest_cache"} for part in path.parts) and path.suffix not in {".pyc",".tmp"} and path.name not in {"course-manifest.json","checkpoint-validation.json"} and "outputs" not in path.relative_to(ROOT).parts
def build():
    scope = json.loads(read(ROOT/"docs/scope.json"))
    records = {row["id"]:dict(row,path=None,delivery="pending") for row in scope["numbered_nodes"]}
    phase_order = [step for _, steps, _ in phases(read(ROOT/"docs/learning-paths.md"), records) for step in steps]
    for row in records.values():
        row["optional_beginner_order"] = phase_order.index(row["id"])+1 if row["id"] in phase_order else None
    for page in sorted(ROOT.glob("[0-9]*-*/**/*.md")):
        body = read(page)
        for unit in units(body):
            node,role,title = unit.node,unit.role,unit.title
            block = unit.markdown
            row = records.setdefault(node,dict(id=node,parent=node.rpartition(".")[0],source="pilot"))
            if row.get("path"):
                raise ValueError(f"duplicate {node}")
            row.update(role=role,path=relative(page),anchor=anchor(title),objective=title,delivery="draft",review_status="partial")
            if role=="chapter":
                continue
            image=re.search(r"^!\[.*?\]\(([^)\n]+)\)", block, re.M)
            quiz=re.search(r'<a id="(quiz-[^"]+)"',block)
            code=re.search(r"```python\s*\n(.+?)\n```",block,re.S)
            row["pair"]=dict(image=relative(page.parent/image[1]) if image else None,example_id="ex-"+node,fixture_id="fixture-"+node,run_status="pending")
            if code:
                row["pair"]["code_sha256"]=hashlib.sha256(code[1].encode()).hexdigest()
            row["quiz"]=dict(id="quiz-"+node,anchor=quiz[1] if quiz else None,verification_status="pending")
            for key,pattern in [("solution_path","Worked answer"),("retry_path","Fresh retry")]:
                match=re.search(r"\["+pattern+r"\]\(([^)]+)\)",block,re.I)
                row["quiz"][key]=relative(page.parent/match[1]) if match else relative(page)
    scripts={"examples/hello.py":"I can run Python","examples/first_run.py":"A 1 No No\nB 2 No No\nC 3 Yes Yes\nD 4 Yes No\nE 5 Yes Yes\nCorrect: 4 of 5","examples/first_fitted_rule.py":"3 2\n4 3\n5 2\nChosen threshold: 4\nEvaluation correct: 2 of 3","33-math-bridge/01-arithmetic/count.py":"2\n5","33-math-bridge/01-arithmetic/times.py":"2.0\n3.0"}
    fragments = sorted(ROOT.glob("[0-9][0-9]-*/evidence/nodes.json")) + sorted((ROOT/"docs").glob("*-nodes.json"))
    for fragment in fragments:
        for reviewed in json.loads(read(ROOT/fragment)):
            row=records[reviewed["id"]]
            row.update({key:reviewed[key] for key in ["prerequisites","estimated_minutes","status","source_coverage","objective","review_evidence","run_evidence"] if key in reviewed})
            row["quiz"].update(reviewed.get("quiz",{}))
            row["pair"].update(reviewed["pair"])
    # Keep the reviewed scientific source and the learner-facing PNG as separate fields.
    for position, identity in enumerate(ordered_ids(list(records.values())), 1):
        row = records[identity]
        row["default_path_order"] = position
        row.setdefault("optional_beginner_order", None)
        if row.get("pair"):
            source = row["pair"]["image"].removeprefix("assets/figures/")
            row["pair"].update(image=source, display_image="assets/figures/" + source)
    # Per-chapter reports contain a worked input, a new quiz input and a retry.
    for evidence in sorted(ROOT.glob("[0-9][0-9]-*/worked-runs.json")):
        for record in json.loads(read(evidence)):
            if not isinstance(record,dict) or not {"id","script","sha256","cases"} <= record.keys():
                continue
            row = records[record["id"]]
            script = ROOT / record["script"]
            if len(record["cases"]) != 3 or hashlib.sha256(script.read_bytes()).hexdigest() != record["sha256"]:
                raise ValueError(f"Stale worked-case evidence for {record['id']}")
            row["quiz"]["verification_status"] = "three authored cases executed"
            row["quiz"]["run_evidence"] = relative(evidence)
    # These separate reviews check the original prompts and fresh retries by ID.
    reviews = [("ch03-ch07-runs.json","results"), ("pilot-units.json","units")]
    for filename, key in reviews:
        evidence = ROOT / "evidence/exercise-cross-review" / filename
        for outcome in json.loads(read(evidence))[key]:
            row = records[outcome["id"]]
            if key == "units" and (outcome["main_review"],outcome["retry_review"]) != ("passed","passed"):
                raise ValueError(f"Incomplete independent review for {row['id']}")
            row["quiz"].update(verification_status="independent solution and fresh retry reviewed",
                               run_evidence=relative(evidence))
    for result in json.loads(read(ROOT/"evidence/lesson-runs.json")):
        row=records[result["node"]]
        if result.get("source_sha256")==row["pair"].get("code_sha256"):
            row["pair"]["run_status"]=result["status"]
            row["run_evidence"]="evidence/lesson-runs.json"
    scripts.update({"33-math-bridge/01-arithmetic/share.py":"0.75\n75.0\n2.0","33-math-bridge/01-arithmetic/change.py":"-2"})
    fingerprints={relative(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.rglob("*")) if tracked(p)}
    data=dict(format_version=1,curriculum_version="3.1",brief_version="3.2",release_status=evaluate(ROOT)["status"],nodes=list(records.values()),sha256=fingerprints,smoke_outputs=scripts)
    (ROOT/"course-manifest.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"{len(records)} registered IDs. {sum(bool(r['path']) for r in records.values())} have marked teaching pages.")
if __name__=="__main__":
    build()
