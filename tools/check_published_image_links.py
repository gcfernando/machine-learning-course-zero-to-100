"""Publish and audit Markdown figure links, preserving runnable code and example file paths."""
import argparse
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from course_markers import FENCE

ROOT = Path(__file__).resolve().parents[1]
# Look only at Markdown destinations. Text in a code fence is study material.
TARGET = re.compile(r"(\]\()([^()\s]+\.(?:png|jpg|jpeg)(?:#[^()\s]*)?)(\))", re.I)


def check(write=False):
    inventory = json.loads((ROOT / "evidence/visual-refresh/asset-inventory.json").read_bytes())
    sources = {i["path"] for i in inventory["assets"] if i["role"] != "historical review evidence"}
    assert len(sources) == 562
    found = set()
    changed = set()
    refs = 0
    for page in sorted(ROOT.rglob("*.md")):
        name = page.relative_to(ROOT).as_posix()
        content = page.read_bytes().decode("utf-8-sig")
        lines = []
        opened = ""
        def replace(m):
            nonlocal refs
            dest = urlsplit(m[2])
            if dest.scheme or dest.netloc:
                return m[0]
            full = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(dest.path)))
            source = full.removeprefix("assets/figures/")
            if source not in sources:
                return m[0]
            published = "assets/figures/" + source
            if not write:
                assert full == published and (ROOT / full).is_file(), (name, m[2], "expected framed asset", published)
            found.add(source)
            refs += 1
            url = posixpath.relpath(published, posixpath.dirname(name) or ".")
            return m[1]+url+("#"+dest.fragment if dest.fragment else "")+m[3]
        for line in content.splitlines(keepends=True):
            fence = FENCE.match(line.rstrip("\r\n"))
            if opened:
                if fence and fence[1][0] == opened[0] and len(fence[1]) >= len(opened) and not fence[2].strip():
                    opened = ""
            elif fence:
                opened = fence[1]
            else:
                line = TARGET.sub(replace, line)
            lines.append(line)
        result = "".join(lines)
        if result != content:
            changed.add(name)
            if write:
                page.write_bytes(result.encode("utf-8"))
    return {"markdown_references":refs,"distinct_visuals_linked":len(found),"files_updated":len(changed)}


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write",action="store_true")
    print(json.dumps(check(p.parse_args().write)))
