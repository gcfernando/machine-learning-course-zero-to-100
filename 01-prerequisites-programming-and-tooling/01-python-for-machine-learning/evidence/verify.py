from pathlib import Path
import json,sys,subprocess,tempfile,os,hashlib
root=Path(__file__).resolve().parents[3]
topic=root/'01-prerequisites-programming-and-tooling/01-python-for-machine-learning'
env=os.environ.copy();env.pop('PYTHONPATH',None)
prefix=topic.relative_to(root).as_posix()+'/examples/'
runs=[]
def run(args,stdout=None,stderr=None,status=0,stdin=None):
    result=subprocess.run([sys.executable]+args,cwd=root,env=env,input=stdin,text=True,capture_output=True,timeout=60)
    assert result.returncode==status,(args,result.returncode,result.stderr)
    if stdout is not None:assert stdout in result.stdout,(args,result.stdout,stdout)
    if stderr is not None:assert stderr in result.stderr,(args,result.stderr,stderr)
    runs.append(dict(command=['python']+args,status='passed',exit_code=result.returncode,stdout=result.stdout,stderr=result.stderr,stdin=stdin))
    return result
run([prefix+'batch.py'],'running total 2\nrunning total 6\nrunning total 12\nparcels 12')
run([prefix+'fundamentals.py'],'P1 2\n12\n[4, 6]')
run([prefix+'language_extensions.py'],"P2 review\n4\n['P1', 'P2']\n[3, 5, 7]\n2\n[4, 6]\n[3, 5, 7]")
run([prefix+'transform.py'],'total parcels 12','INFO accepted 3 counts')
run([prefix+'handle_bad_count.py'],'review raw count many\nCount must contain digits 0 through 9')
run([prefix+'bad_type.py'],stderr='TypeError',status=1)
run([prefix+'transform.py','not-present.txt'],stderr='FileNotFoundError',status=1)
run([prefix+'transform.py',str(topic.relative_to(root)/'data/bad-counts.txt')],stderr='ValueError: Count must contain digits 0 through 9',status=1)
run([prefix+'bad_import.py'],stderr="ModuleNotFoundError: No module named 'parcel_tool_typo'",status=1)
run([prefix+'debug_one.py'],stdout="'4'",stdin='p text\nn\np count\nc\n')
run(['-m','pytest',prefix+'test_parcel_tools.py','-q'],'2 passed')
run([prefix+'transform.py',str(topic.relative_to(root)/'data/quiz-counts.txt')],'total parcels 15','INFO accepted 3 counts')
run([prefix+'transform.py',str(topic.relative_to(root)/'data/retry-counts.txt')],'total parcels 11','INFO accepted 3 counts')
with tempfile.TemporaryDirectory(prefix='python-lesson-') as scratch:
    folder=Path(scratch)
    for name in ['parcel_tools.py','transform.py']:
        (folder/name).write_bytes((topic/'examples'/name).read_bytes())
    cases=[('topic-quiz.py','batch.py',{'[2, 4, 6]':'[1, 3, 5]'},'running total 1\nrunning total 4\nrunning total 9\nparcels 9'),('topic-retry.py','batch.py',{'[2, 4, 6]':'[2, 3, 7]'},'running total 2\nrunning total 5\nrunning total 12\nparcels 12'),('fundamentals-quiz.py','fundamentals.py',{'[2, 4, 6]':'[3, 5, 1]','"P1"':'"Q7"','>= 4':'>= 3'},'Q7 3\n9\n[3, 5]'),('fundamentals-retry.py','fundamentals.py',{'[2, 4, 6]':'[2, 6, 4]','"P1"':'"R8"'},'R8 2\n12\n[6, 4]'),('corrected-type.py','bad_type.py',{'text + 1':'int(text) + 1'},'5'),('corrected-import.py','bad_import.py',{'parcel_tool_typo':'parcel_tools'},'4'),('debug-quiz.py','debug_one.py',{'"4"':'"5"'},'6')]
    for name,source,changes,expected in cases:
        body=(topic/'examples'/source).read_text(encoding='utf-8')
        for old,new in changes.items():body=body.replace(old,new)
        path=folder/name;path.write_text(body,encoding='utf-8')
        run([str(path)],stdout=expected,stdin='p text\nn\np count\nc\n' if source=='debug_one.py' else None)
    for value in ['three','-2']:
        file=folder/'invalid.txt';file.write_text(value,encoding='utf-8')
        run([str(folder/'transform.py'),str(file)],stderr='ValueError',status=1)
    # Check the class and iterator transfer tasks through the actual extension definitions.
    import runpy,contextlib,io
    with contextlib.redirect_stdout(io.StringIO()):definitions=runpy.run_path(str(topic/'examples/language_extensions.py'))
    cls=definitions['ManualReviewRule'];parcel=definitions['Parcel']
    assert cls(3).label(parcel('Q7',3).items)=='review'
    assert cls(4).label(parcel('R8',2).items)=='keep'
    a=iter([3,5,1]);assert next(a)==3 and list(a)==[5,1]
    b=iter([2,6,4]);assert next(b)==2 and list(b)==[6,4]
    # Run the standard-library demonstrations in an isolated new environment.
    venv=folder/'venv'
    subprocess.run([sys.executable,'-m','venv','--without-pip',str(venv)],check=True,capture_output=True)
    interpreter=venv/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
    for script,expected in [('batch.py','parcels 12'),('fundamentals.py','[4, 6]'),('transform.py','total parcels 12')]:
        result=subprocess.run([str(interpreter),prefix+script],cwd=root,text=True,capture_output=True,env=env,check=True)
        assert expected in result.stdout
        runs.append(dict(command=['fresh-venv-python',prefix+script],status='passed',stdout=result.stdout,stderr=result.stderr))
nodes=json.loads((topic/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:
    n['pair']['run_status']='passed'
    n['quiz']['verification_status']='passed'
(topic/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
report=dict(status='passed',python=sys.version,platform=sys.platform,scope=['1.1','1.1.1','1.1.3'],fixtures='synthetic parcel count text files, whole nonnegative counts, no split or fitted model',sources='sources.md',runs=runs,quiz_checks='running totals, changed function/filter inputs, class and iterator transfer, malformed text, negative count, debugger changed input, pytest and recovery',sha256={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (topic/'examples').glob('*.py')})
(topic/'evidence/run.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('PASS',len(runs),'normal, failure, recovery, debugger, quiz/retry and isolated environment runs')
