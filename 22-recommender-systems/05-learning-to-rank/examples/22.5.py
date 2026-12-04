from math import log,exp
score_difference=[2.,-2.]
values=[log(1+exp(-d)) for d in score_difference]
labels=['Relevant item ahead by two','Relevant item behind by two']
print([round(float(v),6) for v in values])
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
fig,ax=plt.subplots(figsize=(8,3),layout="constrained")
ax.bar(range(len(values)),values,color="#42777c")
ax.set_xticks(range(len(labels)),labels,rotation=12)
ax.set_ylabel("Fixture value under stated denominator")
ax.set_title('22.5 State whether the objective scores items or orders')
ax.margins(y=.2)
for i,value in enumerate(values):ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/22.5.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
