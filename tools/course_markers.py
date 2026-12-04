"""Identify authored instructional headings while ignoring markers shown inside code."""
from dataclasses import dataclass
import re

MARKER = re.compile(r"^<!--\s*node-id:\s*([^; ]+);\s*role:\s*(\w+)\s*-->\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^#{1,6} (.+?)\s*$")


@dataclass(frozen=True)
class Unit:
    node: str
    role: str
    title: str
    markdown: str


def units(text):
    lines = text.splitlines(keepends=True)
    markers = []
    opened = ""
    for i,line in enumerate(lines):
        fence = FENCE.match(line.rstrip("\r\n"))
        if opened:
            if fence and fence[1][0] == opened[0] and len(fence[1]) >= len(opened) and not fence[2].strip():
                opened = ""
            continue
        if fence:
            opened = fence[1]
            continue
        mark = MARKER.match(line)
        if mark:
            heading_line = i + 1
            while heading_line < len(lines) and not lines[heading_line].strip():
                heading_line += 1
            heading = HEADING.match(lines[heading_line]) if heading_line < len(lines) else None
            if heading is None:
                raise ValueError(f"Node {mark[1]} has no following Markdown heading")
            markers.append((i,heading_line,mark[1],mark[2],heading[1]))
    for index, (_,heading_line,node,role,title) in enumerate(markers):
        end = markers[index+1][0] if index+1<len(markers) else len(lines)
        yield Unit(node,role,title,"".join(lines[heading_line:end]))
