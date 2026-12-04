from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
data=training()
groups=data.groupby("channel",sort=True).late.agg(["sum","count"])
print(groups.to_dict("index"))
rates=groups["sum"]/groups["count"]
intervals=[wilson(int(row["sum"]),int(row["count"])) for _,row in groups.iterrows()]
print("Wilson95",[[round(x,3) for x in pair] for pair in intervals])
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(groups.index,rates,color="#42777c")
ax.errorbar(range(2),rates,yerr=[[p-lo for p,(lo,hi) in zip(rates,intervals)],[hi-p for p,(lo,hi) in zip(rates,intervals)]],fmt="none",ecolor="black",capsize=5)
ax.set(ylabel="Late orders / observed training orders",ylim=(0,1),title="Two small channel groups")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.1.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
