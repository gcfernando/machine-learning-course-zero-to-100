"""Recreate the offline course workbook beside its original, runnable files."""

import argparse
import csv
from collections import defaultdict
from html import escape, unescape
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import quote, unquote, urlsplit

import markdown

from check_markdown_links import References
from companion_files import ROOT, folder_guide, inventory, purpose, unit_files
from course_markers import units
from seven_step_coverage import heading_coverage

OUT = ROOT / "_workbook"
CSS = ROOT / "assets/workbook.css"
EXTENSIONS = ["tables", "fenced_code", "toc", "md_in_html"]
IMAGES = {".png", ".jpg", ".jpeg", ".svg"}
TEXT = {".py", ".js", ".css", ".html", ".yml", ".txt", ".json", ""}
RENDERED_TAG = re.compile(r"<(?:a|img|link)\b[^>]*>", re.I)
ATTRIBUTE = re.compile(r'\b(href|src)="([^"]*)"')


def href(page, target, fragment=""):
    path = "" if page == target else quote(Path(os.path.relpath(target, page.parent)).as_posix())
    return path + ("#" + quote(fragment, safe="-.~_") if fragment else "")


def link(page, target, label, fragment=""):
    return f'<a href="{href(page, target, fragment)}">{escape(label)}</a>'


def folder_page(folder):
    return OUT / "folders" / folder / "index.html"


def file_page(name):
    return OUT / "files" / (name + ".html")


def unit_page(identity):
    return OUT / "units" / (identity + ".html")


def listing(items):
    return '<ul class="tree">' + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def save(page, title, body, navigation=()):
    menu = [link(page, OUT / "index.html", "Learning map"),
            link(page, folder_page("."), "Folders"), *navigation]
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta http-equiv="Content-Security-Policy" content="script-src \'none\'; object-src \'none\'; '
        'frame-src \'none\'; base-uri \'none\'">'
        f'<title>{escape(title)} · Machine learning workbook</title>'
        f'<link rel="stylesheet" href="{href(page, CSS)}"></head><body><div class="reader">'
        '<header class="running"><strong>Machine learning workbook</strong>'
        + " ".join(menu) + '</header><main>' + body + '</main></div></body></html>\n'
    )
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(html, encoding="utf-8", newline="\n")


