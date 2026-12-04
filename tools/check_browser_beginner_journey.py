"""Chromium reader helpers and a compatibility entry point for the current sequential journey.

Install Python-Markdown and Playwright in the review environment. Use a managed
Chromium (`python -m playwright install chromium`) or pass --browser-executable.
All Markdown is rendered in memory by a loopback-only server; no HTML is retained.
This custom reader is not a test of GitHub, an editor, or human learning outcomes.
"""
from contextlib import contextmanager
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import argparse
import html
import importlib.metadata
import json
import mimetypes
from pathlib import Path
import platform
import re
import sys
import threading
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIRST = ["32.1.1", "32.2.1", "33.1.1", "32.3.1", "32.3.2", "32.4.1", "33.2.1"]
CSS = """
:root {color-scheme:light dark; --fg:#18323c;--bg:#fff;--link:#155a76;--panel:#edf5fb;--border:#155a76}
* {box-sizing:border-box} body{font-family:system-ui,Arial,sans-serif;font-size:16px;line-height:1.65;color:var(--fg);background:var(--bg);max-width:76ch;margin:auto;padding:20px;overflow-wrap:anywhere}
h1{font-size:clamp(1.7rem,5vw,2.25rem);line-height:1.25} h2,h3{line-height:1.3}
a{color:var(--link);text-decoration:underline;text-underline-offset:.14em}
a:focus-visible,summary:focus-visible{outline:3px solid #9a55dc;outline-offset:3px}
.callout.note{--border:#155a76}.callout.tip{--border:#087f71;background:#edf7f0}.callout.important{--border:#7543a4;background:#f5eefb}.callout-label{color:var(--border)}
img{max-width:100%;height:auto} pre{overflow-x:auto;background:var(--panel);padding:12px;white-space:pre;max-width:100%}
code{font-family:ui-monospace,Consolas,monospace} table{display:block;max-width:100%;overflow-x:auto;border-collapse:collapse}
th,td{border:1px solid #788f9b;padding:8px}blockquote{margin:18px 0;padding:10px 16px;border-left:5px solid var(--border);background:var(--panel)}
body:has(>main.course-readme){max-width:1400px}
.course-readme>*{max-width:38rem;margin-left:auto;margin-right:auto}
.course-readme table:has(>thead>tr>th:nth-child(5):last-child){width:max-content;max-width:100%;overflow-x:auto;overflow-wrap:normal;word-break:normal}
.course-readme table:has(>thead>tr>th:nth-child(5):last-child) th{white-space:nowrap}
.course-readme table:has(>thead>tr>th:nth-child(5):last-child) td{min-width:5rem;max-width:19rem;white-space:normal}
.course-readme table:has(>thead>tr>th:nth-child(5):last-child) td:has(a){min-width:12rem}
blockquote p{margin:.35em 0}summary{font-weight:bold;cursor:pointer}.callout-label{display:block;font-size:.85em;letter-spacing:.03em}
@media(prefers-color-scheme:dark){:root{--fg:#e4edf5;--bg:#13212c;--link:#8ed0ff;--panel:#203544;--border:#8ed0ff}}
@media(prefers-color-scheme:dark){.callout.note{--border:#8ed0ff}.callout.tip{--border:#8ee1bf;background:#173c35}.callout.important{--border:#d3aff5;background:#332744}}
"""


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def normalized(value):
    return " ".join(value.split())


def signature(url):
    value = urlsplit(url)
    return unquote(value.path).lstrip("/"), unquote(value.fragment)


def source_hash(root, path):
    return sha256((root / path).read_bytes()).hexdigest()


@contextmanager
def reader_server(root, markdown):
    class Reader(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            path = unquote(urlsplit(self.path).path).lstrip("/") or "README.md"
            source = (root / path).resolve()
            if not source.is_relative_to(root) or not source.is_file():
                self.send_error(404)
                return
            if source.suffix.lower() == ".md":
                text = source.read_text(encoding="utf-8-sig")
                body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "md_in_html"])
                body = re.sub(r"<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]",
                              lambda m:'<blockquote class="callout '+m[1].lower()+'"><p><strong class="callout-label">'+m[1]+'</strong>', body)
                title = re.search(r"(?m)^# (.+)$", text)
                title = title[1] if title else source.stem
                main_class = ' class="course-readme"' if path == "README.md" else ""
                payload = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                           '<meta name="viewport" content="width=device-width, initial-scale=1">'
                           '<title>'+html.escape(title)+'</title><style>'+CSS+'</style></head>'
                           '<body><main'+main_class+'>'+body+'</main></body></html>').encode("utf-8")
                kind = "text/html; charset=utf-8"
            else:
                payload = source.read_bytes()
                kind = mimetypes.guess_type(source.name)[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Reader)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(5)
        require(not thread.is_alive(), "reader server did not stop")


def links(page):
    return page.locator("main a[href]").evaluate_all("""items => items.map((a,index)=>({index,href:a.href,label:(a.innerText||a.textContent||'').trim()}))""")


