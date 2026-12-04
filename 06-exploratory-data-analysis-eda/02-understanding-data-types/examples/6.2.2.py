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
missing=data[["items","distance_km","channel","late"]].isna().sum()
print("missing by field",missing.to_dict())
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(missing.index,missing,color="#42777c")
ax.set(ylabel="Missing training values",ylim=(0,2),title="A blank requires a field policy")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.2.2.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
