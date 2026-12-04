"""Run the first Python block at each published instructional heading."""
import argparse
from course_markers import units
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, choices=range(41), help="Run the units for a single chapter")
    args = parser.parse_args()
    directories = "[0-9]*-*" if args.chapter is None else f"{args.chapter:02}-*"
    report=[]
    for page in sorted(ROOT.glob(directories + "/**/*.md")):
        body=page.read_text(encoding="utf-8-sig")
        for lesson in units(body):
            node,role,unit = lesson.node,lesson.role,lesson.markdown
            if role=="chapter":
                continue
            code=re.search(r"^```python\s*\n(.*?)\n```",unit,re.M|re.S)
            if code is None:
                report.append(dict(node=node,status="missing code"))
                continue
            source=code[1]
            run=subprocess.run([sys.executable,"-c",source],cwd=ROOT,text=True,capture_output=True,timeout=30)
            expected=re.search(r"(?:The expected terminal output is|Expected output|It prints|Your screen should show)\s*\n```text\s*\n(.*?)\n```",unit[code.end():],re.I|re.S)
            if node=="1.1.3":
                # The debugging page deliberately asks learners to reproduce this error.
                assert run.returncode!=0 and "TypeError" in run.stderr and "concatenate" in run.stderr
                script=page.parent/"examples/transform.py"
                recovery=subprocess.run([sys.executable,str(script)],cwd=ROOT,text=True,capture_output=True,timeout=30)
                assert recovery.returncode==0 and recovery.stdout.strip()=="total parcels 12"
                report.append(dict(node=node,source_sha256=hashlib.sha256(source.encode()).hexdigest(),output=run.stdout.strip(),stderr=run.stderr.strip(),recovery_output=recovery.stdout.strip(),status="expected failure and recovery matched"))
                continue
            ok=run.returncode==0 and (not expected or expected[1].strip()==run.stdout.strip())
            report.append(dict(node=node,source_sha256=hashlib.sha256(source.encode()).hexdigest(),output=run.stdout.strip(),stderr=run.stderr.strip(),expected=expected[1].strip() if expected else None,status=("matched output" if expected else "executed") if ok else "failed"))
    print(json.dumps(report,indent=2))
    return any(r["status"] in {"failed","missing code"} for r in report)
if __name__=="__main__":
    sys.exit(main())
