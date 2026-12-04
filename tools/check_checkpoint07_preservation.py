"""Bind checkpoint07 presentation changes to the immutable checkpoint06 course.

This is a distribution preservation check, not a new depth or learner study.
Only exact registered navigation/cue/figure replacements and independently
inspected plotting deltas can differ from the frozen baseline.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import zipfile
from course_markers import FENCE

ROOT=Path(__file__).resolve().parents[1]
BASELINE='c42b32a91a8f62a54e9d70334874895cebf6b6728b5b85a47115387fd7c15063'
EDITORIAL={'README.md','docs/chapters.md','docs/learning-paths.md','docs/beginner-route.md'}
BLOCK=re.compile(r'^<!-- learning-navigation: start ([A-Za-z0-9.]+) (top|bottom) -->\n.*?^<!-- learning-navigation: end \1 \2 -->\n?',re.M|re.S)
CUE=re.compile(r'<!-- reader-cue: [^>]+-->.*?<!-- /reader-cue -->',re.S)

def sha(raw):return hashlib.sha256(raw).hexdigest()
def load(path):return json.loads((ROOT/path).read_bytes())
def dump_ast(text):return ast.dump(ast.parse(text),include_attributes=False)

def hook_only(before,after):
    """Admit only the specified portable import and presentation call."""
    old=ast.parse(before).body;new=ast.parse(after).body;kept=[];hooks=[]
    for node in new:
        text=ast.unparse(node)
        if isinstance(node,ast.ImportFrom) and node.module=='visual_theme' and [(a.name,a.asname) for a in node.names]==[('style_figure',None)]:hooks.append('import');continue
        if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call):
            c=node.value
            if isinstance(c.func,ast.Name) and c.func.id=='style_figure' and len(c.args)==1 and isinstance(c.args[0],ast.Name) and not c.keywords:hooks.append('apply');continue
            if (text.startswith('sys.path.insert(0, str(Path(__file__).resolve().parents[') and text.endswith(" / 'tools'))")) or text=="sys.path.insert(0, str(Path('tools').resolve()))":
                hooks.append('path');continue
        kept.append(node)
    if not any(isinstance(n,ast.Import) and any(a.name=='sys' for a in n.names) for n in old):
        kept=[n for n in kept if not (isinstance(n,ast.Import) and [(a.name,a.asname) for a in n.names]==[('sys',None)])]
    assert hooks.count('import')==1 and hooks.count('apply')==1 and hooks.count('path')==1,('Unexpected theme hook structure',hooks)
    class TightBounds(ast.NodeTransformer):
        def visit_Call(self,node):
            self.generic_visit(node)
            if isinstance(node.func,ast.Attribute) and node.func.attr=='savefig':
                node.keywords=[kw for kw in node.keywords if not (kw.arg=='bbox_inches' and isinstance(kw.value,ast.Constant) and kw.value.value=='tight') and not (kw.arg=='pad_inches' and isinstance(kw.value,ast.Constant) and kw.value.value==.18)]
            return node
    before=TightBounds().visit(ast.Module(body=old,type_ignores=[]))
    after=TightBounds().visit(ast.Module(body=kept,type_ignores=[]))
    assert ast.dump(before,include_attributes=False)==ast.dump(after,include_attributes=False),'A numerical, label, plot-data or control statement changed beyond the single theme hook and tight export bounds' 

def code_fences(text):
    result=[];opened='';current=[]
    for line in text.replace('\r\n','\n').splitlines():
        match=FENCE.match(line)
        if opened:
            current.append(line)
            if match and match[1][0]==opened[0] and len(match[1])>=len(opened) and not match[2].strip():
                result.append(sha('\n'.join(current).encode()));opened='';current=[]
        elif match:opened=match[1];current=[line]
    assert not opened,'Unclosed instructional code fence'
    return result

def phase_map(text):
    found={};phase=None
    for line in text.splitlines():
        heading=re.match(r'^## Phase ([1-6])\.',line)
        if heading:phase=heading[1]
        lesson=re.match(r'^\d+\. \[([\d.]+) ',line)
        if lesson:found[lesson[1]]=phase
    return found

def canonical(text):
    text=text.replace('\r\n','\n');text=CUE.sub('',text);text=BLOCK.sub('',text)
    return '\n'.join(line.rstrip() for line in text.splitlines() if line.strip())

def reverse_exact(text,changes):
    for change in reversed(changes):
        before=change['before'].replace('\r\n','\n');after=change['after'].replace('\r\n','\n')
        assert text.count(after)==1,('Declared replacement is absent or ambiguous',after[:120])
        text=text.replace(after,before,1)
    return text

def current_report(allow_runtime_outputs=False):
    report=load('evidence/checkpoint07-preservation.json')
    assert report['baseline_archive_sha256']==BASELINE
    for category in ['documents','programs','notebooks','editorial','guards']:
        for row in report[category]:
            raw=(ROOT/row['path']).read_bytes()
            if category=='documents':
                assert sha(canonical(raw.decode('utf-8-sig')).encode())==row['current_canonical_sha256'],('Preserved document changed',row['path'])
                assert code_fences(raw.decode('utf-8-sig'))==row['current_code_fence_hashes'],('Instructional code fence changed',row['path'])
            elif category=='notebooks' and allow_runtime_outputs:
                notebook=json.loads(raw)
                cells=[dict(type=c['cell_type'],source_sha256=sha(''.join(c['source']).encode())) for c in notebook['cells']]
                assert cells==row['source_cells'],('Notebook instructional source changed',row['path'])
            else:assert sha(raw)==row['current_sha256'],('Reviewed artifact changed',category,row['path'])
    for row in report.get('historical_visual_images',[]):
        assert sha((ROOT/row['path']).read_bytes())==row['sha256'],('Historical visual contact sheet changed',row['path'])
    for path,expected in report.get('historical_visual_review_sha256',{}).items():
        assert sha((ROOT/path).read_bytes())==expected,('Historical visual review was changed',path)
    for row in report.get('bound_presentation_receipts',[]):
        assert sha((ROOT/row['path']).read_bytes())==row['current_sha256'],('Presentation receipt changed after preservation review',row['path'])
    return report

def build(archive):
    assert sha(archive.read_bytes())==BASELINE,'Unexpected checkpoint06 baseline'
    footer=load('evidence/markdown-style/footer-return-corrections.json')['files']
    separators=load('evidence/navigation-separator-corrections.json')['files']
    # Plot edits are not a blanket exception. Each must have an independently
    # reviewed before/after binding supplied by this QA role.
    approved=load('evidence/checkpoint07-approved-plot-deltas.json')
    figures=load('evidence/visual-refresh/markdown-edits.json')['files']
    records={n['id']:n for n in load('course-manifest.json')['nodes']}
    documents=[];programs=[];notebooks=[];editorial=[];guards=[];paired_origins=[]
    with zipfile.ZipFile(archive) as z:
        prefix=ROOT.name+'/'
        oldmanifest=json.loads(z.read(prefix+'course-manifest.json'))
        oldrecords={n['id']:n for n in oldmanifest['nodes']}
        assert set(records)==set(oldrecords)
        old_phases=phase_map(z.read(prefix+'docs/beginner-route.md').decode('utf-8-sig'))
        assert len(old_phases)==148 and old_phases==phase_map((ROOT/'docs/beginner-route.md').read_text(encoding='utf-8-sig')),'Beginner phase membership changed'
        for identity,row in oldrecords.items():
            if row.get('pair'):
                image=row['pair']['image']
                paired_origins.append(dict(id=identity,image=image,baseline_image_sha256=sha(z.read(prefix+image)),baseline_code_sha256=row['pair']['code_sha256'],current_code_sha256=records[identity]['pair']['code_sha256']))
        for identity,row in records.items():
            for key in ['path','role','anchor','prerequisites','default_path_order']:
                assert row.get(key)==oldrecords[identity].get(key),('Scope or route changed',identity,key)
        for name in z.namelist():
            if not name.startswith(prefix):continue
            page=name[len(prefix):];path=ROOT/page
            if not path.is_file():raise AssertionError(('Baseline file missing',page))
            old=z.read(name);new=path.read_bytes()
            if page.endswith('.py') and not page.startswith('tools/'):
                mode='identical bytes'
                if new!=old:
                    if page in approved['programs']:
                        receipt=approved['programs'][page]
                        assert sha(old)==receipt['baseline_sha256'] and sha(new)==receipt['current_sha256']
                        assert receipt['judgment']=='plot styling inspected; numerical calculations and observed stdout unchanged'
                        mode='specific independently inspected plot delta'
                    else:
                        hook_only(old.decode('utf-8-sig'),new.decode('utf-8-sig'));mode='AST identical after exact theme hook removal'
                programs.append(dict(path=page,baseline_sha256=sha(old),current_sha256=sha(new),mode=mode))
            if page.endswith('.ipynb'):
                a=json.loads(old);b=json.loads(new)
                aa=[''.join(c['source']) for c in a['cells'] if c['cell_type']=='code'];bb=[''.join(c['source']) for c in b['cells'] if c['cell_type']=='code']
                assert len(aa)==len(bb)
                for i,(before,after) in enumerate(zip(aa,bb)):
                    if dump_ast(before)!=dump_ast(after):hook_only(before,after)
                notebooks.append(dict(path=page,baseline_sha256=sha(old),current_sha256=sha(new),code_cells=len(aa),source_cells=[dict(type=c['cell_type'],source_sha256=sha(''.join(c['source']).encode())) for c in b['cells']],judgment='Every calculation cell AST preserved after exact theme hook removal'))
            if not page.endswith('.md'):continue
            if page in EDITORIAL:
                editorial.append(dict(path=page,baseline_sha256=sha(old),current_sha256=sha(new)));continue
            before=old.decode('utf-8-sig').replace('\r\n','\n');after=new.decode('utf-8-sig').replace('\r\n','\n')
            current_canonical=sha(canonical(after).encode());current_code_fence_hashes=code_fences(after)
            if page in footer:after=reverse_exact(after,footer[page]['replacements'])
            if page in separators:after=reverse_exact(after,separators[page]['replacements'])
            if page in figures:after=reverse_exact(after,figures[page]['replacements'])
            if page in approved['markdown']:
                entry=approved['markdown'][page]
                assert sha(old)==entry['baseline_sha256']
                after=reverse_exact(after,entry['replacements'])
            assert canonical(before)==canonical(after),('Content changed beyond reviewed presentation deltas',page)
            assert code_fences(before)==code_fences(after),('Code fence changed beyond specifically executed styling equivalents',page)
            documents.append(dict(path=page,baseline_sha256=sha(old),current_canonical_sha256=current_canonical,current_code_fence_hashes=current_code_fence_hashes))
        historical_visual_images=[]
        for name in z.namelist():
            relative=name[len(prefix):]
            if relative.startswith('evidence/visual-code/') and relative.endswith('.png'):
                raw=(ROOT/relative).read_bytes();assert raw==z.read(name),('Historical raster evidence changed',relative)
                historical_visual_images.append(dict(path=relative,sha256=sha(raw)))
        assert len(historical_visual_images)==95
        historical_visual_review_sha256={}
        for page in ['evidence/visual-code/full-reviewed.json','evidence/visual-code/sample-reviewed.json']:
            raw=(ROOT/page).read_bytes();assert raw==z.read(prefix+page),('Historical visual review must retain its06 provenance',page)
            historical_visual_review_sha256[page]=sha(raw)
        guardnames=['tools/check_pilot_exercises.py','tools/check_ch03_ch07_exercises.py','tools/check_lessons.py','tools/check_worked_cases.py','tools/check_structure.py']
        for page in guardnames:
            raw=(ROOT/page).read_bytes();assert raw==z.read(prefix+page),('Assessment guard changed',page)
            guards.append(dict(path=page,current_sha256=sha(raw)))
        rows=lambda text:[l.strip() for l in text.splitlines() if re.match(r'^\| \[\d\d\. ',l)]
        assert rows(z.read(prefix+'docs/chapters.md').decode('utf-8-sig'))==rows((ROOT/'docs/chapters.md').read_text(encoding='utf-8-sig')),'Chapter/evidence rows changed'
    bound_presentation_receipts=[dict(path=path,current_sha256=sha((ROOT/path).read_bytes())) for path in ['evidence/checkpoint07-approved-plot-deltas.json','evidence/markdown-style/footer-return-corrections.json','evidence/navigation-separator-corrections.json','evidence/visual-refresh/markdown-edits.json']]
    for row in approved['programs'].values():
        for version in ['before','after']:
            assert sha((ROOT/row[version+'_capture_path']).read_bytes())==row[version+'_capture_sha256']
    report=dict(historical_visual_images=historical_visual_images,historical_visual_review_sha256=historical_visual_review_sha256,paired_origins=paired_origins,bound_presentation_receipts=bound_presentation_receipts,baseline_archive_sha256=BASELINE,method='Immutable06 comparison; exact bounded cue/navigation changes, reversed declared footer/separator/figure text edits; exact theme-hook AST removal; specific plot deltas separately reviewed; five assessment guards unchanged',documents=documents,programs=programs,notebooks=notebooks,editorial=editorial,guards=guards)
    (ROOT/'evidence/checkpoint07-preservation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--baseline-zip',type=Path);args=parser.parse_args()
    report=build(args.baseline_zip) if args.baseline_zip else current_report()
    print(json.dumps(dict(status='passed',baseline_archive_sha256=BASELINE,**{k:len(report[k]) for k in ['documents','programs','notebooks','editorial','guards']}),indent=2))

if __name__=='__main__':main()