def click_destination(page, target, label_pattern=None):
    choices = [item for item in links(page) if signature(item["href"]) == target
               and (label_pattern is None or re.search(label_pattern, item["label"], re.I))]
    require(choices, {"missing_destination":target,"label_pattern":label_pattern,"page":page.url})
    choice = choices[0]
    anchor = page.locator("main a[href]").nth(choice["index"])
    anchor.focus()
    focus = anchor.evaluate("a=>({focused:document.activeElement===a,outline:getComputedStyle(a).outlineStyle,label:a.innerText})")
    require(focus["focused"] and focus["outline"] != "none", {"unusable_keyboard_focus":choice})
    anchor.press("Enter")
    page.wait_for_url(lambda u:signature(str(u)) == target)
    page.wait_for_load_state("load")
    return {"label":normalized(choice["label"]),"target":list(target),"keyboard_activated":True}


def inspect_primary(page, expected, label_pattern):
    """Check the visible primary action without treating decorative bold as controls."""
    callout=page.locator("main > blockquote").first
    primary=callout.locator("strong a[href]")
    require(primary.count()==1,{"ambiguous_primary_links":primary.count(),"page":page.url})
    item=primary.evaluate("a=>({label:a.innerText,href:a.href,top:a.getBoundingClientRect().top,bottom:a.getBoundingClientRect().bottom,width:a.getBoundingClientRect().width,viewportHeight:innerHeight,fontWeight:getComputedStyle(a).fontWeight})")
    require(signature(item["href"])==expected,{"wrong_primary":item,"expected":expected})
    require(re.search(label_pattern,item["label"],re.I),{"unclear_primary_label":item})
    require(item["top"]>=0 and item["bottom"]<=item["viewportHeight"],{"primary_outside_initial_view":item})
    require(int(item["fontWeight"])>=600,{"primary_not_emphasized":item})
    return item


def contrast(first, second):
    def luminance(rgb):
        channels = [v / 255 for v in rgb]
        transformed = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
        return sum(a * b for a,b in zip(transformed,[.2126,.7152,.0722]))
    a,b=sorted([luminance(first),luminance(second)])
    return (b+.05)/(a+.05)


def inspect_page(page, root, path, width, theme):
    page.locator("main").wait_for()
    page.locator("h1").first.wait_for()
    page.wait_for_function("Array.from(document.images).every(i=>i.complete)")
    measured = page.evaluate("""()=>{
      const style=getComputedStyle(document.body), rgb=s=>s.match(/[\\d.]+/g).slice(0,3).map(Number);
      return {viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,clientWidth:document.documentElement.clientWidth,
      fontSize:parseFloat(style.fontSize),lineHeight:parseFloat(style.lineHeight),foreground:rgb(style.color),background:rgb(style.backgroundColor),
      h1:document.querySelectorAll('h1').length, main:document.querySelectorAll('main').length,
      images:Array.from(document.images).map(i=>({loaded:i.complete&&i.naturalWidth>0,alt:i.alt.trim(),source:i.getAttribute('src'),naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,renderedWidth:i.getBoundingClientRect().width,renderedHeight:i.getBoundingClientRect().height})),
      unnamedLinks:Array.from(document.querySelectorAll('main a[href]')).filter(a=>!(a.innerText||a.textContent||a.getAttribute('aria-label')||'').trim()).length,
      containedOverflow:Array.from(document.querySelectorAll('pre,table')).filter(x=>x.scrollWidth>x.clientWidth+1).length};} """)
    require(measured["scrollWidth"] <= measured["clientWidth"]+1, {"page_overflow":path,"measurements":measured})
    require(measured["fontSize"] >= 16 and measured["lineHeight"] >= 1.4*measured["fontSize"], {"small_text":path,"measurements":measured})
    require(measured["h1"] == measured["main"] == 1, {"landmarks_or_title":path,"measurements":measured})
    require(measured["unnamedLinks"] == 0, {"unnamed_links":path})
    require(all(i["loaded"] and i["alt"] for i in measured["images"]), {"image_failure":path,"images":measured["images"]})
    ratio=contrast(measured["foreground"],measured["background"])
    require(ratio >= 4.5, {"body_contrast":ratio,"page":path})
    measured.update(path=path,width=width,theme=theme,bodyContrast=round(ratio,2),source_sha256=source_hash(root,path))
    return measured


def audit(root, browser_executable, result):
    """Run the current beginner-facing navigation tests using the original call interface."""
    from check_browser_sequential_journey import audit as check_route
    result.update(check_route(root, browser_executable))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--browser-executable",type=Path,help="Optional installed Chromium-family browser; otherwise use Playwright-managed Chromium.")
    parser.add_argument("--report",type=Path,help="Optional JSON evidence path; no HTML is retained.")
    args=parser.parse_args()
    result={"status":"failed","method":"Actual Chromium keyboard-activated anchor navigation through an in-memory Python-Markdown reader on a loopback-only ephemeral HTTP server.","limits":"Custom reader, viewport/font/layout/image/body-contrast and actual link checks; no hosted-renderer, human beginner, screen-reader or complete accessibility-conformance claim.","cases":[]}
    try:
        audit(args.root.resolve(),args.browser_executable,result)
    except Exception as error:
        result["error"]={"type":type(error).__name__,"detail":str(error)}
    if args.report:
        target=args.report.resolve();target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({k:v for k,v in result.items() if k not in {"cases","sources"}},ensure_ascii=False))
    else:
        print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]=="passed" else 1


if __name__=="__main__":
    raise SystemExit(main())
