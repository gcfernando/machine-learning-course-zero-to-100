from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error
x = np.arange(8, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 3
x_development = np.array([[0.5], [2.5], [4.5], [6.5]])
y_development = 2 * x_development[:, 0] + 3
model = make_pipeline(PolynomialFeatures(degree=2, include_bias=False), LinearRegression())
model.fit(x, y)
prediction = model.predict(x_development)
print('development predictions', np.round(prediction, 4).tolist())
print('mean_absolute_error', round(mean_absolute_error(y_development, prediction), 4))
query = np.array([[3.5]])
print(f'fresh input {query[0, 0]:g}',  np.round(model.predict(query), 4).tolist())
fig, ax = plt.subplots(figsize=(6, 3), layout='constrained')
ax.scatter(x[:, 0], y, marker='o', label='Training observations', facecolors='none', edgecolors='black')
ax.scatter(x_development[:, 0], prediction, marker='x', color='#236b72', label='Frozen model predictions')
ax.set(xlabel='Known input x (declared units)', ylabel='Response (count units)', title='10.2.2 Expand a polynomial feature inside the pipeline')
ax.legend(fontsize=8)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1] / 'figures/10.2.2.png', dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
