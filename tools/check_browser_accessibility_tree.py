"""Inspect a Chromium accessibility tree for every numbered teaching page.

Optional Linux audit: install Python-Markdown and Playwright with Chromium, then
run this file in the course directory. Only a temporary Markdown rendering is used.
"""
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import tempfile

import markdown
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def accessible_nodes(session):
    nodes = session.send("Accessibility.getFullAXTree")["nodes"]
    return [(n["role"]["value"], n.get("name", {}).get("value", "")) for n in nodes if not n.get("ignored")]


def normalized(value):
    return " ".join(value.split())


def audit():
    nodes = json.loads((ROOT / "course-manifest.json").read_bytes())["nodes"]
    paths = sorted({n["path"] for n in nodes} | {"README.md", "docs/chapters.md", "docs/beginner-route.md", "docs/independent-session.md"})
    rows = []
    with tempfile.TemporaryDirectory() as work, sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844})
        session = page.context.new_cdp_session(page)
        session.send("Accessibility.enable")
        preview = Path(work) / "read.html"
        for relative in paths:
            src = ROOT / relative
            raw = src.read_bytes()
            text = raw.decode("utf-8-sig")
            body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "md_in_html"])
            preview.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="' +
                               html.escape(src.parent.as_uri()+"/",quote=True) + '"></head><body><main>' +
                               body + '</main></body></html>', encoding="utf-8")
            page.goto(preview.as_uri(), wait_until="load")
            tree = accessible_nodes(session)
            roles = Counter(role for role, name in tree)
            h1 = normalized(page.locator("h1").first.inner_text())
            assert ("heading", h1) in [(role, normalized(name)) for role, name in tree], relative
            assert roles["main"] == 1, relative
            images = Counter(normalized(img) for img in page.locator("img:visible").evaluate_all("(imgs)=>imgs.map(i=>i.alt)"))
            named_images = Counter(normalized(name) for role, name in tree if role == "image")
            assert images == named_images and "" not in images, (relative, images, named_images)
            assert all(normalized(name) for role,name in tree if role == "link"), relative
            toggles = 0
            for control in page.locator("details > summary:visible").all():
                control.focus()
                before = control.evaluate("(s)=>s.parentElement.open")
                page.keyboard.press("Space")
                assert control.evaluate("(s)=>s.parentElement.open") != before, relative
                page.keyboard.press("Space")
                assert control.evaluate("(s)=>s.parentElement.open") == before, relative
                toggles += 1
            rows.append(dict(path=relative, sha256=hashlib.sha256(raw).hexdigest(),
                             headings=roles["heading"], links=roles["link"], images=sum(images.values()),
                             column_headers=roles["columnheader"], disclosures=toggles))
        version = browser.version
        browser.close()
    return dict(browser=version,method="Chromium accessibility tree of a temporary Python-Markdown rendering; keyboard disclosure activation",
                pages=len(rows),numbered_headings=sum(n["source"]!="pilot" for n in nodes),
                summary={key:sum(row[key] for row in rows) for key in ["headings","links","images","column_headers","disclosures"]},
                cases=rows)


if __name__ == "__main__":
    result = audit()
    (ROOT / "evidence/accessibility/browser-accessibility-tree.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(result["pages"],result["summary"])
