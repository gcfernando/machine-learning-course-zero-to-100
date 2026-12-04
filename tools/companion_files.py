"""Build the file-to-lesson tables used by the learner-facing chapter appendices."""

import argparse
import ast
from collections import defaultdict
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs/companion-files"


def inventory(manifest):
    names = set(manifest["sha256"])
    names.add("course-manifest.json")
    # Repository administration and public site assets also accompany a checkout.
    git = shutil.which("git")
    result = None
    if git:
        result = subprocess.run(
            [git, "-c", "safe.directory=" + ROOT.as_posix(), "ls-files", "-z"],
            cwd=ROOT,
            capture_output=True,
            check=False,
        )
    if result is not None and result.returncode == 0:
        names.update(result.stdout.decode().split("\0"))
    else:
        names.add("evidence/checkpoint-validation.json")
        for folder in (
            ".github",
            "_data",
            "_layouts",
            "assets/css",
            "assets/js",
            "assets/images",
            "assets/figures/outputs",
            "outputs",
        ):
            names.update(
                p.relative_to(ROOT).as_posix()
                for p in (ROOT / folder).rglob("*")
                if p.is_file()
            )
        names.update(
            p.name
            for p in ROOT.iterdir()
            if p.is_file() and p.suffix.lower() not in {".pdf", ".zip"}
        )
    return sorted(
        name
        for name in names
        if name
        and not name.startswith("_workbook/")
        and not name.startswith("docs/companion-files/")
        and name != "sample_ml_lesson.pdf"
        and (ROOT / name).is_file()
    )


def link(page, name, label, fragment=""):
    path = Path(os.path.relpath(ROOT / name, page.parent)).as_posix()
    return (
        "["
        + label.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        + "]("
        + quote(path, safe="/.-_")
        + fragment
        + ")"
    )


def unit_files(nodes):
    owners = defaultdict(list)
    roles = {}
    for n in nodes:
        items = [(n["path"], "Seven-step lesson")]
        for k in ("image", "display_image"):
            if k in n.get("pair", {}):
                items.append(
                    (
                        n["pair"][k],
                        "Worked figure"
                        if k == "image"
                        else "Figure displayed in the lesson",
                    )
                )
        for k, label in (
            ("solution_path", "Worked answer"),
            ("retry_path", "Fresh practice"),
        ):
            if k in n.get("quiz", {}):
                items.append((n["quiz"][k].split("#")[0], label))
        for name, role in items:
            if n not in owners[name]:
                owners[name].append(n)
            roles.setdefault(name, role)
    return owners, roles


def purpose(name):
    p = ROOT / name
    suffix = p.suffix.lower()
    if suffix == ".md":
        heading = re.search(r"^# (.+)$", p.read_text(encoding="utf-8-sig"), re.M)
        return heading[1] if heading else "Supporting reading"
    if suffix == ".py":
        try:
            doc = ast.get_docstring(ast.parse(p.read_text(encoding="utf-8-sig")))
        except (UnicodeError, SyntaxError):
            doc = None
        if doc:
            return doc.splitlines()[0][:160]
        if "solutions" in p.parts:
            return "Run the worked answer and inspect its output."
        if "practice" in p.parts:
            return "Run the changed input for the practice exercise."
        if "examples" in p.parts:
            return "Reproduce the worked calculation."
        return "Python program for this folder’s calculation or verification."
    if suffix == ".csv":
        import csv

        with p.open(encoding="utf-8-sig", newline="") as src:
            cols = next(csv.reader(src), [])
        return (
            "Data columns include " + ", ".join(cols[:4]) + "."
            if cols
            else "Tabular data for the example."
        )
    if name.startswith("evidence/") or "/evidence/" in name:
        return "Recorded output or review evidence for the named check."
    if "requirements" in p.name:
        return "Package requirements for reproducing this environment."
    return {
        ".png": "Figure or visual check for the worked example.",
        ".svg": "Vector artwork used by the reader.",
        ".ipynb": "Executable notebook with worked examples and outputs.",
        ".onnx": "Exported model for the runtime example.",
        ".json": "Machine-readable records, settings or results.",
        ".css": "Presentation rules for the course reader.",
        ".js": "Browser-side behavior.",
        ".html": "Application or reader layout.",
        ".wav": "Audio fixture for the speech lesson.",
        ".yml": "Configuration used to run or publish the project.",
        ".pdf": "Supporting document.",
        ".txt": "Text fixture, instructions or recorded values.",
    }.get(suffix, "Supporting project file.")


def folder_guide(folder, names):
    """Explain how to use this folder at the point a learner enters it."""
    parts = Path(folder).parts
    leaf = parts[-1] if parts else ""
    kinds = {Path(name).suffix.lower() for name in names}
    if leaf == "practice":
        return "Choose the file carrying your unit number. Predict what the changed input will do and write down your reasoning before opening its retry answer."
    if leaf == "solutions":
        return "Open the answer for the unit you attempted. Compare your first differing step with the worked calculation, then return to the fresh practice case."
    if leaf == "examples":
        return "Open the program identified by the worked lesson. Run it from the working directory specified there and compare its output with the lesson’s recorded values."
    if "figures" in parts or kinds and kinds <= {".png", ".jpg", ".svg"}:
        return "Open a figure beside its worked example. Read the labels and units, then match one plotted value, box or arrow to the corresponding calculation."
    if leaf == "evidence" or "evidence" in parts:
        return "Use these records to check a reported result. Match the input, run or model version before comparing values from two executions."
    if leaf == "data" or "data" in parts and ".csv" in kinds:
        return "Read the column names and one complete record before doing arithmetic. The project lesson defines the units, missing values and outcome."
    if leaf == "pre-call":
        return "Start with lesson.md to follow one synthetic opportunity from the CSV to the browser. The neighboring programs implement validation, fitting, scoring and service startup."
    if leaf == "tools":
        return "Choose a check by the claim you want to verify. Structural checks inspect the documents. Execution checks run calculations and compare their results."
    if any(Path(name).name == "README.md" for name in names):
        return "Open this folder’s README first. It introduces the material and links to the smaller units or supporting files you can use next."
    if ".ipynb" in kinds:
        return "Open the notebook to follow the worked cells in their original order. Use the associated inputs and setup instructions when reproducing the computation."
    if ".py" in kinds:
        return "Open the program alongside its instructions. Identify its inputs and working directory before running it, then compare the result with the associated example."
    return "Use the file descriptions to find the original source or supporting record for the item you are studying."


