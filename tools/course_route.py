"""Read the six phase sequences in the published beginner curriculum."""
import re

SECTION = re.compile(r"(?<![\d.])(\d+\.\d+(?:\.\d+)*)(?:[\u2013-](\d+\.\d+(?:\.\d+)*))?|complete Chapter (\d+)")


def phases(text, node_ids):
    for line in text.splitlines():
        if not re.match(r"\| [1-6]\. ", line):
            continue
        name, sequence, outcome = [part.strip() for part in line.split("|")[1:4]]
        steps = []
        for match in SECTION.finditer(sequence):
            first, last, chapter = match.groups()
            if chapter:
                steps.extend(sorted((n for n in node_ids if n == chapter or n.startswith(chapter + ".")),
                                    key=lambda n: tuple(map(int, n.split(".")))))
            elif last:
                a, b = first.split("."), last.split(".")
                if a[:-1] != b[:-1] or int(a[-1]) >= int(b[-1]):
                    raise ValueError(f"Unrecognized section range {first} to {last}")
                steps.extend(".".join(a[:-1] + [str(i)]) for i in range(int(a[-1]), int(b[-1]) + 1))
            else:
                steps.append(first)
        for step in steps:
            if step not in node_ids:
                raise ValueError(f"Unknown beginner lesson {step}")
        yield name, steps, outcome
