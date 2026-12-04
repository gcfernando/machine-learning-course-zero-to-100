from pathlib import Path
import hashlib
import json
import numpy as np
import statsmodels.api as sm
from sklearn.metrics import mean_absolute_error
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    rng=np.random.default_rng(17)
    # Independent daily count units have known x before the observation day.
    train_x=rng.uniform(0,2,100)
    train_mean=np.exp(.3+.8*train_x)
    train_y=rng.negative_binomial(2,2/(2+train_mean))
    development_x=rng.uniform(0,2,40)
    development_mean=np.exp(.3+.8*development_x)
    development_y=rng.negative_binomial(2,2/(2+development_mean))
    design=sm.add_constant(train_x)
    check_design=sm.add_constant(development_x)
    candidates={
        "Poisson":sm.GLM(train_y,design,family=sm.families.Poisson()).fit(),
        "NB alpha 0.5":sm.GLM(train_y,design,family=sm.families.NegativeBinomial(alpha=.5)).fit()
    }
    predictions={"Training-mean baseline":np.repeat(train_y.mean(),40)}
    for name,model in candidates.items():
        predictions[name]=model.predict(check_design)
        assert np.all(np.isfinite(predictions[name])) and np.all(predictions[name]>0)
    report=dict(seed=17,training_rows=100,development_rows=40,observation="independent daily count",prediction_feature="x known before day",negative_binomial_alpha=.5,training_only_fits=True,development_target_mean=float(development_y.mean()),models={})
    for name,predicted in predictions.items():
        report["models"][name]=dict(development_mae=float(mean_absolute_error(development_y,predicted)),predicted_mean=float(predicted.mean()),mean_residual=float((development_y-predicted).mean()))
    bootstrap=np.random.default_rng(271)
    indices=bootstrap.integers(0,40,size=(1000,40))
    baseline_errors=np.abs(development_y-predictions["Training-mean baseline"])
    for name,predicted in predictions.items():
        differences=np.abs(development_y-predicted)-baseline_errors
        interval=np.quantile(differences[indices].mean(axis=1),[.025,.975])
        report["models"][name]["paired_mae_difference_vs_baseline"]=float(differences.mean())
        report["models"][name]["paired_iid_bootstrap95_difference"]=interval.tolist()
    poisson=candidates["Poisson"]
    pearson=float(np.sum((train_y-poisson.fittedvalues)**2/poisson.fittedvalues)/(100-2))
    report["poisson_training_pearson_dispersion"]=pearson
    folder=Path(__file__).parent
    report["source_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (folder/"count-diagnostics.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.7), layout="constrained")
    order = np.argsort(development_x)
    axes[0].scatter(development_x, development_y, marker="o", s=38, facecolors="none",
                    edgecolors="#465a70", linewidths=1.2, label="Observed")
    styles = [("#7a5369", ":"), ("#bc5700", "--"), ("#096e89", "-")]
    for (name, predicted), (color, line) in zip(predictions.items(), styles):
        axes[0].plot(development_x[order], predicted[order], color=color, linestyle=line,
                     linewidth=2.6, label=name)
    axes[0].set(xlabel="Known input x", ylabel="Events per day", title="Observed and predicted counts")
    axes[0].legend(loc="upper left", fontsize=9, frameon=False)
    mean = predictions["NB alpha 0.5"]
    axes[1].scatter(mean, development_y-mean, marker="D", s=34, color="#176d88",
                    edgecolors="white", linewidths=.6)
    axes[1].axhline(0, color="#82420b", linestyle="--", linewidth=1.5)
    axes[1].set(xlabel="Predicted mean (events/day)", ylabel="Observed minus predicted (events/day)",
                title="Negative-binomial residuals")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#d7e2eb")
        ax.title.set_fontweight("bold")
    fig.savefig(folder/"count-diagnostics.png", dpi=180)
    plt.close(fig)
    print("Poisson training Pearson dispersion",round(pearson,3))
    for name,entry in report["models"].items():print(name,"development MAE",round(entry["development_mae"],3))
    print("PASS baseline and two prespecified count models share development rows")
if __name__=="__main__":
    main()
