"""Verify original teaching programs, image sources, lesson code and assessments against checkpoint 07."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from course_markers import FENCE, units

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evidence/checkpoint08/teaching-preservation.json"
BASELINE = "150a46404a1e453b65abeb0f48290afa0e3fc3484842c96cf3b7edf1d43b39ba"
GUARDS = {"check_pilot_exercises.py", "check_ch03_ch07_exercises.py", "check_lessons.py",
          "check_worked_cases.py", "check_structure.py"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def fences(source):
    blocks = []
    opened = ""
    for line in source.splitlines(keepends=True):
        match = FENCE.match(line.rstrip("\r\n"))
        if opened:
            if match and match[1][0] == opened[0] and len(match[1]) >= len(opened) and not match[2].strip():
                blocks.append(digest("".join(body).encode()))
                opened = ""
            else:
                body.append(line)
        elif match:
            opened = match[1]
            body = []
    assert not opened, "Unclosed fenced code"
    return blocks


def text_contract(source):
    prompts = {}
    for unit in units(source):
        if unit.role == "chapter":
            continue
        start = re.search(r"^#{2,3} Practical quiz\b[^\n]*$", unit.markdown, re.M | re.I)
        assert start, unit.node
        # The assessed task ends when the reader opens a hint/answer or reaches an answer link.
        prompt = re.split(r"^\s*(?:<details|\[Worked answer\]|<!-- learning-navigation:)", unit.markdown[start.end():], maxsplit=1, flags=re.M)[0]
        prompt = re.sub(r"^>\s*\[!(?:NOTE|TIP|IMPORTANT)\]\s*$", "", prompt, flags=re.M)
        prompt = " ".join(re.sub(r"^> ?", "", prompt, flags=re.M).split())
        prompts[unit.node] = digest(prompt.encode())
    return {"fences": fences(source), "prompts": prompts}


def create(archive_path):
    assert digest(archive_path.read_bytes()) == BASELINE, "Unexpected baseline archive"
    protected = {}
    documents = {}
    with zipfile.ZipFile(archive_path) as z:
        for path in z.namelist():
            rel = path.split("/", 1)[1]
            suffix = Path(rel).suffix.lower()
            if suffix == ".md":
                contract = text_contract(z.read(path).decode("utf-8-sig").replace("\r\n", "\n"))
                documents[rel] = contract
            elif (suffix in {".png", ".jpg", ".jpeg", ".ipynb", ".csv", ".onnx", ".wav", ".raw", ".bin"}
                  or suffix == ".py" and (not rel.startswith("tools/") or Path(rel).name in GUARDS)):
                protected[rel] = digest(z.read(path))
    assert sum(len(v["prompts"]) for v in documents.values()) == 538
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(dict(baseline_sha256=BASELINE, files=protected, markdown=documents), indent=2) + "\n", encoding="utf-8")


def verify():
    receipt = json.loads(REPORT.read_bytes())
    assert receipt["baseline_sha256"] == BASELINE
    for name, old in receipt["files"].items():
        assert digest((ROOT/name).read_bytes()) == old, ("Original asset or program changed", name)
    for name, old in receipt["markdown"].items():
        current = text_contract((ROOT/name).read_text(encoding="utf-8-sig"))
        assert old == current, ("Teaching code or assessed prompt changed", name, [k for k in old if old[k]!=current[k]])
    print(json.dumps({"original_files": len(receipt["files"]), "markdown_files": len(receipt["markdown"]),
                      "fenced_examples": sum(len(x["fences"]) for x in receipt["markdown"].values()),
                      "assessed_lesson_prompts": sum(len(x["prompts"]) for x in receipt["markdown"].values())}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline-zip", type=Path)
    args = p.parse_args()
    if args.baseline_zip:
        create(args.baseline_zip)
    verify()
