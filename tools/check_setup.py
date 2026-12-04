"""Check course startup using the selected interpreter on the actual operating system."""
import argparse
import csv
from importlib import import_module, metadata
import io
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
GROUPS={
    "stdlib":[],
    "review":[("numpy","numpy"),("scipy","scipy"),("pandas","pandas"),("sklearn","scikit-learn"),("matplotlib","matplotlib"),("markdown","Markdown"),("jsonschema","jsonschema")],
    "tooling":[("polars","polars"),("seaborn","seaborn"),("plotly","plotly"),("pyarrow","pyarrow"),("fastavro","fastavro"),("statsmodels","statsmodels"),("line_profiler","line-profiler")],
    "neural":[("torch","torch")]
}

def run(script,folder):
    result=subprocess.run([sys.executable,str(script)],cwd=folder,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=60)
    return dict(returncode=result.returncode,stdout=result.stdout.strip(),stderr=result.stderr.strip())

def check(profile):
    findings=[]
    for path in ["README.md","examples/first_run.py","examples/first_fitted_rule.py","data/cleaning/train-orders.csv"]:
        findings.append(dict(check="required file",path=path,passed=(ROOT/path).is_file()))
    expected={
        "first_run.py":"A 1 No No\nB 2 No No\nC 3 Yes Yes\nD 4 Yes No\nE 5 Yes Yes\nCorrect: 4 of 5",
        "first_fitted_rule.py":"3 2\n4 3\n5 2\nChosen threshold: 4\nEvaluation correct: 2 of 3"
    }
    with tempfile.TemporaryDirectory(prefix="ml-setup-") as work:
        folder=Path(work)/"course with spaces - \u00c5"
        folder.mkdir()
        examples=folder/"examples"
        examples.mkdir()
        for filename,want in expected.items():
            source=ROOT/"examples"/filename
            if not source.is_file():
                continue
            copied=examples/filename
            shutil.copyfile(source,copied)
            result=run(copied,folder)
            findings.append(dict(check="copied standalone entrypoint",path=filename,passed=result["returncode"]==0 and result["stdout"]==want,observed=result))
        source=ROOT/"examples/first_run.py"
        wrong=run(Path("examples/first_run.py"),Path(work))
        recovered=run(source,ROOT)
        findings.append(dict(check="wrong-folder failure and corrected entrypoint",passed=wrong["returncode"]!=0 and recovered["returncode"]==0,observed_wrong=wrong,observed_recovery=recovered))
        fixture=folder/"original rows.csv"
        rows=[{"id":"001","name":"\u00c5ngstr\u00f6m","count":"0"},{"id":"002","name":"caf\u00e9","count":"3"}]
        with fixture.open("w",encoding="utf-8",newline="") as stream:
            writer=csv.DictWriter(stream,fieldnames=["id","name","count"])
            writer.writeheader()
            writer.writerows(rows)
        with fixture.open(encoding="utf-8",newline="") as stream:
            read=list(csv.DictReader(stream))
        encoded=json.dumps(read,ensure_ascii=False)
        findings.append(dict(check="UTF-8 CSV/JSON, leading-zero identifiers and literal zero",passed=read==rows and json.loads(encoded)==rows))
    packages=[]
    for module,distribution in GROUPS[profile]:
        # A native library can terminate its process before Python can raise an exception.
        # Probe in a child so the course checker can still publish the failing result.
        probe = (
            "from importlib import import_module,metadata; import json; "
            f"module=import_module({module!r}); "
            f"result={{'module':{module!r},'version':metadata.version({distribution!r}),'passed':True}}; "
        )
        if module=="torch":
            probe += "result['cpu_sum']=float(module.tensor([2.,3.],device='cpu').sum()); result['passed']=result['cpu_sum']==5.; "
        probe += "print(json.dumps(result))"
        try:
            result=subprocess.run([sys.executable,"-c",probe],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=60)
            if result.returncode==0:
                package=json.loads(result.stdout.strip().splitlines()[-1])
                if result.stderr.strip():
                    package["import_stderr"]=result.stderr.strip()
            else:
                package=dict(module=module,passed=False,returncode=result.returncode,error=result.stderr.strip() or "Import process exited before producing a result")
        except (subprocess.TimeoutExpired,ValueError,IndexError) as error:
            package=dict(module=module,passed=False,error=str(error))
        packages.append(package)
    passed=all(row["passed"] for row in findings+packages)
    return dict(status="passed" if passed else "failed",checker_version=2,profile=profile,os=platform.system(),platform=platform.platform(),machine=platform.machine(),python=platform.python_version(),interpreter=sys.executable,virtual_environment=sys.prefix!=sys.base_prefix,course_root=str(ROOT),findings=findings,packages=packages)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile",choices=list(GROUPS),default="stdlib")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    result=check(args.profile)
    text=json.dumps(result,indent=2,ensure_ascii=True)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text+"\n",encoding="utf-8")
    print(text)
    sys.exit(result["status"]!="passed")
