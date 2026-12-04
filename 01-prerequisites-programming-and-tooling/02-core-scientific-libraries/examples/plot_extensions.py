from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.express as px

out = Path(__file__).resolve().parents[3] / "outputs" / "chapter-one"
out.mkdir(parents=True, exist_ok=True)
data = pd.DataFrame({"van": ["A", "B", "C"], "parcels": [2, 4, 3]})
fig, ax = plt.subplots(figsize=(5, 3.6), layout="constrained")
sns.barplot(data=data, x="van", y="parcels", errorbar=None, ax=ax, color="#126c91", saturation=1)
ax.bar_label(ax.containers[0], padding=3, fontsize=13, fontweight="bold")
ax.margins(y=0.18)
ax.set_axisbelow(True)
ax.grid(axis="y", color="#dce4ec")
sns.despine(ax=ax)
ax.set(xlabel="Van", ylabel="Parcels", title="Parcels carried by each van")
fig.savefig(out / "seaborn-counts.png", dpi=180)
interactive = px.bar(data, x="van", y="parcels", labels={"parcels": "Parcels"}, title="Parcels carried by each van", text="parcels", color_discrete_sequence=["#126c91"])
interactive.write_html(out / "plotly-counts.html", include_plotlyjs=True)
print(data["parcels"].tolist())
print("PNG and offline HTML saved")
