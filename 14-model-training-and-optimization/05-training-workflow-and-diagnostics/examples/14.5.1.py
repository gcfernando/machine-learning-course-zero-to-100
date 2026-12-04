weight=1.;epsilon=1e-5
objective=lambda w:(w-3)**2
analytic=2*(weight-3)
numeric=(objective(weight+epsilon)-objective(weight-epsilon))/(2*epsilon)
print('gradient agreement',abs(analytic-numeric)<1e-8)
values=[abs(analytic),abs(numeric)]
labels=['Analytic gradient magnitude','Numerical gradient magnitude']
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
ax.set_ylabel('Absolute objective gradient')
ax.set_title('14.5.1 Check a gradient and its update before tuning')
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/14.5.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
