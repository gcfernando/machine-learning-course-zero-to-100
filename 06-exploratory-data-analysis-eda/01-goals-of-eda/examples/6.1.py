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
counts=[len(data),int(data.distance_km.isna().sum()),int(data.late.sum())]
print("orders, blank distances, late",counts)
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(["All orders","Blank distance","Late"],counts,color="#42777c")
ax.set(ylabel="Training records",ylim=(0,13),title="Training data questions")
for i,value in enumerate(counts):ax.text(i,value+.15,str(value),ha="center")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
