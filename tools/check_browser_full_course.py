"""Optional Chromium keyboard traversal through every main-route course unit.

Requires Python-Markdown and Playwright in the review environment. No rendered
HTML is retained. The test visits every numbered unit by activating its actual
Next control, checks that the current heading is visible, and reaches completion.
"""
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import time

from check_browser_beginner_journey import reader_server, signature
from check_sequential_route import expected_order

ROOT = Path(__file__).resolve().parents[1]


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def audit(root, executable, result):
    import markdown
    from playwright.sync_api import sync_playwright

    rows = {r["id"]:r for r in json.loads((root / "course-manifest.json").read_bytes())["nodes"]}
    order = expected_order(rows)
    destination = lambda identity:(rows[identity]["path"], rows[identity]["anchor"])
    require(len(order) == 579, "Unexpected main-route coverage")
    result["versions"] = dict(python=sys.version, platform=platform.platform(),
                             markdown=importlib.metadata.version("Markdown"),
                             playwright=importlib.metadata.version("playwright"))
    result["source_sha256"] = {name:hashlib.sha256((root / name).read_bytes()).hexdigest()
                              for name in {"README.md", "docs/course-complete.md", *[row["path"] for row in rows.values()]}}
    with reader_server(root, markdown) as base, sync_playwright() as pw:
        launch = dict(headless=True)
        if executable:
            launch["executable_path"] = str(executable)
        browser = pw.chromium.launch(**launch)
        result["versions"]["browser"] = browser.version
        context = browser.new_context(viewport=dict(width=1280, height=900), color_scheme="light")
        page = context.new_page()
        page.set_default_timeout(20000)

        def activate(anchor, expected):
            item = anchor.evaluate("a=>({href:a.href,label:a.innerText})")
            require(signature(item["href"]) == expected, dict(actual=item, expected=expected))
            anchor.focus()
            require(anchor.evaluate("a=>document.activeElement===a && getComputedStyle(a).outlineStyle!=='none'"),
                    dict(unusable_keyboard_focus=item))
            anchor.press("Enter")
            page.wait_for_url(lambda url: signature(str(url)) == expected)
            page.wait_for_load_state("load")
            result["transitions"].append(dict(label=item["label"].strip(), destination=list(expected), keyboard_activated=True))

        try:
            page.goto(base + "README.md", wait_until="load")
            main = page.locator("main > blockquote").first.locator("strong a[href]")
            require(main.count() == 1, "README has ambiguous main action")
            activate(main, destination(order[0]))
            for index, identity in enumerate(order):
                row = rows[identity]
                require(signature(page.url) == destination(identity), dict(wrong_current_heading=identity, url=page.url))
                heading = page.locator("[id=" + json.dumps(row["anchor"]) + "]")
                require(heading.count() == 1, dict(missing_heading=identity))
                require(heading.is_visible(), dict(invisible_heading=identity))
                block = heading.locator("xpath=following-sibling::blockquote[1]")
                primary = block.locator("strong a[href]")
                require(primary.count() == 1, dict(ambiguous_primary=identity, controls=primary.count()))
                image_state = page.locator("img").evaluate_all("items=>items.map(i=>({source:i.getAttribute('src'),alt:i.alt.trim(),complete:i.complete,width:i.naturalWidth}))")
                if any(not im["complete"] for im in image_state):
                    page.wait_for_function("Array.from(document.images).every(i=>i.complete)")
                    image_state = page.locator("img").evaluate_all("items=>items.map(i=>({source:i.getAttribute('src'),alt:i.alt.trim(),complete:i.complete,width:i.naturalWidth}))")
                require(all(im["complete"] and im["width"] > 0 and im["alt"] for im in image_state),
                        dict(image_failure=identity, images=image_state))
                result["visited"].append(identity)
                following = destination(order[index+1]) if index+1 < len(order) else ("docs/course-complete.md", "")
                activate(primary, following)
                if (index+1) % 50 == 0:
                    print("PASS keyboard traversal", index+1, "of", len(order), file=sys.stderr, flush=True)
            require(page.locator("h1").inner_text().startswith("🏁"), "Completion page is missing")
            require(result["visited"] == order, "Route skipped a unit or repeated a unit")
        finally:
            context.close()
            browser.close()
    chapters = [int(n) for n in result["visited"] if rows[n]["role"] == "chapter"]
    require(chapters == list(range(41)), dict(chapter_order=chapters))
    result["summary"] = dict(registered_units=579, chapters=chapters, keyboard_link_activations=len(result["transitions"]),
                             desktop_width=1280, theme="light", completion_reached=True, loops=0)
    result["status"] = "passed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--browser-executable", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    result = dict(status="failed", method="Actual Chromium keyboard activation of the README start and all 579 Next controls in a loopback-only Markdown reader.",
                  limits="Custom Markdown reader and agent automation. Human learning, hosted renderers and assistive-technology participant testing are outside this run.",
                  visited=[], transitions=[])
    try:
        audit(args.root.resolve(), args.browser_executable, result)
    except Exception as error:
        result["error"] = dict(type=type(error).__name__, detail=str(error))
    result["elapsed_seconds"] = round(time.monotonic() - started, 2)
    if args.report:
        args.report.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k not in {"visited", "transitions", "source_sha256"}}, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

