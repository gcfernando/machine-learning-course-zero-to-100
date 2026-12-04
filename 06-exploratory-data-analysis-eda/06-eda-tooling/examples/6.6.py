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
profile={"rows":len(data),"unique_orders":int(data.order_id.nunique()),"missing_distance":int(data.distance_km.isna().sum()),"negative_items":int((data["items"]<0).sum())}
assert profile=={"rows":12,"unique_orders":12,"missing_distance":1,"negative_items":0}
print(profile)
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(key,value) in enumerate(profile.items()):ax.text(.03,.85-i*.22,key+" = "+str(value),fontsize=12)
ax.set_title("Checks answer declared questions")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.6.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
