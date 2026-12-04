"""Run one shared call-table experiment or print the complete set of teaching results.

Run from the course root: python projects/pre-call/course_cases.py --list
All records are synthetic. Alternative fits use only the earliest training cohort.
"""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from statistics import median

import numpy as np
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import (
    AdaBoostClassifier,
    BaggingClassifier,
    RandomForestClassifier,
    VotingClassifier,
)
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss
from sklearn.model_selection import GroupKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

from contract import ROOT, clean
from orientation import inputs, read_calls
from portable_approval import TRUSTED_SHA256
from service import SCHEMA, predict, trusted_load


def intake(raw, train, model):
    accepted, audit, rejects = clean(raw)
    return dict(
        records=len(raw),
        disposition=dict(Counter(r["status"] for r in audit)),
        quarantined=[r["call_id"] for r in rejects],
        events=len(accepted),
    )


def frequency(raw, train, model):
    y = [r["subscribed_within_7d"] for r in train[:4]]
    return dict(
        outcomes=y, positives=sum(y), opportunities=len(y), share=sum(y) / len(y)
    )


def conditional(raw, train, model):
    cells = Counter((r["channel"], r["subscribed_within_7d"]) for r in train)
    joint = cells["email", 1]
    positives = sum(r["subscribed_within_7d"] for r in train)
    emails = sum(r["channel"] == "email" for r in train)
    return dict(
        email_positive=joint,
        emails=emails,
        positives=positives,
        positive_given_email=round(joint / emails, 4),
        email_given_positive=round(joint / positives, 4),
    )


def identity(raw, train, model):
    pair = train[2:4]
    return dict(
        events=[r["call_id"] for r in pair],
        customers=len({r["customer_id"] for r in pair}),
        same_model_fields=inputs(pair[0]) == inputs(pair[1]),
        observed_outcomes=[r["subscribed_within_7d"] for r in pair],
    )


def timing(raw, train, model):
    r = train[0]
    start = datetime.fromisoformat(r["prediction_time_utc"])
    known = datetime.fromisoformat(r["label_available_at_utc"])
    return dict(
        call=r["call_id"],
        prediction_day=start.date().isoformat(),
        target_window_days=7,
        outcome_available_after_days=(known - start).days,
        permitted_fields=list(inputs(r)),
        excluded_after_call="call_duration_seconds",
    )


def missing(raw, train, model):
    observed = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    m = median(observed)
    return dict(
        training_rows=len(train),
        known_counts=len(observed),
        unknown_counts=len(train) - len(observed),
        observed_median=m,
        stored_replacement=model["median"],
        blank_equals_three=score(model, None, "phone") == score(model, 3, "phone"),
        blank_equals_zero=score(model, None, "phone") == score(model, 0, "phone"),
    )