class Workbook:
    def __init__(self):
        manifest = json.loads((ROOT / "course-manifest.json").read_bytes())
        self.nodes = sorted(manifest["nodes"], key=lambda n: n["default_path_order"])
        self.names = set(inventory(manifest)) | set(manifest["sha256"])
        if (ROOT / "sample_ml_lesson.pdf").is_file():
            self.names.add("sample_ml_lesson.pdf")
        self.folders = {p.as_posix() for name in self.names for p in PurePosixPath(name).parents}
        self.in_folder = defaultdict(list)
        self.subfolders = defaultdict(list)
        for name in sorted(self.names):
            self.in_folder[posixpath.dirname(name) or "."].append(name)
        for folder in sorted(self.folders - {"."}):
            self.subfolders[posixpath.dirname(folder) or "."].append(folder)
        self.destinations = {(n["path"], n["anchor"]): n for n in self.nodes}
        self.lesson_anchors = {}
        for node in self.nodes:
            prefix = "lesson-" + node["id"].replace(".", "-") + "-"
            anchors = ["practice", *(f"step-{k}" for k in range(1, 8)), *(f"part-{k}" for k in range(1, 4))]
            for anchor in anchors:
                self.lesson_anchors[node["path"], prefix + anchor] = unit_page(node["id"])
        self.owners, self.roles = unit_files(self.nodes)
        self.captions = {}
        self.documents = {}
        self.runs = {r["node"]: r for r in json.loads((ROOT / "evidence/lesson-runs.json").read_bytes())}
        self.renderer = markdown.Markdown(extensions=EXTENSIONS)

    def render(self, source, name, page, node=None):
        # The printed workbook has its own stylesheet. Keep all instructional HTML.
        source = re.sub(r'^<link rel="stylesheet" href="[^"]+">\s*$', "", source, flags=re.M)
        result = self.renderer.reset().convert(source)

        def rewrite(tag):
            image = tag[0].lower().startswith("<img")

            def attribute(match):
                url = urlsplit(unescape(match[2]))
                if url.scheme or url.netloc:
                    return match[0]
                path = (posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
                        if url.path else name)
                fragment = unquote(url.fragment)
                if image:
                    target = ROOT / path
                    alt = re.search(r'\balt="([^"]+)"', tag[0])
                    if alt and node:
                        self.captions.setdefault(path, unescape(alt[1]))
                elif (path, fragment) in self.lesson_anchors:
                    target = self.lesson_anchors[path, fragment]
                elif (path, fragment) in self.destinations:
                    owner = self.destinations[path, fragment]
                    target, fragment = unit_page(owner["id"]), ""
                elif path in self.folders:
                    target = folder_page(path)
                elif path in self.names:
                    target = file_page(path)
                else:
                    raise ValueError(f"{name}: workbook has no destination for {url.geturl()}")
                if node and path in self.names and path != name and not path.endswith(".md"):
                    if node not in self.owners[path]:
                        self.owners[path].append(node)
                return f'{match[1]}="{href(page, target, fragment)}"'

            return ATTRIBUTE.sub(attribute, tag[0])

        return RENDERED_TAG.sub(rewrite, result)

    def lessons(self):
        for node in self.nodes:
            name, identity = node["path"], node["id"]
            if name not in self.documents:
                self.documents[name] = {u.node: u for u in units((ROOT / name).read_text(encoding="utf-8-sig"))}
            unit = self.documents[name][identity]
            if heading_coverage(unit.markdown) != list(range(1, 8)):
                raise ValueError(f"Incomplete lesson {identity}")
            page = unit_page(identity)
            body = self.render(unit.markdown, name, page, node)
            # Embedded units open with their own document title in the reader.
            body = re.sub(r"^<h([2-6])(\b[^>]*)>(.*?)</h\1>", r"<h1\2>\3</h1>", body, count=1)
            def section_title(match):
                group, title = match.groups()
                return (f'<p class="lesson-band">Lesson {node["default_path_order"]} / {group}</p>'
                        f'<h2 class="group-title">{title}</h2>')
            body = re.sub(r'<p class="lesson-band"><strong>([^<]+?) · (.*?)</strong></p>',
                          section_title, body)
            if node["role"] != "chapter":
                body += self.worked_program(unit, page)
            else:
                body += "<footer>" + link(page, file_page(f'docs/companion-files/{int(identity):02}.md'),
                                          "Chapter appendix with programs, figures, practice and answers") + "</footer>"
            save(page, unit.title, body, [link(page, folder_page(posixpath.dirname(name)), "Lesson folder")])

    def worked_program(self, unit, page):
        source = re.search(r"^```python\s*\n(.*?)\n```", unit.markdown, re.M | re.S)[1]
        run = self.runs[unit.node]
        if hashlib.sha256(source.encode()).hexdigest() != run["source_sha256"]:
            raise ValueError(f"{unit.node}: recorded output belongs to a different program")
        module = "unit_" + unit.node.replace(".", "_")
        program = OUT / "programs" / (module + ".py")
        program.parent.mkdir(parents=True, exist_ok=True)
        program.write_text(source + "\n", encoding="utf-8", newline="\n")
        status = run["status"]
        if status == "expected failure and recovery matched":
            result = ("<p>The first program deliberately raises a TypeError. Follow the repair in "
                      "the lesson. The recorded result after repair was</p><pre>"
                      + escape(run["recovery_output"]) + "</pre>")
        else:
            result = "<p>Recorded terminal output for these exact instructions</p><pre>" + escape(run["output"]) + "</pre>"
        return ('<footer><details><summary>Appendix · Reproduce this unit’s worked example</summary><p>'
                + link(page, program, "Complete Python program") + ". From the course folder run</p>"
                + f"<pre>python -m _workbook.programs.{module}</pre>" + result + "</details></footer>")

    def appendix(self, name, page):
        path = ROOT / name
        suffix = path.suffix.lower()
        if suffix in IMAGES:
            caption = self.captions.get(name, self.roles.get(name, path.stem))
            return f'<figure><img src="{href(page, path)}" alt="{escape(caption, quote=True)}"><figcaption>{escape(caption)}</figcaption></figure>'
        if suffix == ".wav":
            return f'<audio controls preload="metadata" src="{href(page, path)}"></audio>'
        if suffix == ".csv":
            with path.open(encoding="utf-8-sig", newline="") as src:
                rows = csv.reader(src)
                columns = next(rows, [])
                head = "".join(f"<th>{escape(c)}</th>" for c in columns)
                sample, count = [], 0
                for count, row in enumerate(rows, 1):
                    if count <= 8:
                        sample.append("<tr>" + "".join(f"<td>{escape(v)}</td>" for v in row) + "</tr>")
            return (f"<p>Showing the first {len(sample)} of {count} data rows in file order. "
                    "Empty cells retain their source value.</p><table><thead><tr>" + head
                    + "</tr></thead><tbody>" + "".join(sample) + "</tbody></table>")
        if suffix == ".ipynb":
            cells = json.loads(path.read_bytes())["cells"]
            parts = []
            for cell in cells:
                source = "".join(cell["source"])
                if cell["cell_type"] == "markdown":
                    parts.append(self.render(source, name, page))
                else:
                    parts.append("<pre><code>" + escape(source) + "</code></pre>")
            return "".join(parts)
        if suffix in TEXT:
            raw = path.read_bytes()
            try:
                source = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                return "<p>Open the original file with the tool used in the lesson.</p>"
            if len(source) > 160000 and suffix == ".json":
                record = json.loads(source)
                if isinstance(record, dict):
                    shape = "Top-level fields include " + ", ".join(list(record)[:12])
                else:
                    shape = f"The top level contains {len(record)} items"
                return f"<p>{escape(shape)}. Open the complete JSON file for its values.</p>"
            return "<pre><code>" + escape(source) + "</code></pre>"
        return "<p>Use the original file linked above with the application or reference reader for this format.</p>"

    def files(self):
        for name in sorted(self.names):
            path, page = ROOT / name, file_page(name)
            folder = posixpath.dirname(name) or "."
            nav = [link(page, folder_page(folder), "Containing folder"),
                   link(page, path, "Open original file")]
            if path.suffix.lower() == ".md":
                source = path.read_text(encoding="utf-8-sig")
                title = re.search(r"^# (.+)$", source, re.M)
                body = self.render(source, name, page)
                if name in self.documents:
                    choices = [link(page, unit_page(u.node), f"{u.node} · {u.title}")
                               for u in self.documents[name].values()]
                    body = '<nav aria-label="Lessons in this file">' + listing(choices) + "</nav>" + body
                save(page, title[1] if title else path.name, body, nav)
                continue
            desc = self.roles.get(name) or purpose(name)
            if name == "sample_ml_lesson.pdf":
                desc = "The original twenty-page sample used to organize this workbook."
            body = f'<p class="eyebrow">Appendix / {escape(folder)}</p><h1>{escape(path.name)}</h1><p>{escape(desc)}</p>'
            owners = self.owners.get(name, [])
            if owners:
                refs = [link(page, unit_page(n["id"]), n["id"] + " · " + n["objective"]) for n in owners]
                body += f"<details><summary>Used in {len(refs)} learning unit(s)</summary>{listing(refs)}</details>"
            save(page, path.name, body + self.appendix(name, page), nav)

    def directories(self):
        for folder in sorted(self.folders):
            page = folder_page(folder)
            title = folder if folder != "." else "Course folders and files"
            body = f'<p class="eyebrow">Folder contents</p><h1>{escape(title)}</h1>'
            body += "<p>" + escape(folder_guide(folder, self.in_folder[folder])) + "</p>"
            nav = []
            if folder != ".":
                nav.append(link(page, folder_page(posixpath.dirname(folder) or "."), "Parent folder"))
            children = self.subfolders[folder]
            if children:
                body += "<h2>Folders</h2>" + listing(link(page, folder_page(c), posixpath.basename(c)) for c in children)
            files = self.in_folder[folder]
            if files:
                body += "<h2>Files</h2>" + listing(link(page, file_page(f), posixpath.basename(f)) for f in files)
            save(page, title, body, nav)

    def index(self):
        page = OUT / "index.html"
        body = ('<p class="eyebrow">Numbered learning map</p><h1>Machine learning, from a record to an application</h1>'
                '<p>Start with Chapter 00. Follow a fictional customer contact from a blank cell in a table to a '
                'prediction displayed in a browser. Open a chapter below to choose a smaller unit.</p>')
        body += "<p>" + " · ".join([
            link(page, unit_page("0"), "Start the first lesson"),
            link(page, file_page("projects/pre-call/lesson.md"), "Run the shared application"),
            link(page, file_page("docs/seven-step-coverage.md"), "Check all seven steps"),
            link(page, ROOT / "docs/beginner-readability-review.html", "Find lessons by difficulty"),
        ]) + "</p>"
        for node in self.nodes:
            if node["role"] == "chapter":
                if node != self.nodes[0]:
                    body += "</ul></details>"
                body += f'<details><summary>Chapter {int(node["id"]):02} · {escape(node["title"])}</summary><ul class="tree">'
            label = f'{node["id"]} · {node["objective"]}'
            body += "<li>" + link(page, unit_page(node["id"]), label) + "</li>"
        save(page, "Learning map", body + "</ul></details>")

    def verify(self):
        expected = ({unit_page(n["id"]) for n in self.nodes} | {file_page(n) for n in self.names}
                    | {folder_page(f) for f in self.folders} | {OUT / "index.html"})
        actual = set(OUT.rglob("*.html"))
        if expected != actual:
            raise ValueError(f"Workbook page inventory differs: {sorted(expected ^ actual)[:5]}")
        anchors, targets = {}, []
        for page in sorted(expected):
            html = page.read_text(encoding="utf-8")
            if page.parent == OUT / "units":
                if html.count('class="group-title"') != 3 or '<strong>Pause and try</strong>' not in html:
                    raise ValueError(f"{page.name}: incomplete reading groups or practice")
                if page.stem in self.runs:
                    filename = "unit_" + page.stem.replace(".", "_") + ".py"
                    code = (OUT / "programs" / filename).read_bytes().removesuffix(b"\n")
                    if hashlib.sha256(code).hexdigest() != self.runs[page.stem]["source_sha256"]:
                        raise ValueError(f"{filename}: program differs from its recorded example")
            parsed = References()
            parsed.feed(html)
            anchors[page] = parsed.ids
            targets.extend((page, t) for _, t in parsed.targets)
        for page, target in targets:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            dest = Path(os.path.abspath(page.parent / unquote(url.path))) if url.path else page
            if not dest.is_file() or (url.fragment and dest in anchors and unquote(url.fragment) not in anchors[dest]):
                raise ValueError(f"{page.relative_to(OUT)} links to missing {target}")
        print(f"Verified {len(expected)} pages and {len(targets)} navigation or media references.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Audit the existing workbook without rebuilding.")
    args = parser.parse_args()
    book = Workbook()
    if not args.check:
        OUT.mkdir(exist_ok=True)
        (OUT / ".gitignore").write_text("*\n", encoding="utf-8", newline="\n")
        book.lessons()
        book.files()
        book.directories()
        book.index()
    book.verify()
    print(f"{len(book.nodes)} units, {len(book.folders)} folders, {len(book.names)} files. Open {OUT / 'index.html'}")
