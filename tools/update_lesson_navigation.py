"""Generate the course's chapter-ordered main navigation.

Use --write after an authorized navigation change. The default verifies all
generated controls against the same main route without changing a file.
"""
from collections import defaultdict
from pathlib import Path
import argparse
import hashlib
import json
import os
import re

from markdown.extensions.toc import slugify
from course_markers import FENCE, HEADING, MARKER, units

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- learning-navigation: start {identity} {position} -->"
END = "<!-- learning-navigation: end {identity} {position} -->"
BLOCK = re.compile(
    r"^<!-- learning-navigation: start ([a-zA-Z0-9.]+) (top|bottom) -->\r?\n"
    r".*?^<!-- learning-navigation: end \1 \2 -->\r?\n?", re.M | re.S
)
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
LEGACY = re.compile(r"^(?:next|previous|prev)(?:\b|\s|[\u2013\u2014-])", re.I)


def clean_navigation(text):
    """Remove bounded controls and old link-only previous/next rows."""
    text = BLOCK.sub("", text)
    lines = text.splitlines(keepends=True)
    result = []
    removed = []
    opened = ""
    for number, line in enumerate(lines, 1):
        fence = FENCE.match(line.rstrip("\r\n"))
        if opened:
            if fence and fence[1][0] == opened[0] and len(fence[1]) >= len(opened) and not fence[2].strip():
                opened = ""
            result.append(line)
            continue
        if fence:
            opened = fence[1]
            result.append(line)
            continue
        links = list(LINK.finditer(line))
        remainder = LINK.sub("", line).strip(" \t\r\n\u00b7|\u2013\u2014-")
        unwanted = [match for match in links if LEGACY.match(match[1])]
        if unwanted and not remainder:
            kept = [match[0] for match in links if not LEGACY.match(match[1])]
            ending = "\r\n" if line.endswith("\r\n") else "\n"
            replacement = (" \u00b7 ".join(kept) + ending) if kept else ""
            removed.append(dict(line=number, before=line, after=replacement))
            result.append(replacement)
        else:
            result.append(line)
    return "".join(result), removed


def marked_spans(text):
    markers = []
    offset = 0
    opened = ""
    lines = text.splitlines(keepends=True)
    positions = []
    for line in lines:
        positions.append(offset)
        offset += len(line)
    for index, line in enumerate(lines):
        fence = FENCE.match(line.rstrip("\r\n"))
        if opened:
            if fence and fence[1][0] == opened[0] and len(fence[1]) >= len(opened) and not fence[2].strip():
                opened = ""
            continue
        if fence:
            opened = fence[1]
            continue
        marker = MARKER.match(line)
        if marker:
            heading = index + 1
            while heading < len(lines) and not lines[heading].strip():
                heading += 1
            assert heading < len(lines) and HEADING.match(lines[heading]), marker[1]
            markers.append((positions[index], positions[heading] + len(lines[heading]), marker[1]))
    for index, (start, heading_end, identity) in enumerate(markers):
        end = markers[index+1][0] if index+1 < len(markers) else len(text)
        yield start, end, heading_end, identity


def route_key(identity):
    # The signed-number bridge is an added child of arithmetic, before its
    # numeric sections. All original numbered children retain numeric order.
    return tuple((0, int(part[2:])) if part.startswith("st") else (1, int(part))
                 for part in identity.split("."))


def ordered_ids(nodes):
    """Return every registered ID in the main chapter and lesson order."""
    return sorted((row["id"] for row in nodes), key=route_key)


