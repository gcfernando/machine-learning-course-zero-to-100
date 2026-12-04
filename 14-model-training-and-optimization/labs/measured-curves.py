from pathlib import Path
import hashlib
import json
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    rng=np.random.default_rng(23)
    x=rng.uniform(-1,1,(40,1))
    y=2+x[:,0]**2+rng.normal(0,.15,40)
    development=rng.uniform(-1,1,(30,1))
    answers=2+development[:,0]**2+rng.normal(0,.15,30)
    sizes=[5,10,20,40]
    degrees=[1,2,6]
    records=[]
    for degree in degrees:
        for size in sizes:
            model=make_pipeline(PolynomialFeatures(degree=degree,include_bias=False),StandardScaler(),Ridge(alpha=.01))
            model.fit(x[:size],y[:size])
            records.append(dict(degree=degree,training_n=size,training_mse=float(mean_squared_error(y[:size],model.predict(x[:size]))),development_mse=float(mean_squared_error(answers,model.predict(development)))))
    assert len(records)==12 and all(np.isfinite(row["development_mse"]) for row in records)
    folder=Path(__file__).parent
    report=dict(seed=23,training_n=40,development_n=30,alpha=.01,selection_metric="development MSE",final_test="reserved outside this lab",source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),records=records)
    (folder/"measured-curves.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), layout="constrained")
    styles = [("o", "#176d88", "-"), ("s", "#a94e12", "--"), ("^", "#744e93", "-.")]
    for degree, (marker, color, line) in zip(degrees, styles):
        rows = [r for r in records if r["degree"] == degree]
        axes[0].plot(sizes, [r["development_mse"] for r in rows], marker=marker,
                     color=color, linestyle=line, linewidth=2.4, markersize=7, label=f"Degree {degree}")
    axes[0].set(xlabel="Number of training examples", ylabel="Development MSE (squared units)",
                xticks=sizes, title="Learning curves")
    last = [r for r in records if r["training_n"] == 40]
    axes[1].plot(degrees, [r["training_mse"] for r in last], marker="o", color="#176d88",
                 linewidth=2.4, markersize=7, label="Training")
    axes[1].plot(degrees, [r["development_mse"] for r in last], marker="s", color="#a94e12",
                 linestyle="--", linewidth=2.4, markersize=7, label="Development")
    axes[1].set(xlabel="Polynomial degree", ylabel="MSE (squared units)", xticks=degrees,
                title="Validation at 40 training examples")
    for ax in axes:
        ax.legend(frameon=False)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#d7e2eb")
        ax.title.set_fontweight("bold")
    fig.savefig(folder/"measured-curves.png", dpi=180)
    plt.close(fig)
    print("PASS 12 measured candidate/size fits; preprocessing fitted on each training subset")
    print("full-size development errors",[(r["degree"],round(r["development_mse"],4)) for r in last])
if __name__=="__main__":
    main()
