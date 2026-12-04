runs=[('baseline',.9,1),('candidate',.7,5),('large',.65,50)]
budget=10
allowed=[row for row in runs if row[2]<=budget]
best=min(allowed,key=lambda row:row[1])
print('selected under budget',best[0])
values=[row[2] for row in runs]
labels=[row[0] for row in runs]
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
ax.set_ylabel('Time-budget units')
ax.set_title('14.4.3 Audit an automated selection result')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.4.3.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
