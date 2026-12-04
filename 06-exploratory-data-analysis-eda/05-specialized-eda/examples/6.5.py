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
from collections import Counter
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
print("word frequencies",dict(sorted(Counter(" ".join(data.note).split()).items())))
lengths=data.note.str.split().str.len()
print("note lengths",sorted(lengths.unique().tolist()))
matrix=data[["items","distance_km"]].dropna()
projected=PCA(n_components=1).fit_transform(StandardScaler().fit_transform(matrix))
print("PCA shape",projected.shape)
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].plot(range(1,13),data["items"],marker="o")
axes[0].set(xlabel="Training day (January 2026)",ylabel="Items",title="Order retained")
axes[1].hist(lengths,bins=[1.5,2.5,3.5],edgecolor="black",color="#42777c")
axes[1].set(xlabel="Words per note",ylabel="Notes",title="Text length")
axes[2].imshow(np.array([[0,1],[1,0]]),vmin=0,vmax=1,cmap="gray")
axes[2].set(xlabel="Column (pixel)",ylabel="Row (pixel)",title="Declared 2 by 2 image")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.5.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
