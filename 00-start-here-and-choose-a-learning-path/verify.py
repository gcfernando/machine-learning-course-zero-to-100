"""Verify Chapter 00 fixtures, exact published commands and local navigation."""
from pathlib import Path
import sys, subprocess, re, json, hashlib
from urllib.parse import urlsplit,unquote
import markdown
ROOT=Path(__file__).resolve().parents[1]
CH=Path(__file__).resolve().parent
EXPECTED={
'0.1':['Chapter 32\nTopic 32.1\nSection 32.1.1','32.2.1\n32-getting-started-from-zero/02-python-setup/01-verify-and-run.md','32.3.2\n32-getting-started-from-zero/03-first-prediction/02-learn-a-rule.md'],
'0.2':['32.1.1 Save a file\n32.2.1 Run Python\n33.1.1 Compare units','32.2.1\npython --version','32.3.2\nReserve evaluation rows until the rule is fixed'],
'0.3':['First: Phase 4\nThen: 20.2 and Chapter 36\nProject: 23.3.3','Phase 5\n37 with 33.4','25 through 29\nMeasure batch recovery'],
'0.4':['7\nTrue','9\nTrue','7\nFalse'],
'0.5':['2\n22','2\n24','2\n20'],
'0.6':['5','7','6'],
'0.7':['12\nTrue','11\n10\nTrue','11\nTrue']}
def main():
    nodes=json.loads((ROOT/'docs/orientation-nodes.json').read_text(encoding='utf-8'))
    results=[];link_count=0
    for node in nodes:
        page=ROOT/node['path'];body=page.read_text(encoding='utf-8')
        code=re.search(r'```python\n(.*?)\n```',body,re.S)[1]
        worked=page.parent/'examples/worked.py'
        assert code.strip()==worked.read_text(encoding='utf-8').strip()
        html=markdown.markdown(body,extensions=['toc','tables','fenced_code'])
        assert html.count('id="'+node['quiz']['anchor']+'"')==1
        assert body.count('## Practical quiz')==1
        for i,script in enumerate([worked,page.parent/'solutions/check.py',page.parent/'solutions/check-retry.py']):
            args=[sys.executable,str(script)]
            p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=10)
            assert p.returncode==0 and p.stdout.strip()==EXPECTED[node['id']][i],(node['id'],p.stdout,p.stderr)
            results.append(dict(node=node['id'],script=script.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(script.read_bytes()).hexdigest(),output=p.stdout.strip(),status='passed'))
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
            link_count+=1
    table=(CH/'02-exact-default-path/README.md').read_text(encoding='utf-8')
    source=(ROOT/'docs/learning-paths.md').read_text(encoding='utf-8')
    a=source.index('| Phase |');b=source.index('\n\nUse §39.1',a)
    assert source[a:b] in table and table.index('| Phase |')<table.index('## Practical quiz')
    assert table.count('| 1. Set up')==1
    proof=dict(status='passed',python=sys.version,platform=sys.platform,commands=results,local_links=link_count,checks=['worked blocks match executable source','independent exact expected values','quiz anchors','all chapter local file and anchor links','exact curriculum phase table before quiz'])
    (CH/'evidence/verification.json').write_text(json.dumps(proof,indent=2),encoding='utf-8')
    print('PASS 21 exact command results, '+str(link_count)+' local links, seven quizzes, phase-table fidelity')
if __name__=='__main__':main()
