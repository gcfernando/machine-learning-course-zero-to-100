from pathlib import Path
import json
import re
import fitz
import markdown

root=Path(__file__).resolve().parents[1]
pages=[root/'07-data-cleaning-and-preprocessing/04-handling-outliers'/name for name in ['README.md','01-detection-methods.md','02-handling-strategies.md','03-choose-a-response.md']]
nodes=json.loads((root/'docs/cleaning-nodes.json').read_text(encoding='utf-8'))
pages += [root/'40-clean-your-first-dataset/README.md']+[root/n['path'] for n in nodes]
answers=[]
for path in pages:
    answers += sorted((path.parent/'solutions').glob('*.md'))
    answers += sorted((path.parent/'practice').glob('*.md'))
pages+=list(dict.fromkeys(answers))
pages.append(root/'docs/cleaning-sources.md')
ids={path.resolve():'page-'+str(i) for i,path in enumerate(pages)}
html=['<h1>Outliers and cleaning pilot</h1><p>Machine Learning Zero to 100. Begin with the meter readings, then clean the order records and attempt the stock tasks. Answers follow the teaching pages.</p>']
html.append('<p>Canonical editable Markdown accompanies this export. The statistical and fitted-detector examples include worked prerequisite bridges. This PDF covers the outlier and cleaning pilot. Complete course progression remains pending.</p>')
deferred_answers=[]
for i,path in enumerate(pages):
    body=path.read_text(encoding='utf-8')
    body=re.sub(r'<!--.*?-->','',body,flags=re.S)
    owner_match=re.search(r"^# (.+)$",body,re.M)
    owner_title=owner_match.group(1) if owner_match else path.stem
    # Keep worked answers in the print answer key instead of opening a foldout inline.
    def defer_answer(match):
        summary,answer=match.groups()
        if "answer" not in summary.lower():
            return match.group(0)
        anchor=f"inline-answer-{i}-{len(deferred_answers)}"
        deferred_answers.append((anchor,"Answer key","### "+owner_title+"\n\n"+answer))
        return f'<p><a href="#{anchor}">{summary} in answer key</a></p>'
    body=re.sub(r"<details><summary>(.*?)</summary>(.*?)</details>",defer_answer,body,flags=re.S)
    # Keep hints visible in print with an explicit label.
    body=re.sub(r'<details><summary>(.*?)</summary>',r'**\1**',body)
    body=body.replace('</details>','')
    def img(m):
        asset=(path.parent/m[2]).resolve()
        return f'<img src="{asset.relative_to(root).as_posix()}" width="455"><p class="caption">{m[1]}</p>'
    body=re.sub(r'!\[([^]]*)\]\(([^)]+)\)',img,body)
    def link(m):
        label,target=m.groups()
        if target.startswith('http'): return m[0]
        dest=(path.parent/target.split('#')[0]).resolve()
        if dest in ids:return f'[{label}](#{ids[dest]})'
        return f'{label} (repository path {dest.relative_to(root).as_posix() if dest.is_relative_to(root) else target})'
    body=re.sub(r'(?<!!)\[([^]]+)\]\(([^)]+)\)',link,body)
    rendered=markdown.markdown(body,extensions=['fenced_code','tables'])
    rendered=rendered.replace('<h1>',f'<h1 id="{ids[path.resolve()]}">',1)
    if path.name == 'cleaning-sources.md':
        rendered='<div style="font-size:8pt">'+rendered+'</div>'
    html.append('<section>'+rendered+'</section>')
for anchor,summary,answer in deferred_answers:
    rendered_answer=markdown.markdown(answer,extensions=['fenced_code','tables'])
    html.append(f'<section><h1 id="{anchor}">{summary}</h1>'+rendered_answer+'</section>')
css='''body{font-family:sans-serif;font-size:10pt;line-height:1.35;color:#18323c}h1{font-size:23pt}h2{font-size:17pt}h3{font-size:13pt}section{page-break-before:always}pre{font-family:monospace;font-size:8pt;white-space:pre-wrap;background:#f3f5f2;padding:8pt}img{margin-top:8pt}p.caption{font-size:9pt}table{border-collapse:collapse}td,th{border:1px solid #bbb;padding:4pt}a{color:#155a76}'''
story=fitz.Story(''.join(html), user_css=css, archive=fitz.Archive(str(root)))
paper=fitz.paper_rect('a4')
def rectfn(rect_num,filled):
    return paper, paper+(40,40,-40,-40),None
doc=story.write_with_links(rectfn)
doc.set_metadata({'title':'Machine Learning Zero to 100 - Outliers and Cleaning Pilot','author':'Course production team','subject':'Beginner practice, quizzes, answers and retries'})
doc.set_toc([[1,'Outliers and cleaning pilot',1]])
doc.set_language('en')
target=root/'exports/outliers-and-cleaning.pdf'
doc.save(target)
text=''.join(page.get_text() for page in doc)
assert 'Practical quiz' in text and 'Worked answer for 40.4.1' in text
samples=[]
for n in [0,1,5,10,len(doc)-1]:
    if n>=len(doc):continue
    name=f'cleaning-page-{n+1}.png'
    doc[n].get_pixmap(matrix=fitz.Matrix(.9,.9)).save(root/'evidence'/name)
    samples.append(name)
report={'pages':len(doc),'selectable_text':True,'language':'en','links':sum(len(p.get_links()) for p in doc),'structure_tags':'unavailable in this export path','visual_samples':samples,'all_page_visual_review':'pending','file':'exports/outliers-and-cleaning.pdf'}
(root/'evidence/cleaning-pdf.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(report)
