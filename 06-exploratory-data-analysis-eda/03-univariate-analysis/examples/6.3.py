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
print("items total,mean,median",int(data["items"].sum()),round(data["items"].mean(),3),float(data["items"].median()))
print("unique item values",data["items"].nunique())
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].hist(data["items"],bins=[0,5,10,15,20,25],edgecolor="black",color="#42777c")
axes[0].set(xlabel="Items per order",ylabel="Orders",title="Stated five-item bins")
axes[1].boxplot(data["items"])
axes[1].set(ylabel="Items per order",xticks=[1],xticklabels=["Training"],title="Quartiles and tail")
data.channel.value_counts().sort_index().plot.bar(ax=axes[2],color="#42777c",rot=0)
axes[2].set(ylabel="Orders",title="Channel frequencies")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.3.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
