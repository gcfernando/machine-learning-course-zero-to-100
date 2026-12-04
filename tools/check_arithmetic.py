"""Run changed examples and fresh retries for the arithmetic bridge."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/"33-math-bridge"/"01-arithmetic"
CASES=[
    ("33.1","count.py",{"tray_a = 2":"tray_a = 4","tray_b = 3":"tray_b = 2"},"4\n6"),
    ("33.1","count.py",{"tray_a = 2":"tray_a = 0","tray_b = 3":"tray_b = 5"},"0\n5"),
    ("33.1.st01","change.py",{"before = 5":"before = 2","after = 3":"after = 7"},"5"),
    ("33.1.st01","change.py",{"before = 5":"before = 6","after = 3":"after = 4"},"-2"),
    ("33.1.1","times.py",{"seconds_a = 120":"seconds_a = 180","minutes_b = 4":"minutes_b = 5"},"3.0\n4.0"),
    ("33.1.1","times.py",{"seconds_a = 120":"seconds_a = 60","minutes_b = 4":"minutes_b = 3"},"1.0\n2.0"),
    ("33.1.1.1","share.py",{"total = 4":"total = 6","total / 2":"total / 3"},"0.5\n50.0\n2.0"),
    ("33.1.1.1","share.py",{"on_time = 3":"on_time = 2","total = 4":"total = 8"},"0.25\n25.0\n4.0")]
results=[]
for node,filename,edits,expected in CASES:
    code=(FOLDER/filename).read_text(encoding="utf-8")
    for old,new in edits.items():
        assert code.count(old)==1, (filename,old)
        code=code.replace(old,new)
    output=StringIO()
    with redirect_stdout(output):
        exec(compile(code,filename,"exec"),{})
    observed=output.getvalue().strip()
    assert observed==expected,(node,observed,expected)
    results.append(dict(node=node,changes=edits,output=observed))
print(json.dumps(results,indent=2))
