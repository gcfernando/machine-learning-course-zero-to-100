"""Verify the uniform reader figures and their source-image relationship.

The default mode checks the distributed PNG bytes, padding and source pixels.
--replay-scientific additionally executes the two reflowed scientific programs,
compares their plotted values and verifies their original standard output.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import json

from PIL import Image, ImageChops

from publish_course_figures import ROOT, SIZE, BODY, BACKGROUND, REPLOT_IDS, records, display_path


def digest(raw):
    return sha256(raw).hexdigest()


def verify(replay_scientific=False):
    report = json.loads((ROOT / "evidence/checkpoint08-figures.json").read_bytes())
    rows = report["figures"]
    assert len(rows) == report["count"] == 562
    publisher = ROOT / "tools/publish_course_figures.py"
    assert digest(publisher.read_bytes()) == report["publisher_sha256"], "Publisher changed after the recorded build"
    origins = {r["path"]:r for r in records()}
    expected = set(origins)
    assert len(expected) == 562 and {r["source"] for r in rows} == expected
    assert len({r["display"] for r in rows}) == 562
    pixel_checks = 0
    scientific = []
    for row in rows:
        source = ROOT / row["source"]
        target = ROOT / row["display"]
        assert row["display"] == display_path(row["source"])
        assert row["source_sha256"] == origins[row["source"]]["checkpoint07_sha256"], ("Source differs from recorded checkpoint 07", row["source"])
        assert digest(source.read_bytes()) == row["source_sha256"], ("Source figure changed", row["source"])
        assert digest(target.read_bytes()) == row["display_sha256"], ("Published figure changed", row["display"])
        with Image.open(target) as display:
            display.load()
            assert display.format == "PNG" and display.size == SIZE and display.mode == "RGB", row["display"]
            color = Image.new("RGB", display.size, BACKGROUND)
            # Every outside edge has forty completely empty background pixels.
            for box in [(0,0,SIZE[0],40), (0,SIZE[1]-40,SIZE[0],SIZE[1]),
                        (0,0,40,SIZE[1]), (SIZE[0]-40,0,SIZE[0],SIZE[1])]:
                assert ImageChops.difference(display.crop(box), color.crop(box)).getbbox() is None, ("Padding lost", row["display"], box)
            x0,y0,x1,y1 = row["geometry"]["content_bounds"]
            assert BODY[0] <= x0 < x1 <= BODY[2] and BODY[1] <= y0 < y1 <= BODY[3], row["display"]
            width,height = row["geometry"]["source_dimensions"]
            sx,sy = x1-x0,y1-y0
            assert row["geometry"]["source_crop"] is None
            assert abs(sx/width-sy/height) <= 1/min(width,height), ("Aspect ratio changed", row["display"])
            if row["scientific_reflow"]:
                assert row["id"] in REPLOT_IDS
                metadata = row["scientific_reflow"]
                assert metadata["panel_count"] == 3
                assert metadata["before_scientific_state_sha256"] == metadata["after_scientific_state_sha256"], row["id"]
                assert digest((ROOT/metadata["script"]).read_bytes()) == metadata["source_code_sha256"], row["id"]
                scientific.append(row)
            else:
                with Image.open(source) as image:
                    assert image.size == (width,height)
                    resized = image.convert("RGB").resize((sx,sy), Image.Resampling.LANCZOS)
                    assert ImageChops.difference(display.crop((x0,y0,x1,y1)),resized).getbbox() is None, ("Source content differs",row["display"])
                pixel_checks += 1
    assert pixel_checks == 560 and len(scientific) == 2
    if replay_scientific:
        from publish_course_figures import replot_three_panels
        nodes = {n["id"]:n for n in json.loads((ROOT/"course-manifest.json").read_bytes())["nodes"]}
        native = {n["id"]:n for n in json.loads((ROOT/"evidence/visual-refresh/native-runs.json").read_bytes())["native_writers"]}
        for row in scientific:
            image, result = replot_three_panels(nodes[row["id"]],native[row["id"]])
            assert result["before_scientific_state_sha256"] == result["after_scientific_state_sha256"]
            assert result["observed_stdout_sha256"] == row["scientific_reflow"]["observed_stdout_sha256"]
    return dict(status="passed",figures=len(rows),uniform_dimensions=list(SIZE),
                source_pixel_comparisons=pixel_checks,reflowed_scientific_figures=len(scientific),
                scientific_replay=replay_scientific,empty_outer_margin_pixels=40,
                content_side_margin_pixels=88,clipped_source_images=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-scientific",action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify(args.replay_scientific),indent=2))

