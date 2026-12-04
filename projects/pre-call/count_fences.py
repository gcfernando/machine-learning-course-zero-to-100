"""Reproduce the statistical-outlier lesson using measured training counts."""

from collections import Counter
from statistics import quantiles

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from contract import ROOT, clean
from orientation import read_calls


def main():
    accepted, _, _ = clean(read_calls())
    counts = [row["prior_contacts"] for row in accepted
              if row["customer_id"].startswith("customer-0-") and row["prior_contacts"] is not None]
    q1, _, q3 = quantiles(counts, n=4, method="inclusive")
    spread = q3 - q1
    lower, upper = q1 - 1.5 * spread, q3 + 1.5 * spread
    frequencies = Counter(counts)
    with sns.axes_style("whitegrid"):
        figure, (hist, probes) = plt.subplots(2, 1, sharex=True, figsize=(8.6, 4.8),
                                              height_ratios=(3, 1.4), layout="constrained")
        bars = hist.bar(sorted(frequencies), [frequencies[x] for x in sorted(frequencies)],
                        color="#19747d", edgecolor="#183b56", width=0.65)
        hist.bar_label(bars, padding=3)
        hist.set(ylabel="Training opportunities", ylim=(0, max(frequencies.values()) + 4),
                 title=f"Measured earlier-contact counts in {len(counts)} training opportunities")
        for axis in (hist, probes):
            axis.axvline(upper, linestyle="--", color="#993d13", linewidth=1.8)
            axis.grid(axis="x", visible=False)
        hist.text(upper - .12, 12, f"Upper fence {upper:g}", ha="right", color="#79300e")
        for count, marker, label in [(6, "o", "6: inside fence"), (9, "^", "9: flagged")]:
            probes.plot(count, 0, marker=marker, markersize=9, color="#193f69")
            probes.annotate(label, (count, 0), xytext=(0, 9), textcoords="offset points", ha="center")
        probes.set(xlabel="Earlier contacts (count)", yticks=[0], yticklabels=["Test probes"],
                   xticks=range(10), xlim=(-.6, 9.8), ylim=(-.45, .8))
        destination = ROOT.parents[1] / "assets/figures/pre-call/count-fences.png"
        destination.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(destination, dpi=175)
        plt.close(figure)
    print(f"{len(counts)} measured counts; Q1={q1:g}, Q3={q3:g}, fences=[{lower:g}, {upper:g}]")
    for probe in (6, 9):
        print(f"probe={probe}, outside_observed_range={not min(counts) <= probe <= max(counts)}, "
              f"outside_fences={not lower <= probe <= upper}")


if __name__ == "__main__":
    main()
