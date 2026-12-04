"""Publish every instructional course figure with the same padded presentation.

Source PNGs and scientific example programs stay at their documented paths.
Run this publisher after intentionally regenerating a source figure. Only the
reader-facing assets/figures PNGs and checkpoint08 publication report are written.
"""
from contextlib import redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
import argparse
import json
import os
import runpy
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evidence/checkpoint08-figures.json"
SIZE = (2240, 1800)
BODY = (88, 244, 2152, 1712)
BACKGROUND = "#edf3f8"
INK = "#172942"
BLUE = "#126a91"
TEAL = "#087f71"
FONT_ROOT = Path(matplotlib.get_data_path()) / "fonts/ttf"
SMALL = ImageFont.truetype(str(FONT_ROOT / "DejaVuSans-Bold.ttf"), 29)
TITLE = ImageFont.truetype(str(FONT_ROOT / "DejaVuSans-Bold.ttf"), 43)
REPLOT_IDS = {"6.3", "6.5"}


def digest(raw):
    return sha256(raw).hexdigest()


def display_path(source):
    return (Path("assets/figures") / source).as_posix()


def records():
    inventory = json.loads((ROOT / "evidence/visual-refresh/asset-inventory.json").read_bytes())
    return [r for r in inventory["assets"] if r["role"] in {"paired lesson", "supplementary instructional figure"}]


def flat_values(values):
    import numpy as np
    if values is None:
        return None
    data = np.asarray(values)
    return dict(shape=list(data.shape), values=data.tolist())


def scientific_state(figure):
    """Measure plotted values separately from subplot positions and text style."""
    result = []
    for axis in figure.axes:
        result.append(dict(
            labels=[axis.get_xlabel(), axis.get_ylabel(), axis.get_title()],
            scales=[axis.get_xscale(), axis.get_yscale()],
            limits=[list(axis.get_xlim()), list(axis.get_ylim())],
            lines=[dict(x=flat_values(line.get_xdata()), y=flat_values(line.get_ydata())) for line in axis.lines],
            patches=[dict(type=type(p).__name__, path=p.get_path().vertices.tolist(),
                          bounds=list(p.get_bbox().bounds) if hasattr(p, "get_bbox") else None)
                     for p in axis.patches],
            collections=[dict(offsets=flat_values(c.get_offsets()), values=flat_values(c.get_array())) for c in axis.collections],
            images=[dict(values=flat_values(i.get_array()), extent=list(i.get_extent()),
                         color_limits=list(i.get_clim()), colormap=i.get_cmap().name) for i in axis.images]))
    return json.dumps(result, sort_keys=True, default=float)


