import numpy as np
gradient=np.array([3.,4.])
norm=float(np.linalg.norm(gradient))
clipped=gradient*min(1.,2./norm)
values=[norm,float(np.linalg.norm(clipped))]
labels=['Original gradient norm','Clipped norm at limit 2']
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
ax.set_ylabel('Euclidean gradient norm')
ax.set_title('14.2.4 Check finite values and clip a gradient deliberately')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.2.4.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
