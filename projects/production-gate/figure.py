from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parent
report = json.loads((root / 'evidence/run.json').read_text())
labels = ['2 items', '5 items']
values = [report['predictions'][str(value)]['probability_late'] for value in [2, 5]]
fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
bars = ax.barh(labels, values, height=.46, color=["#196e99", "#a94e12"])
ax.bar_label(bars, fmt="%.4f", padding=5, fontsize=12, fontweight="bold")
ax.axvline(.5, linestyle="--", color="#49315e", linewidth=1.8, label="Review cutoff 0.50")
ax.set(xlim=(0, 1), xlabel="Probability of a late order", title="Which orders reach the review cutoff?")
ax.set_axisbelow(True)
ax.grid(axis="x", color="#dbe4ed")
ax.spines[["top", "right", "left"]].set_visible(False)
ax.title.set_fontweight("bold")
ax.legend(loc="upper left", bbox_to_anchor=(0, -.2), frameon=False)
fig.savefig(root / "evidence/predictions.png", dpi=180)
plt.close(fig)
