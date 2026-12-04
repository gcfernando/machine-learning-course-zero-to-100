"""Check local files, exact path case, and Markdown fragment destinations offline."""
import json
import posixpath
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "__pycache__", ".pytest_cache", ".ipynb_checkpoints"}


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.targets = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        anchor = attrs.get("id") or (attrs.get("name") if tag == "a" else None)
        if anchor:
            self.ids[anchor] += 1
        if tag in {"a", "img"}:
            dest = attrs.get("src" if tag == "img" else "href")
            if dest is not None:
                self.targets.append((tag, dest))


def audit(root=ROOT):
    files = {path.relative_to(root).as_posix() for path in root.rglob("*")
             if path.is_file() and not SKIP.intersection(path.relative_to(root).parts)}
    pages = {}
    renderer = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "md_in_html"])
    for name in sorted(p for p in files if p.lower().endswith(".md")):
        result = References()
        result.feed(renderer.reset().convert((root / name).read_text(encoding="utf-8-sig")))
        result.close()
        pages[name] = result

    checked = fragments = 0
    errors = []
    for name, result in pages.items():
        for anchor, count in result.ids.items():
            if count > 1:
                errors.append([name, "#" + anchor, "duplicate anchor"])
        for tag, target in result.targets:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            checked += 1
            url_path = unquote(url.path)
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), url_path)) if url_path else name
            if dest not in files and dest.rstrip("/") + "/README.md" in files:
                dest = dest.rstrip("/") + "/README.md"
            if dest not in files:
                errors.append([name, target, "missing file or case mismatch"])
            elif url.fragment and dest in pages:
                fragments += 1
                if unquote(url.fragment) not in pages[dest].ids:
                    errors.append([name, target, "missing heading or anchor"])
    return dict(pages=len(pages), local_references=checked, markdown_fragments=fragments,
                renderer="Python-Markdown tables, fenced_code, toc and md_in_html", errors=errors)


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(bool(report["errors"]))
