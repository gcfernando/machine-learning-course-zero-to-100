import numpy as np
error=np.array([1.,3.])
delta=1.
huber=np.where(abs(error)<=delta,.5*error**2,delta*(abs(error)-.5*delta))
values=[float(np.mean(error**2)),float(np.mean(abs(error))),float(np.mean(huber))]
labels=['MSE','MAE','Huber delta 1']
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
ax.set_ylabel('Loss under declared convention')
ax.set_title('14.1.1 Compare regression losses on the same residuals')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.1.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
