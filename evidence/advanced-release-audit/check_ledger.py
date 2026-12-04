"""Independent replay integrity and CLI checks; use only the temporary local fixture."""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "projects/pre-call"))
import ledger

result = ledger.main()
assert result["writes"] == {"inserted": 96, "replayed": 3}
assert result["committed_rows_recovered"] == 3
assert result["uncommitted_rows_recovered"] == 0
assert result["snapshots"][0]["brier"] is None
assert [(r["predicted"], r["labelled"]) for r in result["snapshots"]] == [(5,0),(96,35),(96,96)]
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE predictions (id TEXT PRIMARY KEY, payload TEXT NOT NULL, result TEXT NOT NULL, digest TEXT NOT NULL)")
assert ledger.add_prediction(db,"call",{"x":1},{"p":.2},"a") == "inserted"
assert ledger.add_prediction(db,"call",{"x":1},{"p":.2},"a") == "replayed"
for payload, prediction, digest in [({"x":2},{"p":.2},"a"),({"x":1},{"p":.3},"a"),({"x":1},{"p":.2},"b")]:
    try:
        ledger.add_prediction(db,"call",payload,prediction,digest)
    except ValueError:
        pass
    else:
        raise AssertionError("Conflicting replay accepted")
assert db.execute("SELECT payload,result,digest FROM predictions").fetchall() == [('{"x": 1}', '{"p": 0.2}', 'a')]
db.close()
for args, expected in [(["--help"],0),(["--unknown"],2),(["--crash"],2)]:
    process = subprocess.run([sys.executable,str(ROOT/"projects/pre-call/ledger.py"),*args],capture_output=True,text=True)
    assert process.returncode == expected, (args,process.returncode)
result["independent_checks"] = {"payload_result_digest_conflicts_preserve_original": True, "cli_help_and_invalid_arguments": True}
result["ledger_source_sha256"] = hashlib.sha256((ROOT/"projects/pre-call/ledger.py").read_bytes()).hexdigest()
(ROOT/"evidence/advanced-release-audit/ledger-run.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("Ledger: recovery, replay integrity, delayed-label boundaries and CLI checks passed")