def render():
    manifest = json.loads((ROOT / "course-manifest.json").read_bytes())
    nodes = sorted(manifest["nodes"], key=lambda n: n["default_path_order"])
    chapters = {int(n["id"]): n for n in nodes if n["role"] == "chapter"}
    owners, roles = unit_files(nodes)
    by_folder = defaultdict(list)
    for n in nodes:
        by_folder[str(Path(n["path"]).parent).replace("\\", "/")].append(n)
    groups = defaultdict(list)
    for name in inventory(manifest):
        match = re.match(r"(?:assets/figures/)?(\d{2})-[^/]+/", name)
        group = int(match[1]) if match and int(match[1]) in chapters else "shared"
        groups[group].append(name)
    pages = {}
    for key, names in groups.items():
        chapter = chapters.get(key)
        page = DEST / (f"{key:02}.md" if chapter else "shared.md")
        title = (
            f"Chapter {key:02} · {chapter['title']}"
            if chapter
            else "Shared project and course files"
        )
        lines = [
            f"# {title}",
            "",
            '<link rel="stylesheet" href="../../assets/lesson-pages.css">',
            "",
            '<p class="lesson-band"><strong>Appendix / Companion files</strong></p>',
            "",
            "> [!NOTE]",
            "> 📚 Use the lesson for the explanation and the file for the exact inputs, calculation or result.",
            "",
            link(page, "docs/companion-files/README.md", "All chapter appendices")
            + (
                " · " + link(page, chapter["path"], "Chapter learning map")
                if chapter
                else ""
            ),
            "",
        ]
        folders = defaultdict(list)
        for name in names:
            folders[Path(name).parent.as_posix()].append(name)
        for folder, files in sorted(folders.items()):
            lines += [
                f"## {folder}",
                "",
                folder_guide(folder, files),
                "",
                "| File | Purpose | Learning unit |",
                "|---|---|---|",
            ]
            for name in files:
                linked = owners.get(name, [])
                if not linked and chapter:
                    lineage = Path(name).parent
                    while lineage != lineage.parent and not by_folder.get(
                        lineage.as_posix()
                    ):
                        lineage = lineage.parent
                    choices = by_folder.get(lineage.as_posix(), [])
                    matched = [
                        n
                        for n in choices
                        if re.search(
                            r"(?<!\d)"
                            + re.escape(n["id"]).replace(r"\.", r"[.-]")
                            + r"(?![.-]\d|\d)",
                            Path(name).stem,
                        )
                    ]
                    linked = (
                        matched
                        or [n for n in choices if n["role"] in ("chapter", "topic")][:1]
                        or [chapter]
                    )
                label = ", ".join(
                    link(page, n["path"], n["id"], "#" + n["anchor"]) for n in linked
                )
                desc = roles[name] if name in roles else purpose(name)
                desc = (
                    re.sub(r"\s+", " ", desc)
                    .replace("|", "\\|")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                )
                lines.append(
                    "| "
                    + link(page, name, Path(name).name)
                    + " | "
                    + desc
                    + " | "
                    + (label or "Shared resource")
                    + " |"
                )
            lines.append("")
        pages[page] = "\n".join(lines) + "\n"
    index = DEST / "README.md"
    lines = [
        "# Course companion files",
        "",
        '<link rel="stylesheet" href="../../assets/lesson-pages.css">',
        "",
        '<p class="lesson-band"><strong>Appendix / Reproduce the lessons</strong></p>',
        "",
        "> [!TIP]",
        "> 📚 Start with a learning unit. Use its appendix to find the program, input rows, figure and worked answer.",
        "",
        "The chapter appendices organize the files by their actual folders. Files shared between chapters have a separate table. Use the complete learning map to see each unit’s seven teaching steps. "
        + link(index, "docs/seven-step-coverage.md", "Numbered learning map"),
        "",
        "| Chapter | Companion files | Chapter | Companion files |",
        "|---|---|---|---|",
    ]
    for k in range(0, len(chapters), 2):
        row = []
        for j in (k, k + 1):
            if j in chapters:
                row.extend((f"{j:02}", f"[{chapters[j]['title']}]({j:02}.md)"))
            else:
                row.extend(
                    ("Shared", "[Projects, tools and reference files](shared.md)")
                )
        lines.append("| " + " | ".join(row) + " |")
    pages[index] = "\n".join(lines) + "\n"
    return pages


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    pages = render()
    DEST.mkdir(parents=True, exist_ok=True)
    for page, content in pages.items():
        if args.check:
            if not page.is_file() or page.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Out-of-date companion table: {page}")
        else:
            page.write_text(content, encoding="utf-8", newline="\n")
    print(
        f"{len(pages)} companion file tables checked"
        if args.check
        else f"Wrote {len(pages)} appendix pages"
    )
