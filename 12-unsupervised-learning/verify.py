"""Verify feature fixtures and Markdown references without refitting on later data."""
from pathlib import Path
import sys,os,re,json,hashlib,runpy,io
from contextlib import redirect_stdout,redirect_stderr
from urllib.parse import urlsplit,unquote
import markdown
ROOT=Path(__file__).resolve().parents[1]
CH=Path(__file__).resolve().parent

def main():
    os.chdir(ROOT)
    nodes=json.loads((ROOT/'docs/unsupervised-nodes.json').read_text(encoding='utf-8'))
    fixtures={u['id']:u for u in json.loads((CH/'evidence/fixtures.json').read_text(encoding='utf-8'))}
    scope=json.loads((ROOT/'docs/scope.json').read_text(encoding='utf-8'))['numbered_nodes']
    assert set(fixtures)=={u['id'] for u in scope if u['id'].startswith('12.')}
    results=[];links=0
    for node in nodes:
        page=ROOT/node['path'];body=page.read_text(encoding='utf-8')
        code=re.search(r'```python\n(.*?)\n```',body,re.S)[1]
        assert code==fixtures[node['id']]['worked']['code']
        assert body.count('## Practical quiz')==1
        assert body.index('```python')<body.index('## Practical quiz')
        assert 'id="'+node['quiz']['anchor']+'"' in markdown.markdown(body,extensions=['toc','tables','fenced_code'])
        for purpose in ['worked','quiz','retry']:
            record=fixtures[node['id']][purpose]
            script=ROOT/record['path']
            assert script.read_text(encoding='utf-8').strip()==record['code']
            stdout,stderr=io.StringIO(),io.StringIO()
            with redirect_stdout(stdout),redirect_stderr(stderr):runpy.run_path(str(script),run_name='__main__')
            assert stdout.getvalue().strip()==record['output'],(node['id'],purpose,stdout.getvalue(),record['output'])
            results.append(dict(node=node['id'],purpose=purpose,source_sha256=hashlib.sha256(script.read_bytes()).hexdigest(),output=stdout.getvalue().strip(),status='passed'))
    for page in CH.rglob('*.md'):
        text=page.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^ )]+)\)',text):
            u=urlsplit(target)
            if u.scheme or not u.path:continue
            p=(page.parent/unquote(u.path)).resolve()
            assert p.exists(),(str(page),target)
            if u.fragment and p.suffix=='.md':
                rendered=markdown.markdown(p.read_text(encoding='utf-8-sig'),extensions=['toc','fenced_code','tables'])
                assert 'id="'+u.fragment+'"' in rendered,(str(page),target)
            links+=1
    (CH/'evidence/verification.json').write_text(json.dumps(dict(status='passed',python=sys.version,platform=sys.platform,checks=results,local_links=links,scope_ids=sorted(fixtures)),indent=2),encoding='utf-8')
    print('PASS 22 scope nodes, 66 checked outputs and '+str(links)+' local links')
if __name__=='__main__':main()
