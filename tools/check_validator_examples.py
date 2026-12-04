"""Exercise file/fragment/case errors and fenced examples using temporary Markdown."""
import tempfile
from pathlib import Path
from course_markers import units
from check_markdown_links import audit


def main():
    fake = "<!-- node-id: 99; role: topic -->\n# Illustrative marker\n"
    body = "<!-- node-id: 1; role: topic -->\n# Actual lesson\n"
    for fence in ("````", "~~~"):
        authored = list(units(body + fence + "text\n" + fake + "```\n" + fake + fence + "\n"))
        assert [x.node for x in authored] == ["1"]
    try:
        list(units("<!-- node-id: 1; role: topic -->\nno heading\n"))
    except ValueError:
        pass
    else:
        raise AssertionError("A marker without a heading was accepted")
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        (root/"Target.md").write_text("# Real heading\n", encoding="utf-8")
        page = root/"README.md"
        page.write_text("# Start\n\n[Good](Target.md#real-heading)\n\n[Missing](Target.md#absent)\n\n[Case](target.md)\n",encoding="utf-8")
        errors = audit(root)["errors"]
        assert {tuple(row[1:]) for row in errors} == {("Target.md#absent","missing heading or anchor"),("target.md","missing file or case mismatch")}
    print("PASS fenced examples, invalid marker, valid anchor, missing anchor, exact-case paths")


if __name__ == "__main__":
    main()
