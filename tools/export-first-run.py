from pathlib import Path
import fitz,markdown,re,json,subprocess,sys,hashlib
r=Path(__file__).resolve().parents[1];c=r/'32-getting-started-from-zero'
# Each instructional page keeps its quiz in reading order. Folded hints and inline
# answers move into a final answer key in the print edition.
pages=[c/'README.md']
for folder in sorted(c.glob('0*')):
    pages.append(folder/'README.md');pages.extend(sorted(folder.glob('0*.md')))
    if folder.name=='02-python-setup':
        pages.extend([r/'33-math-bridge/README.md',r/'33-math-bridge/01-arithmetic/README.md',r/'33-math-bridge/01-arithmetic/01-compare-units.md'])
answers=[]; sections=[]
for index,p in enumerate(pages):
    s=p.read_text(encoding='utf-8'); s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    extracted=re.findall(r'<details>.*?</details>',s,flags=re.S)
    for answer in extracted:
        answers.append((p,answer))
    s=re.sub(r'<details>.*?</details>','See the answer key after the lessons.',s,flags=re.S)
    s='<a id="page-'+str(index)+'"></a>\n\n'+s
    sections.append((p,s))
for p in sorted(c.glob('*/solutions/*.md'))+sorted(c.glob('*/practice/*.md')):
    sections.append((p,p.read_text(encoding='utf-8')))
for p,s in answers:
    sections.append((p,'## Optional help for '+p.parent.name+' / '+p.stem+'\n\n'+s))
html=[]
for p,s in sections:
    s=s.replace('<details>','<div>').replace('</details>','</div>').replace('<summary>','<p><b>').replace('</summary>','</b></p>')
    h=markdown.markdown(s,extensions=['fenced_code','tables'])
    def image(m):return 'src="'+(p.parent/m.group(1)).resolve().relative_to(r).as_posix()+'"'
    h=re.sub(r'src="([^"]+)"',image,h)
    from PIL import Image
    def size_image(m):
        asset=r/m.group(1)
        with Image.open(asset) as bitmap:
            height=400*bitmap.height/bitmap.width
        return m.group(0)[:-1]+' style="width:400px;height:'+str(height)+'px">'
    h=re.sub(r'<img[^>]*src="([^"]+)"[^>]*>',size_image,h)
    def link(m):
        target=m.group(1)
        if target.startswith(('https:','http:','#')):return m.group(0)
        path,_,anchor=target.partition('#')
        dest=(p.parent/path).resolve()
        try: node=pages.index(dest)
        except ValueError:
            # Keep canonical companion paths relative to the PDF location.
            import os
            return 'href="'+os.path.relpath(dest,r/'exports').replace('\\','/')+('#'+anchor if anchor else '')+'"'
        return 'href="#page-'+str(node)+'"'
    h=re.sub(r'href="([^"]+)"',link,h)
    html.append('<article>'+h+'</article>')
css='body {font-family:sans-serif;font-size:10pt;line-height:1.35;color:#172a35} article {page-break-before:always} h1 {font-size:21pt} h2 {font-size:14pt} pre {font-family:monospace;font-size:8pt;white-space:pre-wrap;background-color:#f0f1f0;padding:7pt}  table {border-collapse:collapse} td,th {border:1px solid #999;padding:5pt} a {color:#18536c}'
story=fitz.Story(''.join(html),user_css=css,archive=fitz.Archive(str(r)))
def rectfn(rect_num,filled):
    box=fitz.paper_rect('a4')
    return box,box+(40,40,-40,-40),None
doc=story.write_with_links(rectfn)
doc.set_metadata({'title':'Machine Learning Zero to 100 - First Run Pilot','author':'Course production team','subject':'Beginner lessons, practical quizzes, answer key and retries'})
doc.set_language('en')
headings=[]
for source in pages:
    heading=re.search(r'^# (.+)$',source.read_text(encoding='utf-8'),re.M).group(1)
    for number,pdf_page in enumerate(doc):
        if heading in pdf_page.get_text():
            headings.append([1,heading,number+1])
            break
headings.sort(key=lambda item:item[2])
doc.set_toc(headings)
out=r/'exports/first-run.pdf'
doc.save(out)
for n in [0,min(8,len(doc)-1),len(doc)-1]:doc[n].get_pixmap(matrix=fitz.Matrix(.8,.8)).save(r/f'evidence/first-run-page-{n+1}.png')
text=''.join(p.get_text() for p in doc)
assert 'Practical quiz 32.3.2' in text
assert 'Answer for 32.3.2' in text
report={'python':sys.version,'platform':sys.platform,'pdf_pages':len(doc),'selectable_text':True,'language':'en','tagged_structure':'pending','scripts':{}}
for script in ['hello.py','compare.py','one_order.py','count_training.py','first_run.py','first_fitted_rule.py','topic-32.1.py','topic-32.2.py','topic-32.3.py']:
    path=r/'examples'/script
    if not path.exists():continue
    result=subprocess.run([sys.executable,str(path)],capture_output=True,text=True,check=True)
    report['scripts'][script]={'output':result.stdout,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
assert [i>=3 for i in [2,3,6]]==[False,True,True]
assert sum(p==y for p,y in zip([False,True,True],[False,False,True]))==2
assert [sum((i>=t)==y for i,y in [(1,False),(2,False),(3,True),(4,True)]) for t in [2,3,4]]==[3,4,3]
assert [sum((i>=t)==y for i,y in [(1,False),(2,True),(3,True)]) for t in [2,3]]==[3,2]
assert [i>=3 for i in [1,4]]==[False,True]
report['quiz_checks']='Topic comparison and 32.3.1/32.3.2/retry calculations passed assertions. Greeting/path output checked by script. Setup actions need an author walkthrough.'
(r/'evidence/first-run-output.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(doc),'scripts':len(report['scripts']),'assertions':'passed'},indent=2))
