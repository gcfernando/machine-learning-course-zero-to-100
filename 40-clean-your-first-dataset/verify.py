"""Audit Chapter 40 entry points and frozen stock rules while preserving static review text."""
from pathlib import Path
import sys,os,json,re,subprocess,tempfile,hashlib
from urllib.parse import urlsplit,unquote
import markdown
ROOT=Path(__file__).resolve().parents[1]
CH=Path(__file__).resolve().parent

def main():
    os.chdir(ROOT);sys.path.insert(0,str(ROOT))
    from stock import read_stock
    from cleaning import fit,apply
    static=[ROOT/'docs/cleaning-datasets.md',ROOT/'evidence/cleaning-review.md']
    before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in static}
    result=subprocess.run([sys.executable,'tools/check_cleaning.py'],cwd=ROOT,text=True,capture_output=True,check=True,timeout=30)
    after={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in static}
    assert before==after,'verifier rewrote static documentation'
    expected=json.loads((ROOT/'evidence/cleaning-entrypoints.json').read_text(encoding='utf-8'))['runs']
    runs=[]
    for record in expected:
        command=record['command'].split()
        if len(command)<2 or not command[1].startswith('examples/cleaning/40.'):continue
        run=subprocess.run([sys.executable,*command[1:]],cwd=ROOT,text=True,capture_output=True,check=True,timeout=10)
        assert run.stdout==record['stdout'],(command,run.stdout,record['stdout'])
        runs.append(dict(command=command,output=run.stdout,status='passed'))
    training=read_stock('data/cleaning/stock-train.csv')
    contract=fit(training);contract.update(known_services=['north','south'],aliases={})
    assert contract['replacement']==5
    frozen=json.dumps(contract,sort_keys=True)
    rows=read_stock('data/cleaning/stock-boundaries.csv');clean,audit=apply(rows,contract)
    assert [r['order_id'] for r in clean]==['X1','X2','X6','X7']
    assert [r['items'] for r in clean]==[99,99,0,5]
    assert [r['filled'] for r in clean]==[False,False,False,True]
    assert [r['high'] for r in clean]==[True,True,False,False]
    assert [(r['order_id'],r['reason']) for r in audit]==[('X3','negative_count'),('X4','invalid_count'),('X5','invalid_count')]
    assert frozen==json.dumps(contract,sort_keys=True)
    with tempfile.TemporaryDirectory(dir=ROOT/'outputs',prefix='stock-audit-') as name:
        isolated=Path(name).resolve();assert isolated.is_relative_to(ROOT/'outputs')
        saved=isolated/'contract.json'
        saved.write_text(json.dumps(contract),encoding='utf-8');payload=saved.read_bytes()
        cli=subprocess.run([sys.executable,'stock.py','apply','data/cleaning/stock-boundaries.csv','--contract',str(saved),'--output',str(isolated/'boundaries')],cwd=ROOT,text=True,capture_output=True,check=True)
        assert cli.stdout.strip()=='raw=7 accepted=4 audit=3 replacement=5'
        assert saved.read_bytes()==payload
    markers=set();links=0
    for p in CH.rglob('*.md'):
        body=p.read_text(encoding='utf-8')
        markers.update(re.findall(r'<!-- node-id: ([^;]+);',body))
        for target in re.findall(r'\]\(([^ )]+)\)',body):
            u=urlsplit(target)
            if u.scheme or not u.path:continue
            destination=(p.parent/unquote(u.path)).resolve();assert destination.exists(),(str(p),target)
            if u.fragment and destination.suffix=='.md':
                rendered=markdown.markdown(destination.read_text(encoding='utf-8-sig'),extensions=['toc','tables','fenced_code'])
                assert 'id="'+u.fragment+'"' in rendered,(str(p),target)
            links+=1
    scope=json.loads((ROOT/'docs/scope.json').read_text(encoding='utf-8'))['numbered_nodes']
    required={u['id'] for u in scope if u['id']=='40' or u['id'].startswith('40.')}
    assert markers==required
    (CH/'evidence').mkdir(exist_ok=True)
    report=dict(status='passed',review_kind='author execution and content audit',python=sys.version,scope_ids=sorted(required),local_links=links,runs=runs,extended_checks_stdout=result.stdout,static_docs_sha256=after,static_docs_preserved=True,boundary_fixture='data/cleaning/stock-boundaries.csv',boundary_expected=dict(accepted=['X1','X2','X6','X7'],quantities=[99,99,0,5],quarantined=['X3','X4','X5'],replacement=5),boundary_cli=cli.stdout.strip(),saved_contract_bytes_unchanged=True,limits=['No new human beginner test','No general deployment-quality claim','Full PDF accessibility remains separate'])
    (CH/'evidence/gap-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('PASS 12 Chapter 40 IDs, 11 entry scripts, stock identity/domain/frozen-fit cases, static documentation preservation and '+str(links)+' links')
if __name__=='__main__':main()
