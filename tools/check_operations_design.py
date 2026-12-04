"""Run the nine original local operations/research examples, without vendor services."""
from pathlib import Path
import contextlib
import hashlib
import io
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    page = ROOT / "docs/operations-design-workshop.md"
    source = page.read_text(encoding="utf-8")
    blocks = re.findall(r"^```python\n(.*?)^```", source, re.M | re.S)
    assert len(blocks) == 9, len(blocks)
    records = []
    for index, code in enumerate(blocks, 1):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(compile(code, f"operations-design-case-{index}", "exec"), {})
        records.append({"case":index,"status":"passed","code_sha256":hashlib.sha256(code.encode()).hexdigest(),"stdout":output.getvalue()})
    report = {"status":"passed","cases":len(records),"python":sys.version,"page_sha256":hashlib.sha256(page.read_bytes()).hexdigest(),"method":"Actual execution of every supplied Python block and all its assertions. Framework/cloud products are documented orientation, not executed services.","records":records}
    target = ROOT / "evidence/advanced-depth/operations-design-run.json"
    target.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"passed","cases":len(records),"report":target.relative_to(ROOT).as_posix()}))

if __name__ == "__main__":
    main()
