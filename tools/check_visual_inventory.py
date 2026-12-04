"""Compare course PNGs against checkpoint 06, or verify its packaged instructional PNG inventory."""
import argparse
from collections import Counter
import hashlib
from io import BytesIO
import json
from pathlib import Path
import zipfile

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evidence/visual-refresh/asset-inventory.json"
BASELINE = "c42b32a91a8f62a54e9d70334874895cebf6b6728b5b85a47115387fd7c15063"
HISTORICAL_NAMES = {"completion-figures.png", "figure-review.png", "figures-contact.png", "figure-contact.png"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def role(name, paired):
    if name in paired:
        return "paired lesson"
    if Path(name).name in HISTORICAL_NAMES or (name.startswith("evidence/") and name != "evidence/advanced-release-audit/applications.png"):
        return "historical review evidence"
    return "supplementary instructional figure"


def build(baseline):
    assert digest(baseline.read_bytes()) == BASELINE
    paired = {n["pair"]["image"] for n in json.loads((ROOT / "course-manifest.json").read_bytes())["nodes"] if n.get("pair")}
    records = []
    with zipfile.ZipFile(baseline) as archive:
        for entry in sorted(archive.namelist()):
            if not entry.lower().endswith(".png"):
                continue
            name = entry.split("/", 1)[1]
            kind = role(name, paired)
            old = archive.read(entry)
            new = (ROOT / name).read_bytes()
            row = dict(path=name, role=kind, checkpoint06_sha256=digest(old))
            row["checkpoint07_sha256"] = digest(new)
            if kind in {"paired lesson", "supplementary instructional figure"}:
                with Image.open(BytesIO(old)) as a, Image.open(BytesIO(new)) as b:
                    assert b.format == "PNG"
                    different = a.size != b.size or ImageChops.difference(a.convert("RGB"), b.convert("RGB")).getbbox() is not None
                    assert different, ("unchanged pixels", name)
                    colors = b.convert("RGB").resize((96, 64)).getdata()
                    assert any(max(p) - min(p) > 40 for p in colors), ("missing color", name)
                    row.update(size=list(b.size), changed_pixels=True)
            elif kind == "historical review evidence":
                assert old == new, name
            records.append(row)
    report = dict(baseline_archive_sha256=BASELINE, counts=dict(Counter(r["role"] for r in records)), assets=records)
    assert len(records) == 746 and len(paired) == 538
    REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def verify():
    receipt = json.loads(REPORT.read_bytes())
    for item in receipt["assets"]:
        raw = (ROOT / item["path"]).read_bytes()
        if "checkpoint07_sha256" in item:
            assert digest(raw) == item["checkpoint07_sha256"], item["path"]
        else:
            with Image.open(BytesIO(raw)) as im:
                im.verify()
    return receipt["counts"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-zip", type=Path)
    args = parser.parse_args()
    if args.baseline_zip:
        build(args.baseline_zip)
    print(json.dumps(verify(), indent=2))