def replot_three_panels(node, native):
    """Reflow two three-panel charts into a larger two-column reading layout."""
    from matplotlib.figure import Figure
    import matplotlib.pyplot as plt
    old_save = Figure.savefig
    captured = []
    metadata = {}
    output = StringIO()
    original_cwd = Path.cwd()
    original_paths = list(sys.path)

    def capture(figure, destination, **kwargs):
        assert len(figure.axes) == 3, node["id"]
        figure.canvas.draw()
        before = scientific_state(figure)
        figure.set_layout_engine(None)
        grid = figure.add_gridspec(2, 2)
        for index, axis in enumerate(figure.axes):
            axis.set_subplotspec(grid[index // 2, index % 2])
        figure.set_size_inches(13.5, 10.1)
        figure.set_layout_engine("constrained")
        figure.get_layout_engine().set(w_pad=.20, h_pad=.20, wspace=.12, hspace=.16)
        figure.canvas.draw()
        assert scientific_state(figure) == before, ("Scientific values changed while arranging panels", node["id"])
        buffer = BytesIO()
        old_save(figure, buffer, format="png", dpi=160, bbox_inches="tight", pad_inches=.18)
        captured.append(buffer.getvalue())
        metadata.update(method="Three unchanged scientific panels in a two-column grid",
                        before_scientific_state_sha256=digest(before.encode()),
                        after_scientific_state_sha256=digest(scientific_state(figure).encode()),
                        panel_count=3)

    try:
        Figure.savefig = capture
        os.chdir(ROOT)
        with redirect_stdout(output):
            runpy.run_path(str(ROOT / native["script"]), run_name="__main__")
    finally:
        Figure.savefig = old_save
        os.chdir(original_cwd)
        sys.path[:] = original_paths
        plt.close("all")
    assert len(captured) == 1
    assert digest(output.getvalue().encode()) == native["stdout_sha256"], node["id"]
    metadata.update(script=native["script"], source_code_sha256=digest((ROOT / native["script"]).read_bytes()),
                    observed_stdout_sha256=digest(output.getvalue().encode()),
                    rendered_content_sha256=digest(captured[0]))
    return Image.open(BytesIO(captured[0])).convert("RGB"), metadata


def wrap(text, font, width):
    lines = []
    for paragraph in text.splitlines() or [""]:
        words = paragraph.split()
        current = ""
        for word in words:
            candidate = word if not current else current + " " + word
            if current and font.getlength(candidate) > width:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
    return lines


def frame(content, label, title):
    canvas = Image.new("RGB", SIZE, BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((40, 40, SIZE[0]-41, SIZE[1]-41), radius=34, fill="white", outline="#c3d4e4", width=3)
    draw.rounded_rectangle((88, 80, 104, 210), radius=7, fill=BLUE)
    draw.text((132, 82), label, font=SMALL, fill=TEAL)
    title_font = TITLE
    while True:
        title_lines = wrap(title, title_font, 1990)
        if len(title_lines) <= 2 or title_font.size <= 29:
            break
        title_font = ImageFont.truetype(str(FONT_ROOT / "DejaVuSans-Bold.ttf"), title_font.size-2)
    assert len(title_lines) <= 2, ("Figure title is too long", title)
    for index, line in enumerate(title_lines):
        draw.text((132, 129 + index*(title_font.size+8)), line, font=title_font, fill=INK)
    left, top, right, bottom = BODY
    scale = min((right-left)/content.width, (bottom-top)/content.height)
    fitted = content.resize((round(content.width*scale), round(content.height*scale)), Image.Resampling.LANCZOS)
    x = left + (right-left-fitted.width)//2
    y = top + (bottom-top-fitted.height)//2
    canvas.paste(fitted, (x, y))
    return canvas, dict(source_dimensions=list(content.size), displayed_dimensions=list(fitted.size),
                        content_bounds=[x,y,x+fitted.width,y+fitted.height], source_crop=None,
                        x_scale=fitted.width/content.width, y_scale=fitted.height/content.height)


def build():
    nodes = json.loads((ROOT / "course-manifest.json").read_bytes())["nodes"]
    by_image = {n["pair"]["image"]: n for n in nodes if n.get("pair")}
    chapter_titles = {n["id"]: n["objective"] for n in nodes if n["role"] == "chapter"}
    native = {n["id"]: n for n in json.loads((ROOT / "evidence/visual-refresh/native-runs.json").read_bytes())["native_writers"]}
    names = {
        "docs/figures/first-run.png": "Save a program, then run it",
        "32-getting-started-from-zero/figures/files.png": "The project folder and your Python file",
        "projects/production-gate/evidence/predictions.png": "Held-out predictions and the review threshold",
        "evidence/advanced-release-audit/applications.png": "Measured results for advanced applications",
    }
    outcomes = []
    for entry in records():
        source = entry["path"]
        node = by_image.get(source)
        metadata = {}
        if node and node["id"] in REPLOT_IDS:
            image, metadata = replot_three_panels(node, native[node["id"]])
        else:
            with Image.open(ROOT / source) as original:
                image = original.convert("RGB")
        chapter = source[:2] if source[:2].isdigit() else "SUPPORT"
        label = "CHAPTER " + chapter
        if node:
            if node["id"] in native:
                label += "  ·  FIGURE " + node["id"]
                title = node["objective"]
            else:
                label += "  ·  WORKED EXAMPLE"
                title = chapter_titles[str(int(chapter))]
        else:
            title = names.get(source, Path(source).stem.replace("-", " ").replace("_", " ").capitalize())
            label = "COURSE PRACTICE" if chapter == "SUPPORT" else label + "  ·  SUPPORTING FIGURE"
        rendered, geometry = frame(image, label, title)
        target = ROOT / display_path(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        rendered.save(target, compress_level=6)
        outcomes.append(dict(source=source, source_sha256=digest((ROOT/source).read_bytes()),
                             display=display_path(source), display_sha256=digest(target.read_bytes()),
                             id=node["id"] if node else None, role=entry["role"],
                             format="PNG", dimensions=list(SIZE), label=label, title=title,
                             geometry=geometry, scientific_reflow=metadata or None))
    assert len(outcomes) == 562
    report = dict(format_version=1, canvas=list(SIZE), outer_margin_pixels=40,
                  content_margin_pixels=88, body_bounds=list(BODY),
                  method="Uniform PNG reader presentation with proportional fit, full source extent and explicit outer padding. Original source PNGs remain at their scientific program paths. Two three-panel scientific charts are reflowed using the actual original programs and measured artist-state equality.",
                  publisher_sha256=digest(Path(__file__).read_bytes()), count=len(outcomes), figures=outcomes)
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print("Published", len(outcomes), "uniform reader figures", SIZE)


if __name__ == "__main__":
    build()