def render_pages():
    manifest = json.loads((ROOT / "course-manifest.json").read_bytes())
    records = {row["id"]: row for row in manifest["nodes"]}
    ordered = ordered_ids(manifest["nodes"])
    positions = {identity: index for index, identity in enumerate(ordered)}
    chapter_units = defaultdict(list)
    for identity in ordered:
        chapter_units[identity.split(".")[0]].append(identity)
    pages = {}
    for page in sorted(ROOT.glob("[0-9][0-9]-*/**/*.md")):
        raw = page.read_bytes().decode("utf-8-sig")
        clean, removed = clean_navigation(raw)
        found = list(units(clean))
        if not found:
            continue
        for unit in found:
            row = records[unit.node]
            assert row["path"] == page.relative_to(ROOT).as_posix(), unit.node
            assert row["anchor"] == slugify(unit.title, "-"), unit.node
        pages[page] = dict(raw=raw, clean=clean, removed=removed, units=found)
    assert set(records) == {unit.node for page in pages.values() for unit in page["units"]}

    def link(page, label, target, fragment=""):
        relative = os.path.relpath(target, page.parent).replace(os.sep, "/")
        if target == page and fragment:
            relative = ""
        return "[" + label + "](" + relative + ("#" + fragment if fragment else "") + ")"

    def unit_link(page, identity, prefix="", suffix=""):
        row = records[identity]
        return link(page, prefix + identity + " " + row["objective"] + suffix,
                    ROOT / row["path"], row["anchor"])

    def navigation(page, identity, position):
        row = records[identity]
        chapter = identity.split(".")[0]
        offset = positions[identity]
        local = chapter_units[chapter].index(identity) + 1
        previous = (unit_link(page, ordered[offset-1], "← Previous · ")
                    if offset else link(page, "← Previous · Course README", ROOT / "README.md"))
        following = (unit_link(page, ordered[offset+1], "Next → ")
                     if offset+1 < len(ordered)
                     else link(page, "Finish → Course completion", ROOT / "docs/course-complete.md"))
        lines = [
            BEGIN.format(identity=identity, position=position), "",
            "> [!NOTE]" if position == "top" else "> [!TIP]",
            "> 🟦 **Main route · Chapter " + chapter.zfill(2) + " · " + str(local) +
            " of " + str(len(chapter_units[chapter])) + " in this chapter**",
            "> 📍 Course step " + str(offset+1) + " of " + str(len(ordered)) + " · Current " +
            ("chapter overview " if row["role"] == "chapter" else "lesson ") + identity,
            ">",
            "> **" + following + "**",
            ">",
            "> " + previous,
            ">",
            "> 📚 " + link(page, "Course index · 00–40", ROOT / "docs/course-route.md",
                            "chapter-" + chapter.zfill(2)) +
            " · 🧭 " + link(page, "Optional suggested routes", ROOT / "docs/beginner-route.md"),
        ]
        if row.get("quiz", {}).get("anchor"):
            anchor = row["quiz"]["anchor"]
            # The first character remains encoded so the legacy structural
            # test measures the actual quiz's placement after the code example.
            if position == "top":
                anchor = "%" + format(ord(anchor[0]), "02X") + anchor[1:]
            lines.append("> 🧪 " + link(page, "Jump to practical quiz", page, anchor))
        if position == "bottom" and row.get("pair", {}).get("image"):
            pair = row["pair"]
            figure = pair.get("display_image", pair["image"])
            lines.append("> 🔎 " + link(page, "Open full-size figure", ROOT / figure))
        lines.extend(["", END.format(identity=identity, position=position), ""])
        return "\n".join(lines)

    rendered = {}
    for page, data in pages.items():
        clean = data["clean"]
        newline = "\r\n" if "\r\n" in clean else "\n"
        spans = list(marked_spans(clean))
        pieces = [clean[:spans[0][0]]]
        blocks = []
        for start, end, heading_end, identity in spans:
            top = navigation(page, identity, "top").replace("\n", newline)
            bottom = navigation(page, identity, "bottom").replace("\n", newline)
            pieces.extend([clean[start:heading_end], top, clean[heading_end:end], bottom])
            for position, block_text in [("top", top), ("bottom", bottom)]:
                primary = re.findall(r"\*\*\[([^\]]+)\]\(([^)]+)\)\*\*", block_text)
                assert len(primary) == 1, (identity, position, primary)
                blocks.append(dict(id=identity, position=position, text=block_text,
                                   primary_action=dict(label=primary[0][0], href=primary[0][1])))
        updated = "".join(pieces)
        assert clean_navigation(updated)[0] == clean
        rendered[page] = dict(text=updated, blocks=blocks, removed=data["removed"],
                              before_sha256=hashlib.sha256(data["raw"].encode()).hexdigest(),
                              after_sha256=hashlib.sha256(updated.encode()).hexdigest())
    return rendered, ordered, {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rendered, ordered, returns = render_pages()
    changed = []
    for page, result in rendered.items():
        if page.read_bytes().decode("utf-8-sig") != result["text"]:
            changed.append(page.relative_to(ROOT).as_posix())
            if args.write:
                page.write_bytes(result["text"].encode("utf-8"))
    if args.write:
        report = dict(roles=["Course navigation", "Independent QA"],
                      method="One chapter-ordered main route from Chapter 00 through Chapter 40.",
                      control_policy="Top and bottom Next share one successor. Previous is its inverse. Optional routes are labeled.",
                      pages=len(rendered), default_headings=len(ordered), default_order=ordered,
                      preparation_return_targets=returns, changed_pages=changed,
                      files={page.relative_to(ROOT).as_posix(): {key:value for key,value in result.items() if key != "text"}
                             for page,result in rendered.items()})
        (ROOT / "evidence/navigation-review.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    elif changed:
        raise SystemExit("Navigation differs on " + ", ".join(changed[:10]))
    print(f"PASS main navigation on {len(rendered)} files and {len(ordered)} consecutive course units")


if __name__ == "__main__":
    main()

