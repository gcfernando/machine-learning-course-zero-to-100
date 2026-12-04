"""Apply bounded page cues and audit consistent visual guidance across Markdown.

Run --write after adding documentation. Existing reader and lesson navigation
panels provide their own design. Other pages get a purpose-specific GFM callout
after the H1. Removing that exact insertion must recover the recorded body.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "evidence/checkpoint08-page-design/insertions.json"
OUTPUT = ROOT / "evidence/checkpoint08-page-design/coverage.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def make_cue(page):
    name = page.relative_to(ROOT).as_posix()
    historic = "evidence" in page.relative_to(ROOT).parts or "checkpoint-0" in page.name
    reference = name.startswith("docs/reference/") or page.name == "original-notes.md"
    category = "review" if historic else "reference" if reference else "guide"
    label = {
        "review": "🟪 Review record · Read this evidence with its stated scope and date. The current course controls are described in the reading guide.",
        "reference": "🟦 Source reference · Use this document to look up the supplied curriculum or its source map. The course route lists the lessons in study order.",
        "guide": "🟦 Reading guide · Follow the headings to find the task and use the course route to locate your lesson.",
    }[category]
    if page.name == 'checkpoint-07-visual-guide.md':
        label = '🟪 Historical guide · Checkpoint 07 used a different route. For this edition, start at Chapter 00.'
    kind = "IMPORTANT" if historic else "NOTE"
    def link(target):
        return os.path.relpath(ROOT / target, page.parent).replace(os.sep, "/")
    return (
        f"<!-- page-design: {category} -->\n\n"
        f"> [!{kind}]\n> **{label}**\n>\n"
        f"> **[📚 Chapter 00–40 route]({link('docs/course-route.md')})** · "
        f"[🧭 How to navigate]({link('docs/reading-guide.md')})\n\n"
        "<!-- /page-design -->\n\n"
    )


def apply(write):
    registry = json.loads(REGISTRY.read_bytes()) if REGISTRY.exists() else {}
    for page in sorted(ROOT.rglob("*.md")):
        name = page.relative_to(ROOT).as_posix()
        raw = page.read_bytes()
        text = raw.decode("utf-8-sig").replace("\r\n", "\n")
        if name in registry:
            item = registry[name]
            assert text.count(item["insertion"]) == 1, (name, "page cue missing or repeated")
            restored = text.replace(item["insertion"], "", 1).encode("utf-8")
            assert sha(restored) == item["body_sha256"], (name, "body changed after page styling")
            continue
        if any(s in text for s in ["<!-- reader-cue:", "<!-- learning-navigation:"]):
            continue
        # Hand-authored home and route pages can already carry useful callouts.
        if re.search(r"^> \[!(?:NOTE|TIP|IMPORTANT)\]", text, re.M) and page.name != 'checkpoint-07-visual-guide.md':
            continue
        heading = re.search(r"^# [^\n]+\n", text, re.M)
        assert heading, (name, "Markdown page needs a top-level heading")
        cue = make_cue(page)
        original = text.encode("utf-8")
        styled = text[:heading.end()] + "\n" + cue + text[heading.end():]
        # Include the separating blank line in the reversible insertion.
        insertion = "\n" + cue
        if not write:
            raise AssertionError((name, "missing page design; run --write"))
        page.write_text(styled, encoding="utf-8")
        registry[name] = dict(insertion=insertion, body_sha256=sha(original))
    if write:
        REGISTRY.parent.mkdir(parents=True, exist_ok=True)
        REGISTRY.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return registry


def audit():
    rows = []
    for page in sorted(ROOT.rglob("*.md")):
        text = page.read_text(encoding="utf-8-sig")
        name = page.relative_to(ROOT).as_posix()
        # Code examples may contain Markdown literals. Inspect the document body.
        body = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", text, flags=re.M | re.S)
        assert re.search(r"^# .+", body, re.M), (name, "missing H1")
        assert re.search(r"^> \[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", body, re.M), (name, "missing semantic color callout")
        assert re.search(r"[🟩🟦🟪🧭📚🧠🏁🔍✅🧪📌🌱🎯🛤▶]", body), (name, "missing visual reading cue")
        assert re.search(r"\[[^]]+\]\((?!https?://)[^)]+\.md(?:#[^)]*)?\)", body), (name, "missing local navigation")
        mode = "lesson navigation" if "<!-- learning-navigation:" in text else "supporting reader cue" if "<!-- reader-cue:" in text else "page callout"
        rows.append(dict(path=name, style=mode))
    result = dict(status="passed", method="Inspect every Markdown page for semantic GFM color callouts, explicit visual labels and local navigation. Validate reversible added cues separately; colored alerts depend on the Markdown renderer.", counts=dict(Counter(row["style"] for row in rows)), pages=len(rows), records=rows)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    apply(args.write)
    report = audit()
    print(json.dumps({key: value for key, value in report.items() if key != "records"}, indent=2))
