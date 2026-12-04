from math import log,exp
differences=[2.,-2.]
values=[log(1+exp(-d)) for d in differences]
labels=['Preferred score ahead by 2','Preferred score behind by 2']
print([round(float(v),6) for v in values])
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.bar(range(len(values)),values,color="#42777c")
ax.margins(y=.2)
ax.set_xticks(range(len(labels)),labels,rotation=12)
ax.set_ylabel('Pairwise natural-log loss (nats)')
ax.set_title('14.1.3 Keep ranking and distance objectives distinct')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.1.3.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
