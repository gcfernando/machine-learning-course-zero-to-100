"""Check the Chapter 04 fixture outputs, published snippets and local links."""
from pathlib import Path
import sys,subprocess,re,json,hashlib
from urllib.parse import urlsplit,unquote
import markdown
ROOT=Path(__file__).resolve().parents[1]
CH=Path(__file__).resolve().parent

def main():
    nodes=json.loads((ROOT/'docs/fundamentals-nodes.json').read_text(encoding='utf-8'))
    fixtures={u['id']:u for u in json.loads((CH/'evidence/fixtures.json').read_text(encoding='utf-8'))}
    scope=json.loads((ROOT/'docs/scope.json').read_text(encoding='utf-8'))['numbered_nodes']
    assert {u['id'] for u in nodes}=={u['id'] for u in scope if u['id'].startswith('4.')}
    report=[];links=0
    for u in nodes:
        page=ROOT/u['path'];body=page.read_text(encoding='utf-8')
        code=re.search(r'```python\n(.*?)\n```',body,re.S)[1]
        tag=u['id'].replace('.','-');fixture=fixtures[u['id']]
        assert code==fixture['code']
        assert body.count('## Practical quiz')==1
        assert body.index('```python')<body.index('## Practical quiz')
        assert u['quiz']['anchor'] in markdown.markdown(body,extensions=['toc','tables','fenced_code'])
        for purpose,path,key in [('worked',page.parent/'examples'/f'{tag}.py','expected'),('quiz',page.parent/'solutions'/f'{tag}-check.py','qout'),('retry',page.parent/'solutions'/f'{tag}-retry.py','rout')]:
            r=subprocess.run([sys.executable,str(path)],cwd=ROOT,text=True,capture_output=True,timeout=10)
            assert r.returncode==0 and r.stdout.strip()==fixture[key],(u['id'],purpose,r.stdout,r.stderr)
            report.append(dict(node=u['id'],purpose=purpose,command=['python',path.relative_to(ROOT).as_posix()],sha256=hashlib.sha256(path.read_bytes()).hexdigest(),output=r.stdout.strip(),status='passed'))
    for page in CH.rglob('*.md'):
        body=page.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^ )]+)\)',body):
            u=urlsplit(target)
            if u.scheme or not u.path:continue
            p=(page.parent/unquote(u.path)).resolve()
            assert p.exists(),(str(page),target)
            if u.fragment and p.suffix=='.md':
                rendered=markdown.markdown(p.read_text(encoding='utf-8-sig'),extensions=['toc','fenced_code','tables'])
                assert 'id="'+u.fragment+'"' in rendered,(str(page),target)
            links+=1
    (CH/'evidence/verification.json').write_text(json.dumps(dict(status='passed',python=sys.version,platform=sys.platform,commands=report,local_links=links,scope_ids=sorted(fixtures)),indent=2),encoding='utf-8')
    print('PASS 11 scope nodes, 33 exact script results, '+str(links)+' local links')
if __name__=='__main__':main()
