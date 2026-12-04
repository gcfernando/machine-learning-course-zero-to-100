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
roles={"items":"discrete count","distance_km":"continuous measurement","channel":"nominal category","late":"binary outcome"}
print(roles)
print("rows",len(data),"unique order IDs",data.order_id.nunique())
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(field,role) in enumerate(roles.items()):ax.text(.02,.85-i*.22,field+"  ->  "+role,fontsize=12)
ax.set_title("One row is one submitted order")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.2.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
