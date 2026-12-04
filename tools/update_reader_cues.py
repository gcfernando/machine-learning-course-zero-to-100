"""Refresh bounded reader controls while preserving every original source body.

Uses the registered cue and original-body hash to verify preservation before and
 after replacing each cue. Run without --write to verify the generated controls.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from check_reader_cues import original_body

ROOT=Path(__file__).resolve().parents[1]
LINK=re.compile(r'\[([^]]+)\]\(([^)]+)\)')

def render():
    coverage_path=ROOT/'evidence/markdown-style/coverage.json'
    data=json.loads(coverage_path.read_bytes())
    wrappers=json.loads((ROOT/'evidence/markdown-style/reader-cues.json').read_bytes())['wrappers']
    returns=json.loads((ROOT/'evidence/markdown-style/return-links.json').read_bytes())['links']
    nodes={r['id']:r for r in json.loads((ROOT/'course-manifest.json').read_bytes())['nodes']}
    def link(page,label,target,anchor=''):
        href=os.path.relpath(ROOT/target,(ROOT/page).parent).replace(os.sep,'/')
        if ROOT/target==ROOT/page and anchor:href=''
        return '['+label+']('+href+('#'+anchor if anchor else '')+')'
    correction_path=ROOT/'evidence/markdown-style/footer-return-corrections.json'
    corrections=json.loads(correction_path.read_bytes())['files'] if correction_path.exists() else {}
    def verify_body(raw,cue,row):
        expected=row.get('body_after_navigation_sha256',row['before_sha256'])
        body=original_body(raw,cue,expected,row['path'])
        for change in reversed(corrections.get(row['path'],{}).get('replacements',[])):
            after=change['after'].encode('utf-8');before=change['before'].encode('utf-8')
            assert body.count(after)==1, row['path']
            body=body.replace(after,before,1)
        assert hashlib.sha256(body).hexdigest()==row['before_sha256'],row['path']
    results=[]
    for row in data['records']:
        page=row['path']; path=ROOT/page;raw=path.read_bytes()
        old=row.get('cue_literal',wrappers[row['category']])
        verify_body(raw,old,row)
        guidance=[]
        for line in old.splitlines():
            if line.startswith('> ') and not line.startswith('> [!') and not LINK.search(line) and '**Primary next action' not in line:
                guidance.append(re.sub(r'^> [🟩🟦🟪] ', '> ', line))
        entries=returns.get(page,[])
        primary=link(page,'📚 Return to the Chapter 00–40 route','docs/course-route.md')
        secondary=[]; reason='After reading this page'
        if entries:
            entry=entries[0];node=nodes.get(entry['node_id'])
            old_links=LINK.findall(old)
            label=next((label for label,href in old_links if href==entry['href']),'Return to the course route')
            back='['+label+']('+entry['href']+')'
            primary=back
            if row['category']=='practice':reason='After attempting this fresh case'
            elif row['category']=='solution':reason='After comparing your attempt'
            if node and row['category']=='solution' and node.get('quiz',{}).get('retry_path'):
                primary=link(page,'Try the fresh retry — '+node['id'],node['quiz']['retry_path'])
                secondary.append(back)
        if entries:
            secondary.append(link(page,'📚 Chapter 00–40 route','docs/course-route.md'))
        secondary.append(link(page,'🏠 Course home','README.md'))
        kind='TIP' if row['category'] in ['practice','workshop','glossary'] else 'IMPORTANT' if row['category']=='review' else 'NOTE'
        colors={'practice':'🟩','solution':'🟦','sources':'🟦','review':'🟪','workshop':'🟩','navigation':'🟦','glossary':'🟩','guide':'🟦'}
        lines=['<!-- reader-cue: '+row['category']+' -->','','> [!'+kind+']']
        lines.extend(line.replace('> ', '> '+colors[row['category']]+' ',1) if index==0 else line for index,line in enumerate(guidance))
        lines.extend(['>','> **Primary next action · '+reason+'**','> **'+primary+'**','>'])
        lines.extend('> - '+item for item in secondary)
        lines.extend(['','<!-- /reader-cue -->'])
        cue='\n'.join(lines)
        newline='\r\n' if b'\r\n' in raw else '\n'
        old_bytes=old.replace('\n',newline).encode('utf-8')
        new_bytes=cue.replace('\n',newline).encode('utf-8')
        assert raw.count(old_bytes)==1,page
        updated=raw.replace(old_bytes,new_bytes,1)
        verify_body(updated,cue,row)
        results.append((path,updated))
        row['cue_literal']=cue
        row['after_sha256']=hashlib.sha256(updated).hexdigest()
        row['primary_action']=dict(reason=reason,label=LINK.fullmatch(primary)[1],href=LINK.fullmatch(primary)[2])
        row['secondary_controls']=[dict(label=m[0],href=m[1]) for item in secondary for m in LINK.findall(item)]
    return data,results

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write',action='store_true');args=parser.parse_args()
    data,results=render();changed=[]
    for path,raw in results:
        if path.read_bytes()!=raw:
            changed.append(path.relative_to(ROOT).as_posix())
            if args.write:path.write_bytes(raw)
    if args.write:
        (ROOT/'evidence/markdown-style/coverage.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    elif changed:raise SystemExit('Reader controls differ on '+', '.join(changed[:10]))
    print('PASS',len(results),'reader cues with exact original-body restoration and structured navigation targets')

if __name__=='__main__':main()
