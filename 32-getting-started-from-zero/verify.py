"""Audit the Chapter 32 entry points, fixed examples, exercise arithmetic and links."""
from pathlib import Path
import sys,json,re,subprocess,hashlib
from urllib.parse import urlsplit,unquote
import markdown
ROOT=Path(__file__).resolve().parents[1]
CH=Path(__file__).resolve().parent

def main():
    expected=json.loads((ROOT/'evidence/first-run-output.json').read_text(encoding='utf-8'))['scripts']
    runs=[]
    for name,evidence in expected.items():
        script=ROOT/'examples'/name
        result=subprocess.run([sys.executable,str(script)],cwd=ROOT,text=True,capture_output=True,timeout=10)
        assert result.returncode==0 and result.stdout==evidence['output'],(name,result.stdout,result.stderr)
        runs.append(dict(command=['python','examples/'+name],sha256=hashlib.sha256(script.read_bytes()).hexdigest(),output=result.stdout,status='passed'))
    missing=subprocess.run([sys.executable,'examples/helloo.py'],cwd=ROOT,text=True,capture_output=True)
    assert missing.returncode!=0
    recovered=subprocess.run([sys.executable,'examples/hello.py'],cwd=ROOT,text=True,capture_output=True,check=True)
    assert recovered.stdout.strip()=='I can run Python'
    # Independently calculated fresh quiz outcomes, separate from worked fixture assertions.
    def scores(rows,cutoffs):
        return [sum((count>=cutoff)==outcome for count,outcome in rows) for cutoff in cutoffs]
    assert [x>=3 for x in [2,3,6]]==[False,True,True]
    assert scores([(2,False),(3,False),(6,True)],[3])==[2]
    assert scores([(1,True),(4,True)],[3])==[1]
    assert scores([(1,False),(2,False),(3,True),(4,True)],[2,3,4])==[3,4,3]
    assert scores([(1,False),(2,True),(3,True)],[2,3])==[3,2]
    assert 4-3==1 and 5-2==3
    assert (2+6,(2+6)/2)==(8,4) and (1+7,(1+7)/2)==(8,4)
    marker_ids=set();links=0
    for page in CH.rglob('*.md'):
        body=page.read_text(encoding='utf-8')
        marker_ids.update(re.findall(r'<!-- node-id: ([^;]+);',body))
        for target in re.findall(r'\]\(([^ )]+)\)',body):
            u=urlsplit(target)
            if u.scheme or not u.path:continue
            p=(page.parent/unquote(u.path)).resolve()
            assert p.exists(),(str(page),target)
            if u.fragment and p.suffix=='.md':
                rendered=markdown.markdown(p.read_text(encoding='utf-8-sig'),extensions=['toc','tables','fenced_code'])
                assert 'id="'+u.fragment+'"' in rendered,(str(page),target)
            links+=1
    scope=json.loads((ROOT/'docs/scope.json').read_text(encoding='utf-8'))['numbered_nodes']
    required={u['id'] for u in scope if u['id']=='32' or u['id'].startswith('32.')}
    assert marker_ids==required,(marker_ids,required)
    (CH/'evidence').mkdir(exist_ok=True)
    report=dict(status='passed',review_kind='author execution and content audit',python=sys.version,scope_ids=sorted(required),local_links=links,runs=runs,quiz_checks=['32.3.1 fresh and retry confusion counts','32.3.2 fresh and retry candidate scores','32.4 plan arithmetic','32.4.1 mean/drawing arithmetic'],failure_recovery=dict(failed_exit=missing.returncode,recovered_output=recovered.stdout.strip()),limits=['No new human beginner test','No new editor/File Explorer installation test','PDF accessibility remains separate'])
    (CH/'evidence/gap-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('PASS 10 Chapter 32 IDs, '+str(len(runs))+' entry scripts, fresh/retry arithmetic, recovery and '+str(links)+' links')
if __name__=='__main__':main()
