"""Check that the two editorial review ledgers account for the original scope."""
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    early = json.loads((ROOT / "evidence/scope-k01-k20-review.json").read_bytes())["requirements"]
    advanced = json.loads((ROOT / "evidence/advanced-depth/objective-review.json").read_bytes())["records"]
    audited = [(row["group"], row["requirement"]) for row in early + advanced]
    inventory = []
    for line in (ROOT / "docs/subject-inventory.md").read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^## (K\d+) ", line)
        if heading:
            group = heading[1]
        elif line.startswith("| ") and not line.startswith("| Inventory requirement "):
            name = line.split("|")[1].strip()
            inventory.append((group,name))
    assert len(audited) == len(set(audited)) == len(inventory) == 1406
    assert set(audited) == set(inventory), sorted(set(inventory) ^ set(audited))
    assert all(row.get("original_review") for row in advanced)
    summary = dict(inventory=len(inventory), early_content_review=sum(bool(row.get("content_review_completed")) for row in early),
                   advanced_original_route_review=len(advanced), early_dispositions=dict(Counter(r["disposition"] for r in early)),
                   advanced_original_dispositions=dict(Counter(r["original_review"]["disposition"] for r in advanced)))
    print(json.dumps(summary,indent=2))


if __name__ == "__main__":
    main()
