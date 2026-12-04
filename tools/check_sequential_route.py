"""Follow the rendered main-route controls from the README through Chapter 40.

This audit reads the real Markdown links rather than a generator receipt. It
requires each Next and Previous control, top and bottom, to match the complete
registered curriculum sequence and checks every destination heading.
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit

import markdown
from course_markers import units

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"^<!-- learning-navigation: start ([A-Za-z0-9.]+) (top|bottom) -->\r?\n(.*?)^<!-- learning-navigation: end \1 \2 -->", re.M | re.S)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = []
        self.strong = 0
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "strong":
            self.strong += 1
        if tag == "a":
            self.current = dict(href=attrs.get("href", ""), label="", primary=bool(self.strong))

    def handle_data(self, data):
        if self.current is not None:
            self.current["label"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.current["label"] = " ".join(self.current["label"].split())
            self.links.append(self.current)
            self.current = None
        if tag == "strong":
            self.strong -= 1


def parse(text):
    result = Links()
    result.feed(markdown.markdown(text, extensions=["toc", "fenced_code", "tables"]))
    return result


def target(page, href):
    value = urlsplit(href)
    assert not value.scheme and not value.netloc, ("Main navigation must be local", page, href)
    path = unquote(value.path)
    dest = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page
    assert not dest.startswith("../"), ("Navigation escapes course", href)
    return dest, unquote(value.fragment)


def expected_order(records):
    # Curriculum IDs are hierarchical numbers. The supplemental signed-number
    # introduction is placed beside its arithmetic parent before its sections.
    def key(identity):
        return [(-1, int(part[2:])) if part.startswith("st") else (0, int(part))
                for part in identity.split(".")]
    return sorted(records, key=key)


def audit(root=ROOT):
    manifest = json.loads((root / "course-manifest.json").read_bytes())
    records = {row["id"]: row for row in manifest["nodes"]}
    scope = json.loads((root / "docs/scope.json").read_bytes())["numbered_nodes"]
    assert len(records) == 579 and set(records) == {n["id"] for n in scope} | {"33.1.st01", "33.1.1.1"}
    sequence = expected_order(records)
    expected = {identity: (row["path"], row["anchor"]) for identity, row in records.items()}
    document_cache = {}
    controls = {}
    for page in sorted({row["path"] for row in records.values()}):
        text = (root / page).read_text(encoding="utf-8-sig")
        document_cache[page] = parse(text)
        declared = list(units(text))
        assert {u.node for u in declared} == {n for n, row in records.items() if row["path"] == page}, page
        for match in BLOCK.finditer(text):
            identity, position, block = match.groups()
            assert identity in records and (identity, position) not in controls, (identity, position)
            controls[identity, position] = parse(block).links
    assert len(controls) == 1158
    for identity, dest in expected.items():
        assert dest[1] in document_cache[dest[0]].ids, ("Missing destination heading", identity, dest)

    def verify_destination(page, href):
        dest, fragment = target(page, href)
        assert (root / dest).is_file(), ("Missing target", page, href)
        if fragment:
            if dest not in document_cache:
                document_cache[dest] = parse((root / dest).read_text(encoding="utf-8-sig"))
            assert fragment in document_cache[dest].ids, ("Missing target anchor", page, href)
        return dest, fragment

    home = parse((root / "README.md").read_text(encoding="utf-8-sig"))
    primary = [a for a in home.links if a["primary"]]
    assert len(primary) == 1 and target("README.md", primary[0]["href"]) == expected["0"], "README must start the main route at Chapter 00"
    assert "Chapter 00 → Chapter 40" in (root / "README.md").read_text(encoding="utf8")
    visited = []
    current = expected["0"]
    inverse = {v: k for k, v in expected.items()}
    completion = ("docs/course-complete.md", "")
    chapter_visits = []
    while current != completion:
        assert current in inverse, ("Unexpected route destination", current)
        identity = inverse[current]
        assert identity not in visited, ("Main route loop", identity)
        index = len(visited)
        assert identity == sequence[index], ("Skipped or misplaced lesson", identity, sequence[index])
        visited.append(identity)
        if records[identity]["role"] == "chapter":
            chapter_visits.append(int(identity))
        desired_next = expected[sequence[index+1]] if index+1 < len(sequence) else completion
        desired_previous = expected[sequence[index-1]] if index else ("README.md", "")
        for position in ("top", "bottom"):
            links = controls[identity, position]
            primary = [a for a in links if a["primary"]]
            assert len(primary) == 1, ("One primary action required", identity, position)
            assert primary[0]["label"].startswith("Next → ") or primary[0]["label"].startswith("Finish → "), (identity, position)
            assert verify_destination(current[0], primary[0]["href"]) == desired_next, ("Incorrect Next", identity, position)
            previous = [a for a in links if a["label"].startswith("← Previous · ")]
            assert len(previous) == 1 and verify_destination(current[0], previous[0]["href"]) == desired_previous, ("Incorrect Previous", identity, position)
            quiz = [a for a in links if a["label"] == "Jump to practical quiz"]
            if records[identity]["role"] != "chapter":
                assert len(quiz) == 1
                assert verify_destination(current[0], quiz[0]["href"]) == (current[0], records[identity]["quiz"]["anchor"])
            figures = [a for a in links if a["label"] == "Open full-size figure"]
            if position == "bottom" and records[identity].get("pair"):
                pair = records[identity]["pair"]
                assert len(figures) == 1 and verify_destination(current[0], figures[0]["href"]) == (pair.get("display_image", pair["image"]), "")
        current = desired_next
    assert visited == sequence and chapter_visits == list(range(41))
    end = parse((root / completion[0]).read_text(encoding="utf-8-sig"))
    previous = [a for a in end.links if a["label"].startswith("← Previous")]
    assert len(previous) == 1 and verify_destination(completion[0], previous[0]["href"]) == expected[sequence[-1]]
    index = parse((root / "docs/course-route.md").read_text(encoding="utf-8-sig"))
    indexed = [inverse[target("docs/course-route.md", a["href"])] for a in index.links
               if target("docs/course-route.md", a["href"]) in inverse]
    assert indexed[1:] == sequence and indexed[0] == "0", "Complete index differs from actual route"
    return dict(status="passed", method="Read rendered Markdown anchors and follow both top/bottom primary controls; verify Previous is the inverse.",
                registered_units=len(visited), chapters=chapter_visits, route_blocks=len(controls),
                next_controls=len(controls), previous_controls=len(controls), loops=0,
                first="0", last=sequence[-1], final_page=completion[0],
                pages=len({r["path"] for r in records.values()}), complete_index_entries=len(sequence),
                order=sequence)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    result = audit(args.root.resolve())
    if args.report:
        args.report.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k != "order"}, indent=2))


if __name__ == "__main__":
    main()

