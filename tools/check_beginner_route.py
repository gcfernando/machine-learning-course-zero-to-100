"""Verify or regenerate the optional prerequisite-aware beginner path."""
import argparse
import json
from pathlib import Path

from markdown.extensions.toc import slugify

from course_route import phases

ROOT = Path(__file__).resolve().parents[1]
ICONS = ["🗂️", "📊", "🧹", "🧪", "🧠", "🛠️"]


def render():
    docs = ROOT / "docs"
    rows = {r["id"]: r for r in json.loads((ROOT / "course-manifest.json").read_bytes())["nodes"]}
    route = list(phases((docs / "learning-paths.md").read_text(encoding="utf-8"), rows))
    assert len(route) == len(ICONS)
    ordered = [n for _, steps, _ in route for n in steps]
    assert len(set(ordered)) == len(ordered)
    for position, identity in enumerate(ordered, 1):
        assert rows[identity].get("optional_beginner_order", rows[identity]["default_path_order"]) == position, (identity, position)

    def link(identity):
        row = rows[identity]
        return f"[{identity} {row['objective']}](../{row['path']}#{row['anchor']})"

    seen = set()

    def bridges(identity):
        result = []
        for prereq in rows[identity].get("prerequisites", []):
            if prereq not in seen:
                result.extend(bridges(prereq))
                result.append(link(prereq))
                seen.add(prereq)
        return result

    first = rows[ordered[0]]
    lines = ["# 🧭 Optional beginner path", "",
             "> [!TIP]",
             "> **Optional path action**",
             f"> **🟢 [Open the first optional-path lesson · {first['objective']}](../{first['path']}#{first['anchor']})**", "",
             "This optional path groups lessons by the skills needed for a first project. It visits different chapters. For chapter order, follow the [main Chapter 00–40 route](course-route.md). To continue this optional path, return to this list and choose your next item. A lesson’s **Next** control always follows the main route. Bookmark your last lesson ID because your place is not saved automatically.", "",
             "| Phase | Lessons |", "|---|---:|"]
    for icon, (name, steps, _) in zip(ICONS, route):
        lines.append(f"| {icon} [{name}](#{slugify('Phase ' + name, '-')}) | {len(steps)} |")
    lines.extend(["", "**How to use this optional path.** Try each exercise before opening its answer. If you need a hint, try the fresh case. Follow listed preparation links, then return to the item. After the phase check, come back to this page to choose the next phase.", "",
                  "- [🏠 Course home](../README.md)", "- [📚 Main Chapter 00–40 route](course-route.md)", "- [Python command reference](#python-command-reference)", ""])
    for name, steps, outcome in route:
        number = name.split(".", 1)[0]
        phase_start = rows[steps[0]]
        start_href = f"../{phase_start['path']}#{phase_start['anchor']}"
        lines.extend(["## Phase " + name, "", "> [!TIP]", "> **Optional path action**",
                      f"> **[Start Phase {number} \u2014 {steps[0]} {phase_start['objective']}]({start_href})**",
                      ">", "> Already partway through? Select your first unfinished lesson in the list below.", "",
                      "**\U0001f3af By the end of this phase**", "", outcome, ""])
        if steps[0] == "32.1.1":
            lines.extend(["**File-saving diagram for Lesson 1**", "",
                          "![Logical folder diagram. The course folder contains examples, which contains hello.py. After Python setup, run python examples/hello.py from the course folder.](../assets/figures/32-getting-started-from-zero/figures/files.png)", "",
                          "Find the examples folder and save hello.py there. The diagram shows folder containment and a later run command, not an operating-system screenshot.", ""])
        for index, identity in enumerate(steps, 1):
            prep = bridges(identity)
            lines.append(f"{index}. " + link(identity))
            if prep:
                lines.append("    - Preparation: " + " → ".join(prep))
            seen.add(identity)
        lines.extend(["", "> [!IMPORTANT]", "> **🏁 Phase check.** Try the [readiness and spaced review](../39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/README.md) using an example from this phase.", "", "- [Back to phase choices](#optional-beginner-path)", "- [📚 Main Chapter 00–40 route](course-route.md)", ""])
    lines.extend(["**Finished Phase 6?** [Choose a specialization](learning-paths.md#03-specialization-paths) or [browse all chapters](chapters.md).", "",
                  "## Python command reference", "",
                  "After setting up the virtual environment in Lesson 2, use its interpreter from the course folder wherever a lesson shows `python`. Use the same command before `-m pip` to install a package. Some projects give instructions for a separate environment.", "",
                  "| Terminal | Interpreter command |", "|---|---|",
                  r"| Windows PowerShell | `.\.venv\Scripts\python.exe` |",
                  "| Linux shell | `./.venv/bin/python` |", ""])
    return "\n".join(lines), len(ordered), len(seen - set(ordered))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    material, steps, extras = render()
    path = ROOT / "docs/beginner-route.md"
    if args.write:
        path.write_text(material, encoding="utf-8")
    elif path.read_text(encoding="utf-8") != material:
        raise SystemExit("Beginner route differs from the curriculum or its prerequisites")
    print(f"PASS six phases, {steps} ordered headings, {extras} additional prerequisite headings")
