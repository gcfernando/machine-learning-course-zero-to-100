"""Optional ephemeral Linux browser smoke check; requires Playwright+Chromium.
Run from the course root. No HTML is retained. It tests a custom Markdown wrapper,
not GitHub or another hosted reader. Sources/widths/keyboard outcomes are recorded.
"""
from pathlib import Path
import json,re,tempfile,hashlib
import markdown
from playwright.sync_api import sync_playwright
root=Path.cwd();nodes=json.loads((root/'course-manifest.json').read_text(encoding='utf-8'))['nodes'];paths=[]
for i in range(41):
 for identity in [str(i),str(i)+'.1']:
  paths.append(next(n['path'] for n in nodes if n['id']==identity))
css='''body{box-sizing:border-box;font-family:Arial,sans-serif;font-size:16px;line-height:1.6;color:#18323c;background:white;max-width:76ch;margin:auto;padding:20px;overflow-wrap:anywhere}h1{font-size:2rem}img{max-width:100%;height:auto}pre{overflow-x:auto;background:#f3f5f2;padding:12px;white-space:pre}code{font-family:monospace}table{display:block;max-width:100%;overflow-x:auto;border-collapse:collapse}th,td{border:1px solid #97a7ae;padding:8px}blockquote{margin:18px 0;padding:10px 16px;border-left:5px solid #155a76;background:#eef6ff}summary{font-weight:bold;cursor:pointer}a{color:#155a76;text-decoration:underline}a:focus-visible,summary:focus-visible{outline:3px solid #6b2b85;outline-offset:3px}'''
def render(text):
 def details(m):return '<details><summary>'+m[1]+'</summary>'+markdown.markdown(m[2],extensions=['fenced_code','tables','toc'])+'</details>'
 return markdown.markdown(re.sub(r'<details>\s*<summary>(.*?)</summary>(.*?)</details>',details,text,flags=re.S),extensions=['fenced_code','tables','toc'])
rows=[]
with sync_playwright() as pw,tempfile.TemporaryDirectory(prefix='md-browser-review-') as name:
 browser=pw.chromium.launch(headless=True);page=browser.new_page()
 for rel in paths:
  source=root/rel;text=source.read_text(encoding='utf-8');html='<html lang="en"><head><meta charset="utf-8"><base href="'+source.parent.as_uri()+'/"><style>'+css+'</style></head><body><main>'+render(text)+'</main></body></html>'
  target=Path(name)/'review.html';target.write_text(html,encoding='utf-8')
  for width in [390,1100]:
   page.set_viewport_size(dict(width=width,height=900));page.goto(target.as_uri(),wait_until='load')
   result=page.evaluate('''()=>({viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,h1:document.querySelectorAll('h1').length,images:Array.from(document.images).map(i=>({loaded:i.complete&&i.naturalWidth>0,alt:i.alt})),scrollableCode:Array.from(document.querySelectorAll('pre')).filter(i=>i.scrollWidth>i.clientWidth).length})''')
   result.update(path=rel,width=width,source_sha256=hashlib.sha256(text.encode()).hexdigest())
   if not rows:
    page.keyboard.press('Tab')
    result['initialTabNavigation']=page.evaluate("()=>({tag:document.activeElement.tagName,href:document.activeElement.getAttribute('href'),outlineStyle:getComputedStyle(document.activeElement).outlineStyle,outlineWidth:getComputedStyle(document.activeElement).outlineWidth})")
    assert result['initialTabNavigation']['tag'] in {'A','SUMMARY'},result
    assert result['initialTabNavigation']['outlineStyle']!='none',result
   summary=page.locator('details summary').first
   if summary.count():
    summary.focus();before=summary.evaluate('(s)=>s.parentElement.open');page.keyboard.press('Space');after=summary.evaluate('(s)=>s.parentElement.open');result['keyboardDisclosure']=dict(focused=summary.evaluate('(s)=>document.activeElement===s'),before=before,after=after)
   if result['scrollWidth']>width:raise AssertionError(('page overflow',result))
   if any(not i['loaded'] or not i['alt'] for i in result['images']):raise AssertionError(('image',result))
   if 'keyboardDisclosure'in result and (not result['keyboardDisclosure']['focused'] or result['keyboardDisclosure']['before']==result['keyboardDisclosure']['after']):raise AssertionError(('keyboard',result))
   rows.append(result)
 print('PASS',len(rows),'custom-wrapper browser cases',browser.version)
 output=root/'evidence/accessibility/linux-browser-smoke.json';output.parent.mkdir(exist_ok=True);output.write_text(json.dumps(dict(browser=browser.version,renderer='Playwright Chromium custom temporary Markdown wrapper; no hosted-reader or screen-reader claim',cases=rows),indent=2),encoding='utf-8');browser.close()
