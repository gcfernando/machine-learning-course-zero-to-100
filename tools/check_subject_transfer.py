"""Extract and execute the 19 stdlib worked cases in subject-transfer-workshop.md.

Run: python tools/check_subject_transfer.py
Optional: --output evidence/accessibility/subject-transfer-run.json
This checks computations and expected output, not human understanding or mastery.
"""
from pathlib import Path
import argparse,ast,hashlib,json,re,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[1]
EXPECTED={"K4","K5","K9","K12","K15","K17","K18","K19","K23","K25","K26","K30","K32","K33","K35","K37","K38","K40","K41"}

def cases(source):
    parts=re.split(r'^<!-- transfer-case: (K\d+) -->\s*\n',source,flags=re.M)
    extracted=[]
    for key,body in zip(parts[1::2],parts[2::2]):
        code=re.findall(r'^```python[ \t]*\n(.*?)^```[ \t]*$',body,re.M|re.S)
        expected=re.findall(r'^```text[ \t]*\n(.*?)^```[ \t]*$',body,re.M|re.S)
        if len(code)!=1 or len(expected)!=1:
            raise ValueError(f'{key}: expected one Python block and one output block')
        if '**Exercise.**' not in body or '<strong>Worked solution</strong>' not in body:
            raise ValueError(f'{key}: exercise or solution missing')
        tree=ast.parse(code[0],filename=key)
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):modules=[a.name.split('.')[0] for a in node.names]
            elif isinstance(node,ast.ImportFrom):modules=[(node.module or '').split('.')[0]]
            else:continue
            if any(name not in sys.stdlib_module_names for name in modules):
                raise ValueError(f'{key}: non-stdlib import {modules}')
        extracted.append((key,code[0],expected[0].strip()))
    keys=[key for key,_,_ in extracted]
    if len(keys)!=19 or set(keys)!=EXPECTED:
        raise ValueError(f'exactly 19 distinct expected cases required: {keys}')
    return extracted

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    document=ROOT/'docs/subject-transfer-workshop.md'
    source=document.read_text(encoding='utf-8-sig')
    rows=[]
    for key,code,expected in cases(source):
        with tempfile.TemporaryDirectory(prefix='ml-subject-transfer-') as name:
            folder=Path(name);program=folder/(key+'.py');program.write_text(code,encoding='utf-8')
            try:
                run=subprocess.run([sys.executable,'-I',str(program)],cwd=folder,
                                   capture_output=True,text=True,encoding='utf-8',timeout=30)
                passed=run.returncode==0 and run.stdout.strip()==expected and not run.stderr.strip()
                row=dict(case=key,status='passed' if passed else 'failed',exit_code=run.returncode,
                         stdout=run.stdout,stderr=run.stderr,expected_stdout=expected,
                         code_sha256=hashlib.sha256(code.encode()).hexdigest())
            except subprocess.TimeoutExpired as error:
                row=dict(case=key,status='failed',error='30-second timeout',detail=str(error))
        rows.append(row)
        print(('PASS' if row['status']=='passed' else 'FAIL')+' '+key)
    passed=sum(row['status']=='passed' for row in rows)
    report=dict(method='actual extraction and isolated subprocess execution of 19 stdlib workbook blocks',
                python=sys.version,platform=sys.platform,source='docs/subject-transfer-workshop.md',
                source_sha256=hashlib.sha256(source.encode()).hexdigest(),
                checked_cases=len(rows),passed_cases=passed,results=rows,
                limits='No human trial, hosted-reader test, external service, or independent replication of the cited paper')
    if args.output:
        output=args.output if args.output.is_absolute() else ROOT/args.output
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f'{passed}/19 subject transfer cases passed')
    if passed!=19:raise SystemExit(1)
if __name__=='__main__':main()
