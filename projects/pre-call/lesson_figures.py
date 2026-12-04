"""Rebuild the orientation visuals from the shared CSV and its cleaning rules."""
from collections import Counter
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import seaborn as sns

from contract import ROOT, clean
from portable_approval import TRUSTED_SHA256
from service import SCHEMA, predict, trusted_load

DEST = ROOT.parents[1] / "assets/figures/pre-call"
INK = "#143442"
BLUE = "#24658a"
TEAL = "#10786a"
AMBER = "#a45119"


def records():
    with (ROOT / "data/raw.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def save(fig, name):
    fig.savefig(DEST / name, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def audit_chart(rows):
    _, audit, _ = clean(rows)
    counts = Counter(entry["status"] for entry in audit)
    labels = ["Accepted", "Exact replay", "Quarantined"]
    values = [counts[key] for key in ("accepted", "duplicate", "quarantine")]
    fig, ax = plt.subplots(figsize=(7.1, 2.8), layout="constrained")
    bars = ax.barh(labels, values, color=[TEAL, BLUE, AMBER], height=.57)
    for bar, hatch in zip(bars, ["", "//", "xx"]):
        bar.set_hatch(hatch)
    ax.bar_label(bars, padding=5, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.14)
    ax.set_xlabel("Source records (count)")
    ax.set_title(f"Where did the {len(rows)} raw records go?", loc="left")
    sns.despine(ax=ax, left=True)
    save(fig, "intake.png")


def outcome_chart(rows):
    # Retain both calls for the same synthetic customer.
    pair = [r for r in rows if r["customer_id"] == "customer-0-01"]
    if len(pair) != 2:
        raise ValueError("The teaching slice must contain exactly two calls")
    fig, ax = plt.subplots(figsize=(7.1, 2.4), layout="constrained")
    for row, y, marker, color in zip(pair, [1, 0], ["s", "o"], [BLUE, TEAL]):
        ax.scatter(int(row["prior_contacts"]), y, marker=marker, s=145, color=color)
        outcome = "Subscribed" if row["subscribed_within_7d"] == "1" else "No subscription"
        ax.annotate(outcome, (int(row["prior_contacts"]), y), xytext=(12, 0),
                    textcoords="offset points", va="center", color=INK)
    ax.set(yticks=[1, 0], yticklabels=[r["call_id"] for r in pair],
           ylim=(-.55, 1.55), xlim=(-.05, 2.5), xticks=[0, 1, 2],
           xlabel="Prior contacts recorded before each email (count)")
    ax.set_title("Two calls with the same inputs had different outcomes", loc="left")
    sns.despine(ax=ax, left=True)
    save(fig, "two-calls.png")


def probability_chart():
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    counts = list(range(4))
    percentages = []
    for count in counts:
        result = predict(model, dict(schema=SCHEMA, prior_contacts=count, channel="phone"))
        percentages.append(100 * result["probability_subscribed"])
    fig, ax = plt.subplots(figsize=(7.1, 3.2), layout="constrained")
    ax.scatter(counts, percentages, color=BLUE, marker="o", s=85, label="Frozen model probe")
    ax.axhline(32, color=AMBER, linestyle="--", label="Reading exercise: 32%")
    for x, y in zip(counts, percentages):
        offset = 10 if y >= 32 else -16
        ax.annotate(f"{y:.2f}%", (x, y), xytext=(0, offset), textcoords="offset points", ha="center")
    ax.set(xlim=(-.35, 3.35), ylim=(0, 44), xticks=counts, xlabel="Prior contacts (count)",
           ylabel="Estimated subscription chance (%)")
    ax.set_title("Read the saved model at four phone-contact counts", loc="left")
    ax.legend(loc="lower left", frameon=False)
    sns.despine(ax=ax)
    save(fig, "phone-probes.png")


def loss_chart(rows):
    outcomes = [int(row["subscribed_within_7d"]) for row in rows[:4]]

    def loss(q):
        return sum((q - y) ** 2 for y in outcomes) / len(outcomes)

    chances = [i / 100 for i in range(101)]
    fig, ax = plt.subplots(figsize=(7.1, 3.6), layout="constrained")
    ax.plot(chances, [loss(q) for q in chances], color=BLUE, label="Four-call mean error")
    for q, label, marker, offset in [(.25, "Start", "s", (0, 11)),
                                      (.375, "One update", "^", (0, -20)),
                                      (.5, "Minimum", "o", (42, 10))]:
        ax.scatter(q, loss(q), color=TEAL, marker=marker, s=70, zorder=3)
        ax.annotate(label, (q, loss(q)), xytext=offset, textcoords="offset points", ha="center")
    ax.set(xlabel="Constant subscription probability (0 to 1)", ylabel="Mean squared error",
           xlim=(0, 1), ylim=(0, .56))
    ax.set_title("For these four calls, a constant guess of 0.5 minimizes error", loc="left")
    sns.despine(ax=ax)
    save(fig, "four-call-loss.png")


def flow_chart():
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.set(xlim=(0, 9), ylim=(0, 4))
    ax.axis("off")
    boxes = [(1.55, 2.85, "1   Browser", "Count and channel"),
             (4.5, 2.85, "2   Request", "POST /predict"),
             (7.45, 2.85, "3   Validation", "Check fields and units"),
             (7.45, 1.05, "4   Preprocessing", "Use fitted values"),
             (4.5, 1.05, "5   Prediction", "Score and apply policy"),
             (1.55, 1.05, "6   Response", "Display % and action")]
    for x, y, label, detail in boxes:
        rect = FancyBboxPatch((x-1.25, y-.5), 2.5, 1, boxstyle="round,pad=.07",
                              facecolor="#e8f4f1", edgecolor=TEAL, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x, y+.14, label, ha="center", va="center", weight="bold", color=INK)
        ax.text(x, y-.2, detail, ha="center", va="center", fontsize=9, color=INK)
    for x1,y1,x2,y2 in [(2.88,2.85,3.15,2.85),(5.83,2.85,6.1,2.85),(7.45,2.24,7.45,1.66),
                          (6.1,1.05,5.83,1.05),(3.15,1.05,2.88,1.05)]:
        ax.annotate("", (x2,y2), (x1,y1), arrowprops={"arrowstyle":"->","color":BLUE,"lw":1.8})
    ax.set_title("Follow a single estimate through the local app", loc="left", color=INK)
    save(fig, "request-flow.png")


if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")
    data = records()
    audit_chart(data)
    outcome_chart(data)
    probability_chart()
    loss_chart(data)
    flow_chart()

