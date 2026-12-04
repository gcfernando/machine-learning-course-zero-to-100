import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure

true_rating=np.array([5,5])
prediction=np.array([4,1])
distance=np.abs(true_rating-prediction)
multilabel=np.array([[1,0,1],[0,1,1]])
multioutput=np.array([[8.,18.],[10.,20.]])
sequence=np.array([[1,2,3]])
print("rating distances",distance.tolist())
print("multilabel shape",multilabel.shape)
print("multioutput shape",multioutput.shape)
print("sequence shape",sequence.shape)
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(["Predicted 4","Predicted 1"],distance,color="#42777c")
ax.set(ylabel="Ordered rating steps from true 5",title="Equal class errors can have different distances")
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/10.8.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
