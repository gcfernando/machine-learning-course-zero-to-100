"""Generate or check the beginner rewrite's map against individual curriculum units."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

from course_markers import units

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs/seven-step-coverage.md"
STEPS = (
    "Introduction: build intuition",
    "What it is and why it matters",
    "When and where to use it",
    "Show the problem using the messy dataset",
    "Show how to fix or correctly handle the problem",
    "Show how to apply the concept to a model",
    "Show the complete client-application-to-model flow",
)


def heading_coverage(markdown):
    found = []
    fence = None
    for line in markdown.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1]
            elif marker[1].startswith(fence) and not line.strip()[len(marker[1]):].strip():
                fence = None
            continue
        if fence is None:
            match = re.fullmatch(r"#{2,6} ([1-7])\. (.+)", line)
            if match and match[2] == STEPS[int(match[1]) - 1]:
                found.append(int(match[1]))
    if found != sorted(set(found)):
        raise ValueError(f"Duplicated or unordered teaching steps: {found}")
    return found


def render(require_complete=False):
    manifest = json.loads((ROOT / "course-manifest.json").read_text(encoding="utf-8"))
    judgments = json.loads((ROOT / "docs/beginner-unit-review.json").read_text(encoding="utf-8"))
    by_id = {row["id"]: row for row in judgments}
    if len(judgments) != len(by_id) or set(by_id) != {node["id"] for node in manifest["nodes"]}:
        raise ValueError("First-read judgments must cover every registered unit exactly once")
    pages = {}
    sections = []
    answer_pages = {}
    practices = {}
    count = 0
    first_pending = None
    ordered = sorted(manifest["nodes"], key=lambda n: n["default_path_order"])
    for node in ordered:
        path = node["path"]
        if path not in pages:
            pages[path] = {unit.node: unit.markdown for unit in units((ROOT / path).read_text(encoding="utf-8-sig"))}
        body = pages[path][node["id"]]
        rating = by_id[node["id"]]
        if rating["difficulty"] not in {"Approachable", "Needs guidance", "Hard"} or not rating["reason"].strip():
            raise ValueError(f"{node['id']} needs a supported first-read judgment")
        if require_complete:
            goal = re.match(r"^#{1,6} [^\n]+\n\n\*\*By the end of this unit, you can ([^\n]+)\.\*\*", body)
            if not goal or f"**You’re ready to continue when you can {goal[1]}**" not in body:
                raise ValueError(f"{node['id']} lacks a matching opening goal and readiness check")
            labels = re.findall(r"\[\d\. ([^\]]+)\]\(#lesson-", body)
            if len(labels) != 3 or len(set(labels)) != 3:
                raise ValueError(f"{node['id']} needs three distinct reading-map labels")
            trial = body.index("**Try this before running code.**")
            work = body.index("**Worked reasoning.**")
            if not body.index("5. Show how to fix") < trial < work < body.index("6. Show how to apply"):
                raise ValueError(f"{node['id']} needs a prediction before the worked example")
        found = heading_coverage(body)
        if len(found) == 7:
            if require_complete:
                for group in ("Steps 1–3", "Steps 4–5", "Steps 6–7"):
                    prefix = f"{node['role'].capitalize()} {node['id']} / {group}"
                    if body.count(prefix) != 1:
                        raise ValueError(f"{node['id']} missing or repeated group {group}")
                if "<strong>Pause and try</strong>" not in body:
                    raise ValueError(f"{node['id']} missing the end-of-unit practice break")
            for check in ("**Recap.**", "**Check your understanding.**", "**Try it.**"):
                if check not in body:
                    raise ValueError(f"{node['id']} missing {check}")
            count += 1
        elif first_pending is None:
            first_pending = node
        if node["role"] == "chapter":
            sections += ["", f"## Chapter {int(node['id']):02} · {node['title']}", "",
                         "| ID | Level | Unit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Practice | Solution | First read | Why |",
                         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        prefix = "lesson-" + node["id"].replace(".", "-")
        lesson_url = "../" + quote(path)
        marks = []
        for number in range(1, 8):
            anchor = f"{prefix}-step-{number}"
            if number in found and body.count(f'<a id="{anchor}"></a>') != 1:
                raise ValueError(f"{path} missing or duplicated {anchor}")
            marks.append(f"[{number}]({lesson_url}#{anchor})" if number in found else "—")
        if len(found) == 7:
            practice = re.search(r"\*\*Try it\.\*\* ([^\n]+)\s+\[[^\]]+\]\(([^)]+)\)", body)
            if not practice or body.count(f'<a id="{prefix}-practice"></a>') != 1:
                raise ValueError(f"{node['id']} needs a linked exercise and answer")
            question, target = practice.groups()
            if question in practices:
                raise ValueError(f"{node['id']} repeats the exercise in {practices[question]}")
            practices[question] = node["id"]
            url = urlsplit(target)
            answer = (ROOT / path).parent.joinpath(url.path).resolve()
            if answer not in answer_pages:
                answer_pages[answer] = answer.read_text(encoding="utf-8-sig")
            if url.fragment:
                anchor = f'<a id="{url.fragment}"></a>'
                page = answer_pages[answer]
                if page.count(anchor) != 1:
                    raise ValueError(f"{node['id']} missing its answer section")
                section = page.split(anchor)[1].split('<a id="answer-')[0]
                check = re.search(r"\*\*Check your understanding\.\*\* ([^\n]+)", body)
                if question not in section or not check or check[1] not in section:
                    raise ValueError(f"{node['id']} questions differ from its answer key")
            answer_url = "../" + quote(answer.relative_to(ROOT).as_posix())
            if url.fragment:
                answer_url += "#" + url.fragment
            marks.extend([f"[Try]({lesson_url}#{prefix}-practice)", f"[Answer]({answer_url})"])
        else:
            marks.extend(["—", "—"])
        marks.extend([rating["difficulty"], rating["reason"].replace("|", "\\|")])
        label = node.get("title", node["objective"]).replace("|", "\\|")
        sections.append(f"| {node['id']} | {node['role']} | [{label}](../{path}#{node['anchor']}) | " +
                        " | ".join(marks) + " |")
    head = ["# Numbered learning map and seven-step coverage", "",
            f"The course contains **{len(ordered)} numbered units**. **{count}** have all seven explicit teaching headings, a recap, a question and a practice exercise. Each numbered link opens that step in its own unit. Try the exercise before opening its separate answer. The table counts embedded units separately from their parents.", ""]
    head += ["> [!NOTE]", "> 📚 Use column 4 to find the data, column 5 for the worked example, and column 7 to trace the result back to the application.", ""]
    head += ["**Read each row in three parts.** Steps 1–3 build intuition and explain the choice. Steps 4–5 inspect the records and work the calculation. Steps 6–7 connect the result to the fitted model and client. Each lesson closes with a pause for practice. [Companion files by folder and learning unit](companion-files/README.md)", ""]
    if first_pending and require_complete:
        raise ValueError(f"Missing teaching steps in unit {first_pending['id']} or later")
    if first_pending:
        n = first_pending
        title = n.get("title", n["objective"])
        head += [f"The next unit awaiting the rewrite is [{n['id']} · {title}](../{n['path']}#{n['anchor']}).", ""]
    head += ["Use the dotted IDs to follow the hierarchy. Start with Chapter 00 if a dataset, model, or prediction is new to you. Chapter 01 supplies the programming prerequisites. The linked chapter and lesson pages identify more specific prerequisites. The original course labels one embedded subtopic 33.1.st01.", "",
             "The seven columns correspond to the following teaching steps.", ""]
    head.extend(f"{i}. {label}" for i, label in enumerate(STEPS, 1))
    head += ["", "The first-read judgments are editorial estimates for a learner new to ML. Approachable means the visible task or a small hand calculation is sufficient. Needs guidance means an earlier idea or worked example is helpful. Hard means several mathematical, modeling or software ideas must work together. The final column identifies reasoning from the individual lesson. Model and application results have separate [execution notes](../projects/pre-call/lesson.md#reproduce-the-checks)."]
    return "\n".join(head + sections) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare the existing map with the teaching pages")
    args = parser.parse_args()
    expected = render(require_complete=args.check)
    if args.check:
        if not DEST.exists() or DEST.read_text(encoding="utf-8") != expected:
            raise SystemExit("Seven-step coverage is out of date")
        print("PASS coverage matches individual curriculum units")
    else:
        DEST.write_text(expected, encoding="utf-8", newline="\n")
        print(DEST)

