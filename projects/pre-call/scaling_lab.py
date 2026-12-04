"""Compare eight feature representations on the same fictional calls.

Run from the course folder with python projects/pre-call/scaling_lab.py.
Use --plot to reproduce the chart printed in the scaling lesson.
"""

import argparse
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    FunctionTransformer,
    MinMaxScaler,
    Normalizer,
    OneHotEncoder,
    PowerTransformer,
    QuantileTransformer,
    RobustScaler,
    StandardScaler,
)

from contract import clean
from orientation import read_calls
from lesson_figures import BLUE, TEAL, AMBER, save

FEATURES = ["prior_contacts", "channel"]
TARGET = "subscribed_within_7d"


def build(method):
    transformations = {
        "raw": "passthrough",
        "minmax": MinMaxScaler(),
        "standard": StandardScaler(),
        "log1p": FunctionTransformer(np.log1p),
        "robust": RobustScaler(),
        "power": PowerTransformer(method="yeo-johnson"),
        "quantile": QuantileTransformer(
            n_quantiles=6, output_distribution="uniform", random_state=42
        ),
        "row_norm": "passthrough",
    }
    numeric = Pipeline(
        [
            ("fill", SimpleImputer(strategy="median")),
            ("transform", transformations[method]),
        ]
    )
    columns = ColumnTransformer(
        [
            ("count", numeric, ["prior_contacts"]),
            (
                "channel",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                ["channel"],
            ),
        ]
    )
    return Pipeline(
        [
            ("columns", columns),
            ("rows", Normalizer() if method == "row_norm" else "passthrough"),
            ("classifier", LogisticRegression(random_state=42)),
        ]
    )


def experiment():
    accepted, _, _ = clean(read_calls())
    calls = pd.DataFrame(accepted)
    fit = calls[calls.customer_id.str.startswith("customer-0-")]
    development = calls[calls.customer_id.str.startswith("customer-1-")]
    assert not set(fit.customer_id).intersection(development.customer_id)
    probes = pd.DataFrame({"prior_contacts": [0, 1, 3, 5, 6], "channel": ["email"] * 5})
    results = {}
    for method in (
        "raw",
        "minmax",
        "standard",
        "log1p",
        "robust",
        "power",
        "quantile",
        "row_norm",
    ):
        pipeline = build(method).fit(fit[FEATURES], fit[TARGET])
        prediction = pipeline.predict_proba(development[FEATURES])[:, 1]
        numeric = pipeline.named_steps["columns"].named_transformers_["count"]
        transformer = numeric.named_steps["transform"]
        coordinates = pipeline[:-1].transform(probes[FEATURES])
        results[method] = {
            "development_brier": round(
                float(brier_score_loss(development[TARGET], prediction)), 6
            ),
            "probe_vectors": np.round(coordinates, 6).tolist(),
        }
        if method == "power":
            results[method]["lambda"] = round(float(transformer.lambdas_[0]), 6)
        if method == "robust":
            results[method]["median_and_iqr"] = [
                float(transformer.center_[0]),
                float(transformer.scale_[0]),
            ]
        if method == "minmax":
            assert np.allclose(coordinates[:, 0], [0, 0.2, 0.6, 1, 1.2])
    return {
        "fit_calls": len(fit),
        "development_calls": len(development),
        "probe_counts": probes.prior_contacts.tolist(),
        "channel": "email",
        "methods": results,
    }


def plot(report):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(7.1, 3.3), layout="constrained")
    x = np.array(report["probe_counts"])
    for method, name, color, marker, linestyle in (
        ("minmax", "Min–max", TEAL, "o", "-"),
        ("quantile", "Uniform quantiles", AMBER, "s", "--"),
        ("standard", "Standard score", BLUE, "^", ":"),
    ):
        y = np.array(report["methods"][method]["probe_vectors"])[:, 0]
        ax.plot(x, y, marker=marker, linestyle=linestyle, color=color, label=name)
    ax.axvline(5, color="#475d67", linewidth=1)
    ax.annotate(
        "Training maximum",
        (5, -0.8),
        xytext=(-6, 0),
        textcoords="offset points",
        ha="right",
    )
    ax.set(
        title="What happens one contact beyond the fitted range?",
        xlabel="Probe input (number of prior contacts)",
        ylabel="Transformed count (unitless)",
        xticks=x,
    )
    ax.legend(loc="upper left", fontsize=9)
    save(fig, "count-transformations.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    report = experiment()
    print(json.dumps(report, indent=2))
    if args.plot:
        plot(report)
