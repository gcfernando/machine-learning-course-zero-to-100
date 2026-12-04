"""Evaluate the recorded editorial judgment separately from ordinary checkpoint integrity."""
import json


WEIGHTS = {"technical":20, "beginner":18, "practice":17, "assessment":15,
           "projects":12, "traceability":10, "navigation":8}


def evaluate(root):
    record = json.loads((root / "docs/release-decision.json").read_bytes())
    rows = record["rubric"]
    if {r["id"]:r["weight"] for r in rows} != WEIGHTS or len(rows) != len(WEIGHTS):
        raise ValueError("Rubric weights differ from production brief E.2")
    gates = record["critical_gates"]
    if len(gates) != len({g["id"] for g in gates}) or not gates:
        raise ValueError("Critical gate inventory is empty or duplicated")
    for item in rows + gates:
        if not item["evidence"] or not all((root / p).is_file() for p in item["evidence"]):
            raise ValueError(f"Missing evidence reference for {item['id']}")
    if any(r["percent"] not in (0,25,50,75,100) for r in rows):
        raise ValueError("Unsupported rubric score")
    if any(g["status"] not in {"passed","partial","unverified"} for g in gates):
        raise ValueError("Unsupported critical gate status")
    score = sum(r["weight"]*r["percent"]/100 for r in rows)
    incomplete = [g["id"] for g in gates if g["status"] != "passed"]
    return dict(status="passed" if score>=95 and not incomplete else "pending",
                score=score, required_score=95, incomplete_critical_gates=incomplete)
