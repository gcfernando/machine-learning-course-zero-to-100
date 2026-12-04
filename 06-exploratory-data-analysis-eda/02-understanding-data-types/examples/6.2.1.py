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
print("channel frequencies",data.channel.value_counts().sort_index().to_dict())
print("item range",int(data["items"].min()),int(data["items"].max()))
fig,ax=plt.subplots(figsize=(5,3),layout="constrained")
data.channel.value_counts().sort_index().plot.bar(ax=ax,color="#42777c",rot=0)
ax.set(xlabel="Submission channel",ylabel="Training orders",title="Nominal categories have frequencies")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.2.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
