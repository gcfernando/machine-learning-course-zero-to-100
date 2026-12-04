"""Read-only Markdown structure/accessibility audit (requires requirements-review.txt).

Run from any folder: python tools/check_markdown_accessibility.py
Use --output evidence/accessibility/markdown-inventory.json to retain a snapshot.
This checks source structure, not WCAG conformance or assistive-technology behavior.
"""
from pathlib import Path
from html.parser import HTMLParser
import argparse,collections,json,re
import markdown
ROOT=Path(__file__).resolve().parents[1]

class Structure(HTMLParser):
    def __init__(self):
        super().__init__();self.counts=collections.Counter();self.issues=[];self.tables=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='pre':self.counts['code_blocks']+=1
        if tag=='img':
            self.counts['images']+=1
            alt=attrs.get('alt','').strip()
            if not alt:self.issues.append(('missing_alt',attrs.get('src')))
            elif len(alt)<8:self.issues.append(('short_alt',alt))
            for link in self.links:link['label']=True
        if tag=='table':self.counts['tables']+=1;self.tables.append(0)
        if tag=='th' and self.tables:self.tables[-1]+=1
        if tag=='a' and 'href' in attrs:self.links.append(dict(href=attrs['href'],label=False))
    def handle_data(self,data):
        if data.strip():
            for link in self.links:link['label']=True
    def handle_endtag(self,tag):
        if tag=='table' and self.tables:
            if not self.tables.pop():self.issues.append(('table_without_headers','table'))
        if tag=='a' and self.links:
            link=self.links.pop()
            if not link['label']:self.issues.append(('empty_link',link['href']))

def audit():
    findings=[];totals=collections.Counter();files=[]
    for page in sorted(ROOT.rglob('*.md')):
        if any(x in {'.git','.venv','__pycache__','.pytest_cache'} for x in page.parts):continue
        rel=page.relative_to(ROOT).as_posix();source=page.read_text(encoding='utf-8-sig');totals['markdown_files']+=1;files.append(rel)
        clean=re.sub(r'^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$','',source,flags=re.M|re.S)
        def issue(kind,detail):findings.append(dict(file=rel,kind=kind,detail=detail))
        headings=re.findall(r'^(#{1,6}) (.+)$',clean,re.M)
        h1=sum(len(h)==1 for h,t in headings)
        if h1!=1:issue('h1_count',h1)
        previous=0
        for h,title in headings:
            if previous and len(h)>previous+1:issue('heading_jump',[previous,len(h),title])
            previous=len(h)
        fence=None
        for line in source.splitlines():
            found=re.match(r'^\s*(`{3,}|~{3,})(.*)$',line)
            if found:
                if fence is None:fence=found[1]
                elif found[1][0]==fence[0] and len(found[1])>=len(fence):fence=None
        if fence:issue('unclosed_fence',fence)
        parser=Structure();parser.feed(markdown.markdown(source,extensions=['fenced_code','tables','toc']));totals.update(parser.counts)
        for kind,detail in parser.issues:issue(kind,detail)
        for kind,pattern in [('mojibake',r'\u00c2|\u00e2[\u20ac\u0080]'),('nav_question',r'\] \? \['),('script_html',r'<script\b|<iframe\b|\bonerror=')]:
            hits=re.findall(pattern,clean,re.I)
            if hits:issue(kind,len(hits))
    return dict(method='AI-maintained automated source structure check; no human or screen-reader claim',totals=dict(totals),counts=dict(collections.Counter(x['kind'] for x in findings)),findings=findings,files=files)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path);args=ap.parse_args();report=audit()
    if args.output:
        output=args.output if args.output.is_absolute() else ROOT/args.output
        output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in report.items() if key not in {'findings','files'}},indent=2))
    if report['findings']:print(json.dumps(report['findings'][:30],indent=2));raise SystemExit(1)
if __name__=='__main__':main()
