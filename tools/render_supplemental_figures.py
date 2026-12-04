"""Draw the introductory file example and three course graphs from their fixtures."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FixedLocator, NullLocator

ROOT = Path(__file__).resolve().parents[1]
BLUE = "#126792"
TEAL = "#0a7667"
ORANGE = "#a34d12"
PURPLE = "#75448c"
INK = "#20334b"


def clean_axes(ax, grid):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, color="#dce5ed", linewidth=.9)
    ax.tick_params(colors=INK)
    ax.title.set_fontweight("bold")


def first_run():
    source = (ROOT / "examples/hello.py").read_text(encoding="utf-8-sig").strip()
    assert source == 'print("I can run Python")'
    fig, ax = plt.subplots(figsize=(6, 2.45))
    fig.subplots_adjust(left=.01, right=.99, top=.99, bottom=.01)
    ax.set_axis_off()
    for y, bg, ink, title, code in [
        (.52, "#e5f4ee", "#075c4f", "1  ·  Save in your editor", source),
        (.02, "#edf2fc", "#214d84", "2  ·  Run and check the terminal", "I can run Python"),
    ]:
        ax.add_patch(FancyBboxPatch((.015, y), .97, .44, boxstyle="round,pad=.009,rounding_size=.028",
                                    transform=ax.transAxes, facecolor=bg, edgecolor="none"))
        ax.text(.052, y+.30, title, color=ink, weight="bold", fontsize=15, transform=ax.transAxes)
        ax.text(.052, y+.09, code, color=INK, family="DejaVu Sans Mono", fontsize=18, transform=ax.transAxes)
    fig.savefig(ROOT / "docs/figures/first-run.png", dpi=180)
    plt.close(fig)


def number_scales():
    fig, axes = plt.subplots(2, 1, figsize=(5.65, 3.9), layout="constrained")
    for ax, scale, title in zip(axes, ["linear", "log"], ["Linear · equal differences", "Log · equal ratios"]):
        ax.set_xscale(scale)
        ax.set_xlim((0, 105) if scale == "linear" else (.82, 122))
        ax.set_ylim(-.35, .37)
        ax.hlines(0, 1, 100, color="#748497", linewidth=1.5)
        for value, color, marker in zip([1, 10, 100], [BLUE, ORANGE, PURPLE], ["o", "s", "D"]):
            ax.scatter(value, 0, color=color, marker=marker, s=100, zorder=3)
        ax.xaxis.set_major_locator(FixedLocator([1, 10, 100]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xticks([1, 10, 100], ["1", "10", "100"])
        ax.set_yticks([])
        ax.spines[:].set_visible(False)
        ax.grid(axis="x", color="#d9e3ed")
        ax.tick_params(length=0, labelsize=13)
        ax.set_title(title, loc="left", color=INK, fontweight="bold")
    axes[-1].set_xlabel("Parcel count")
    fig.savefig(next(ROOT.glob("33-*/02-*/scales.png")), dpi=180)
    plt.close(fig)


def store_intervals():
    folder = ROOT / "projects/data-audit"
    data = json.loads((folder / "specialization-report.json").read_bytes())["partial_pooling"]
    fig, ax = plt.subplots(figsize=(6.3, 3.6), layout="constrained")
    labels = []
    for y, (name, color) in enumerate([("small", BLUE), ("large", TEAL), ("new", PURPLE)]):
        row = data[name]
        lo, hi = row["interval90"]
        mean = row["estimates"]["hierarchical"]
        assert 0 <= lo < mean < hi <= 1
        ax.hlines(y, lo, hi, color=color, lw=4)
        ax.plot([lo, hi], [y, y], "|", color=color, ms=13)
        ax.scatter(mean, y, marker="D", s=72, color=color, edgecolor="white", zorder=3)
        ax.annotate(f"{mean:.2f}", (mean,y), xytext=(0, 9), textcoords="offset points",
                    ha="center", color=INK, fontweight="bold")
        labels.append(f"{name.capitalize()} store\n{row['count']} trials")
    ax.set(xlim=(0,1), ylim=(2.55,-.58), yticks=range(3), yticklabels=labels,
           xlabel="Probability of success", title="Posterior means and central 90% intervals")
    clean_axes(ax,"x")
    fig.savefig(folder/"store-intervals.png", dpi=180)
    plt.close(fig)


def survival():
    folder = next(ROOT.glob("35-*/heldout-evidence"))
    report = json.loads((folder/"report.json").read_bytes())
    rows = report["horizons"]
    days = [row["day"] for row in rows]
    fig, (error, calibration) = plt.subplots(1,2,figsize=(10,4.7),layout="constrained")
    calibration.plot([0,1], [0,1], color="#737f89", linestyle=":", linewidth=1.6)
    for model, color, line in [("Kaplan-Meier", BLUE, "-"), ("Cox", ORANGE, "--")]:
        values = [row["models"][model]["ipcw_brier"] for row in rows]
        error.plot(days, values, color=color, linestyle=line, marker="o" if model=="Cox" else "s",
                   markersize=7, linewidth=2.5, label=model)
        for marker,row in zip(["o","s"],rows):
            groups = row["models"][model]["calibration"]
            calibration.scatter([g["predicted_survival"] for g in groups],
                                [g["observed_km_survival"] for g in groups],
                                marker=marker, s=70, facecolor=color if marker=="o" else "none",
                                edgecolor=color, linewidths=1.6, label=f"{model}, day {row['day']:g}")
    error.set(xlabel="Forecast horizon (days)", ylabel="IPCW Brier score", xticks=days,
              title="Weighted error on 80 machines")
    calibration.set(xlim=(0,1),ylim=(0,1),xlabel="Mean predicted survival",ylabel="Observed group survival (KM)",
                    title="Calibration across two plans")
    calibration.set_aspect("equal",adjustable="box")
    for ax in [error, calibration]:
        clean_axes(ax,"y")
        ax.legend(loc="upper left",bbox_to_anchor=(0,-.18),frameon=False,ncols=2,fontsize=9)
    fig.savefig(folder/"comparison.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    with plt.rc_context({"font.size":11,"axes.titlecolor":INK,"axes.labelcolor":INK,
                         "text.color":INK,"axes.spines.top":False,"axes.spines.right":False}):
        first_run()
        number_scales()
        store_intervals()
        survival()