def scale(raw, train, model):
    values = np.array(
        [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    )
    lo, hi = int(values.min()), int(values.max())
    # This constructed count lies one contact past the observed fitting maximum.
    probe = hi + 1
    return dict(
        train_min=lo,
        train_max=hi,
        probe=probe,
        minmax_probe=(probe - lo) / (hi - lo),
        saved_mean=model["mean"],
        saved_scale=round(model["scale"], 6),
        standardized_one=round((1 - model["mean"]) / model["scale"], 6),
    )


def category(raw, train, model):
    names = model["categories"]
    flags = {s: [int(s == c) for c in names] for s in ["email", "phone", "post"]}
    return dict(
        fitted_order=names,
        vectors=flags,
        unknown_warning=score(model, 3, "post")["unknown_channel"],
    )


def split(raw, train, model):
    accepted, _, _ = clean(raw)
    groups = [
        [r for r in accepted if r["customer_id"].startswith(f"customer-{i}-")]
        for i in range(4)
    ]
    shared = set(r["customer_id"] for r in groups[0]) & set(
        r["customer_id"] for r in groups[1]
    )
    return dict(
        roles=["fit", "calibrate", "choose policy", "test"],
        sizes=[len(g) for g in groups],
        customers_in_first_two_groups=len(shared),
        last_earliest_cohort_label=max(r["label_available_at_utc"] for r in groups[0])[
            :10
        ],
        first_calibration_prediction=min(r["prediction_time_utc"] for r in groups[1])[
            :10
        ],
    )


def score(model, count, channel):
    return predict(model, dict(schema=SCHEMA, prior_contacts=count, channel=channel))


def probability(raw, train, model):
    r = score(model, 1, "email")
    p = r["probability_subscribed"]
    return dict(
        p=round(p, 6),
        percent=round(100 * p, 1),
        cutoff=model["threshold"],
        action=r["contact"],
        error_if_yes=round((p - 1) ** 2, 6),
        error_if_no=round(p**2, 6),
    )


def policy(raw, train, model):
    report = json.loads((ROOT / "evidence/model-report.json").read_text())
    rows = json.loads((ROOT / "evidence/final-predictions.json").read_text())
    return dict(
        final_calls=len(rows),
        marked_for_contact=sum(r["action"] for r in rows),
        chosen_cutoff=model["threshold"],
        model=report["model"],
        baseline=report["baseline"],
    )


def compare(raw, train, model):
    # A matched comparison uses the same held-out calls for both predictors.
    accepted, _, _ = clean(raw)
    final = [r for r in accepted if r["customer_id"].startswith("customer-3-")]
    baseline = sum(r["subscribed_within_7d"] for r in train) / len(train)
    y = [r["subscribed_within_7d"] for r in final]
    probabilities = [predict(model, inputs(r))["probability_subscribed"] for r in final]
    return dict(
        test_calls=len(final),
        test_yes=sum(y),
        train_fraction=round(baseline, 6),
        model_brier=round(brier_score_loss(y, probabilities), 6),
        baseline_brier=round(brier_score_loss(y, [baseline] * len(y)), 6),
    )


def groups(raw, train, model):
    rates = {}
    for channel in model["categories"]:
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        rates[channel] = dict(
            calls=len(rows),
            positives=positives,
            fraction=round(positives / len(rows), 4),
        )
    return rates


def uncertainty(raw, train, model):
    rng = np.random.default_rng(42)
    customers = sorted({r["customer_id"] for r in train})
    # Each synthetic customer contributes exactly two calls.
    means = [
        np.mean([r["subscribed_within_7d"] for r in train if r["customer_id"] == c])
        for c in customers
    ]
    draws = rng.choice(means, (1000, len(customers)), replace=True).mean(axis=1)
    return dict(
        customers=len(customers),
        calls=len(train),
        resamples=len(draws),
        mean=round(float(np.mean(means)), 4),
        percentile_interval=np.quantile(draws, [0.025, 0.975]).round(4).tolist(),
    )


def metadata(raw, train, model):
    r = train[2]
    return dict(
        record=r["call_id"],
        observed_columns=list(raw[2]),
        request=inputs(r),
        typed_feature_count=2,
        evidence_of_media_or_transcript=False,
    )


def schema(raw, train, model):
    valid = inputs(train[2])
    probes = [dict(valid, prior_contacts=-3), dict(valid, subscribed_within_7d=1)]
    messages = []
    for probe in probes:
        try:
            predict(model, probe)
        except ValueError as exc:
            messages.append(str(exc))
        else:
            raise AssertionError("Invalid probe was accepted")
    return dict(
        valid=valid,
        rejected=len(messages),
        reasons=messages,
        version=predict(model, valid)["version"],
    )


def reload(raw, train, model):
    path = ROOT / "evidence/approved-model.json"
    second = trusted_load(path, TRUSTED_SHA256)
    r = inputs(train[2])
    return dict(
        version=model["version"],
        digest_matches=hashlib.sha256(path.read_bytes()).hexdigest() == TRUSTED_SHA256,
        same_result=predict(model, r) == predict(second, r),
        numeric_input_order=["scaled count", *model["categories"]],
    )


def loss(raw, train, model):
    y = np.array([r["subscribed_within_7d"] for r in train[:4]])
    q = 0.25
    slope = float(2 * (q - y).mean())
    updated = q - 0.25 * slope
    return dict(
        initial=q,
        slope=slope,
        next_guess=updated,
        before=float(((q - y) ** 2).mean()),
        after=float(((updated - y) ** 2).mean()),
    )


def representation(raw, train, model):
    x = np.array(
        [[int(r["channel"] == c) for c in model["categories"]] for r in train[:4]]
    )
    return dict(
        indicators=x.tolist(),
        shape=list(x.shape),
        distinct_rows=len(np.unique(x, axis=0)),
        singular_values=np.linalg.svd(x, compute_uv=False).round(5).tolist(),
    )


def labels(raw, train, model):
    # Mask one label per customer for a teaching exercise. Keep the original table intact.
    visible = [r for r in train if r["call_id"].endswith("-0")]
    return dict(
        training_calls=len(train),
        visible_labels=len(visible),
        withheld_labels=len(train) - len(visible),
        visible_positives=sum(r["subscribed_within_7d"] for r in visible),
        all_features_available=len(train),
    )


def timeline(raw, train, model):
    dates = sorted({r["prediction_time_utc"][:10] for r in train})
    daily = Counter(r["prediction_time_utc"][:10] for r in train)
    origin = dates[7]
    observed = [r for r in train if r["label_available_at_utc"][:10] <= origin]
    return dict(
        first_day=dates[0],
        first_day_calls=daily[dates[0]],
        forecast_origin=origin,
        known_outcomes_at_origin=len(observed),
        first_known_outcome=min(r["label_available_at_utc"] for r in train)[:10],
    )


def retrieval(raw, train, model):
    # Look up recorded facts about a call. A key identifies the event even when features coincide.
    index = {r["call_id"]: r for r in train}
    r = index["call-0-01-0"]
    ambiguous = [s["call_id"] for s in train if s["customer_id"] == r["customer_id"]]
    return dict(
        exact_key=r["call_id"],
        actual_channel=r["channel"],
        events_for_customer=ambiguous,
        matches_from_unknown_key=int("constructed-missing-id" in index),
    )


def support(raw, train, model):
    counts = Counter((r["prior_contacts"], r["channel"]) for r in train)
    return dict(
        training_items=len(train),
        observed_pairs=len(counts),
        count1_email=counts[1, "email"],
        count1_phone=counts[1, "phone"],
        observed_actions_field="absent",
        selection_probability_field="absent",
    )


def batch(raw, train, model):
    messages = [inputs(r) for r in train[:4]]
    sequential = [predict(model, m) for m in messages]
    chunks = [messages[:2], messages[2:]]
    combined = [predict(model, m) for chunk in chunks for m in chunk]
    return dict(
        records=len(messages),
        batches=len(chunks),
        same_ordered_outputs=combined == sequential,
        probabilities=[round(s["probability_subscribed"], 6) for s in combined],
    )


def candidates(raw, train, model):
    # This is a within-cohort comparison on new customers, not a future-time performance estimate.
    x = np.array(
        [
            [
                np.nan if r["prior_contacts"] is None else r["prior_contacts"],
                r["channel"],
            ]
            for r in train
        ],
        dtype=object,
    )
    y = np.array([r["subscribed_within_7d"] for r in train])
    g = [r["customer_id"] for r in train]
    prep = ColumnTransformer(
        [
            (
                "count",
                make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
                [0],
            ),
            (
                "channel",
                OneHotEncoder(sparse_output=False, handle_unknown="ignore"),
                [1],
            ),
        ]
    )
    tree = DecisionTreeClassifier(max_depth=2, random_state=42)
    linear = LogisticRegression(random_state=42)
    choices = {
        "logistic": linear,
        "tree": tree,
        "gaussian_nb": GaussianNB(),
        "neighbors": KNeighborsClassifier(7),
        "forest": RandomForestClassifier(n_estimators=30, max_depth=2, random_state=42),
        "bagging": BaggingClassifier(estimator=tree, n_estimators=20, random_state=42),
        "boosting": AdaBoostClassifier(n_estimators=12, random_state=42),
        "soft_vote": VotingClassifier(
            [("linear", linear), ("tree", tree)], voting="soft"
        ),
        "neural": MLPClassifier(
            hidden_layer_sizes=(4,), solver="lbfgs", max_iter=1000, random_state=42
        ),
    }
    results = {}
    folds = list(GroupKFold(3).split(x, y, g))
    for name, estimator in choices.items():
        out = np.empty(len(y))
        for fit, valid in folds:
            pipeline = make_pipeline(clone(prep), clone(estimator)).fit(x[fit], y[fit])
            out[valid] = pipeline.predict_proba(x[valid])[:, 1]
        results[name] = round(float(brier_score_loss(y, out)), 6)
    return dict(
        customers=len(set(g)),
        folds=len(folds),
        held_out_predictions_each=len(y),
        brier=results,
    )


CASES = {
    fn.__name__: fn
    for fn in (
        intake,
        frequency,
        conditional,
        identity,
        timing,
        missing,
        scale,
        category,
        split,
        probability,
        policy,
        compare,
        groups,
        uncertainty,
        metadata,
        schema,
        reload,
        loss,
        representation,
        labels,
        timeline,
        retrieval,
        support,
        batch,
        candidates,
    )
}


def run(names):
    raw = read_calls()
    accepted, _, _ = clean(raw)
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    return {name: CASES[name](raw, train, model) for name in names}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=[*CASES, "all"], default="all")
    parser.add_argument(
        "--list", action="store_true", help="List available experiments"
    )
    args = parser.parse_args()
    if args.list:
        print("\n".join(CASES))
    else:
        print(json.dumps(run(CASES if args.case == "all" else [args.case]), indent=2))
