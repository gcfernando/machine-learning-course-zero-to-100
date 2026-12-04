weight=2.;gradient=.5;rate=.1;decay=.1;denominator=2.
coupled=weight-rate*(gradient+decay*weight)/denominator
decoupled=weight-rate*gradient/denominator-rate*decay*weight
values=[coupled,decoupled]
labels=['L2 gradient through denominator','Separate weight decay']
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
ax.set_ylabel('Updated parameter weight')
ax.set_title('14.3.1 Compare coupled and decoupled adaptive decay')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.3.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
