import os,json,subprocess,sys,hashlib
from pathlib import Path
from importlib.metadata import version
C=Path(__file__).resolve().parent
R=C.parent
env=dict(os.environ)
records=[]
paths=[str(C/part) for part in ["02-core-scientific-libraries/examples/array_extensions.py","02-core-scientific-libraries/examples/table_extensions.py","02-core-scientific-libraries/examples/plot_extensions.py","03-supporting-tools/examples/sql_extensions.py","03-supporting-tools/examples/git_extensions.py","01-python-for-machine-learning/examples/1.1.2.py","02-core-scientific-libraries/examples/1.2.4.py","02-core-scientific-libraries/examples/1.2.5.py","03-supporting-tools/examples/1.3.1.py","03-supporting-tools/examples/1.3.4.py","01-python-for-machine-learning/examples/line_profile.py"]]
paths += [str(C/"02-core-scientific-libraries/examples/library_families.py")]
for path in paths:
 p=Path(path).resolve()
 result=subprocess.run([sys.executable,str(p)],cwd=R,capture_output=True,text=True,env=env,timeout=60)
 records.append(dict(path=p.relative_to(R).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),returncode=result.returncode,stdout=result.stdout,stderr=result.stderr))
 print(p.stem,result.returncode)
 if result.returncode:print(result.stderr[-1800:])
(C/"completion-runs.json").write_text(json.dumps(records,indent=2),encoding="utf-8")

assert all(r["returncode"] == 0 for r in records)
