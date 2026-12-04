"""Audit instructional placement, rendered heading IDs, fixtures and quiz destinations."""
from pathlib import Path
import json
import re
from graphlib import TopologicalSorter
from course_markers import units
import hashlib
import markdown
import jsonschema

ROOT=Path(__file__).resolve().parents[1]
def read_json(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8-sig"))
def main():
    data=read_json("course-manifest.json")
    jsonschema.validate(data,read_json("course-manifest.schema.json"))
    scope={r["id"]:r for r in read_json("docs/scope.json")["numbered_nodes"]}
    rows={r["id"]:r for r in data["nodes"]}
    assert len(rows)==len(data["nodes"]),"Duplicate manifest ID"
    pilot_extensions = {"33.1.st01", "33.1.1.1"}
    assert set(rows) == set(scope) | pilot_extensions, "Unexpected or missing teaching ID"
    graph = {node: tuple(row.get("prerequisites", [])) for node,row in rows.items()}
    for node, dependencies in graph.items():
        assert set(dependencies) <= rows.keys(), (node, "unknown prerequisite")
    tuple(TopologicalSorter(graph).static_order())
    runs = {run["node"]:run for run in read_json("evidence/lesson-runs.json")}
    assert set(runs) == {node for node,row in rows.items() if row["role"] != "chapter"}, "Incomplete inline run inventory"
    checks=0
    for node,row in rows.items():
        parent=row["parent"]
        if parent:
            assert parent in rows,(node,parent)
        if node in scope:
            assert row["role"]==scope[node]["role"] and parent==scope[node]["parent"],node
        if not row.get("path"):
            continue
        page=ROOT/row["path"]
        body=page.read_text(encoding="utf-8-sig")
        by_id = {entry.node:entry for entry in units(body)}
        entry = by_id[node]
        role,unit = entry.role,entry.markdown
        assert role==row["role"] and unit.startswith("#"),node
        if role in {"subtopic","subsection"}:
            assert row["path"]==rows[parent]["path"],node
        html=markdown.markdown(unit,extensions=["toc","fenced_code","tables"])
        assert f'id="{row["anchor"]}"' in html,(node,row["anchor"])
        if role=="chapter":
            continue
        quiz=row["quiz"]
        assert quiz["anchor"] and unit.count('id="'+quiz["anchor"]+'"')==1,node
        assert len(re.findall(r"^#+ Practical quiz\b",unit,re.M|re.I))==1,node
        assert unit.index("```python")<unit.index(quiz["anchor"]),node
        image=row["pair"]["image"]
        assert image and (ROOT/image).is_file() and "![" in unit,node
        for key in ["retry_path","solution_path"]:
            assert (ROOT/quiz[key].split("#")[0]).is_file(),(node,key)
        code = re.search(r"^`{3}python\s*\n(.*?)\n`{3}",unit,re.M|re.S)
        assert code is not None, node
        digest = hashlib.sha256(code[1].encode()).hexdigest()
        assert digest == row["pair"]["code_sha256"] == runs[node]["source_sha256"], (node, "stale inline evidence")
        assert runs[node]["status"] in {"matched output","expected failure and recovery matched"}, (node,"unverified output")
        checks+=1
    print(f"PASS schema, scope inventory, published placement, rendered node anchors and {checks} instructional pairs/quiz destinations")
if __name__=="__main__":
    main()
