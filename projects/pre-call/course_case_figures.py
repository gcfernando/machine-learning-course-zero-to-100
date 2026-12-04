"""Reproduce the candidate comparison and observed input counts on the training cohort."""

from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from contract import clean
from course_cases import run
from lesson_figures import BLUE, INK, TEAL, DEST, save
from orientation import read_calls


def candidate_chart():
    scores = run(["candidates"])["candidates"]["brier"]
    names = {
        "logistic": "Logistic regression",
        "tree": "Shallow tree",
        "gaussian_nb": "Gaussian naive Bayes",
        "neighbors": "Seven nearest neighbors",
        "forest": "Random forest",
        "bagging": "Bagged trees",
        "boosting": "AdaBoost",
        "soft_vote": "Soft vote",
        "neural": "Small neural network",
    }
    rows = sorted(scores.items(), key=lambda row: row[1])
    fig, ax = plt.subplots(figsize=(8, 4.7), layout="constrained")
    for pos, (key, value) in enumerate(rows):
        ax.scatter(
            value,
            pos,
            color=TEAL if key == "logistic" else BLUE,
            marker="D" if key == "logistic" else "o",
            s=65,
        )
        ax.annotate(
            f"{value:.4f}",
            (value, pos),
            xytext=(8, 0),
            textcoords="offset points",
            va="center",
            color=INK,
        )
    ax.set(
        yticks=range(len(rows)),
        yticklabels=[names[key] for key, _ in rows],
        xlabel="Mean squared probability error (Brier score, smaller is better)",
        xlim=(0.202, 0.238),
        title="How did nine rules score on held-out training customers?",
    )
    ax.invert_yaxis()
    sns.despine(ax=ax, left=True)
    save(fig, "candidate-errors.png")


def observation_chart():
    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]
    counts = Counter((r["channel"], r["prior_contacts"]) for r in train)
    columns = [None, 0, 1, 2, 3, 4, 5]
    channels = ["email", "phone"]
    matrix = [[counts[channel, count] for count in columns] for channel in channels]
    fig, ax = plt.subplots(figsize=(8, 2.8), layout="constrained")
    sns.heatmap(
        matrix,
        annot=True,
        fmt="d",
        cmap="Blues",
        cbar=False,
        linewidths=1.5,
        xticklabels=["Blank", "0", "1", "2", "3", "4", "5"],
        yticklabels=["Email", "Phone"],
        ax=ax,
    )
    ax.set(
        xlabel="Prior contacts (count, or blank)",
        ylabel="Planned channel",
        title="Which input pairs occurred in the first 96 synthetic calls?",
    )
    ax.tick_params(axis="y", rotation=0)
    save(fig, "observed-inputs.png")


if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")
    candidate_chart()
    observation_chart()
