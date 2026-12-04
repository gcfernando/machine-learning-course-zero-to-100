"""Replay three-case chapter fixtures from the distributed example source and answer key."""
import ast
from contextlib import redirect_stdout
import hashlib
from io import StringIO
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify():
    manifest = json.loads((ROOT / "course-manifest.json").read_bytes())
    nodes = {row["id"]: row for row in manifest["nodes"]}
    results = []
    for report in sorted(ROOT.glob("[0-9][0-9]-*/worked-runs.json")):
        for record in json.loads(report.read_bytes()):
            if "cases" not in record:
                continue
            node = record["id"]
            script = ROOT / record["script"]
            assert hashlib.sha256(script.read_bytes()).hexdigest() == record["sha256"], node
            source = script.read_text(encoding="utf-8-sig")
            tree = ast.parse(source)
            first = tree.body[0]
            assert isinstance(first, ast.Assign) and len(first.targets) == 1, node
            assert ast.literal_eval(first.value) == record["cases"][0]["input"], node
            assert len(record["cases"]) == 3, node
            answer = (ROOT / nodes[node]["quiz"]["solution_path"]).read_text(encoding="utf-8-sig")
            for index, case in enumerate(record["cases"]):
                # Replace exactly the literal defining the exercise input.
                first.value = ast.copy_location(ast.parse(repr(case["input"]), mode="eval").body, first.value)
                output = StringIO()
                with redirect_stdout(output):
                    exec(compile(tree, str(script), "exec"), {"__name__":"__main__", "__file__":str(script)})
                actual = output.getvalue().strip()
                assert actual == case["observed"], (node, index, actual, case["observed"])
                if index:
                    assert actual in answer, (node, "answer key omits observed output", actual)
                results.append(dict(node=node, case=["worked","exercise","retry"][index], output=actual))
    assert results, "No three-case fixtures found; replay did not verify any nodes"
    return {"cases": len(results), "nodes": len({r["node"] for r in results}), "results":results}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
