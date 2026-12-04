"""Reproduce the Chapter 01 calculations on a four-call teaching slice."""
import csv
import hashlib
import json
from pathlib import Path
import platform
import sqlite3
from timeit import repeat

import numpy as np
import pandas as pd

from contract import ROOT
from orientation import inputs, read_calls
from portable_approval import TRUSTED_SHA256
from service import predict, trusted_load


def main():
    rows = read_calls()[:4]
    # The first four source rows are valid original calls, before any appended replays.
    targets = [int(row["subscribed_within_7d"]) for row in rows]
    print("1   records, targets:", len(rows), targets)

    total = 0
    trace = []
    for outcome in targets:
        total += outcome
        trace.append(total)
    print("1.1 running positives:", trace)
    print("1.1.1 raw and typed:", repr(rows[2]["prior_contacts"]), inputs(rows[2])["prior_contacts"])

    values = np.array(targets, dtype=np.int64)
    assert sum(targets) == values.sum() == 2
    for name, operation in [("Python", lambda: sum(targets)), ("NumPy", values.sum)]:
        timings = repeat(operation, number=1000, repeat=3)
        print("1.1.2", name, "best seconds per 1000 sums:", min(timings))

    try:
        int(rows[0]["prior_contacts"])
    except ValueError:
        print("1.1.3 blank count recovered as:", inputs(rows[0])["prior_contacts"])

    print("1.2 observed share:", values.mean())
    channels = [r["channel"] for r in rows]
    indicators = np.array([[int(name == "email"), int(name == "phone")] for name in channels])
    print("1.2.1 shape, third row:", indicators.shape, indicators[2].tolist())
    frame = pd.DataFrame(rows)
    print("1.2.2 selected IDs:", frame.loc[frame["channel"] == "email", "call_id"].tolist())
    print("1.2.3 points (prior count, outcome):",
          [(int(r["prior_contacts"]), int(r["subscribed_within_7d"])) for r in rows if r["channel"] == "email"])

    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    print("1.2.4 learned categories and median:", model["categories"], model["median"])
    trial = indicators.copy()
    trial[2, 0] = 0
    print("1.2.5 original and trial:", indicators[2].tolist(), trial[2].tolist())

    message = json.dumps(inputs(rows[0]))
    restored = json.loads(message)
    assert restored == inputs(rows[0])
    print("1.3 restored message:", restored)
    print("1.3.1 runtime:", platform.python_version(), "working folder:", Path.cwd())
    print("1.3.2 raw file SHA-256:", hashlib.sha256((ROOT / "data/raw.csv").read_bytes()).hexdigest())

    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE calls (channel TEXT, outcome INTEGER)")
        db.executemany("INSERT INTO calls VALUES (?, ?)", zip(channels, targets))
        grouped = db.execute("SELECT channel, COUNT(*), SUM(outcome) FROM calls GROUP BY channel ORDER BY channel")
        print("1.3.3 channel, events and positives:", grouped.fetchall())

    matrix = np.zeros((96, 3), dtype=np.float64)
    print("1.3.4 dense training input bytes:", matrix.nbytes)
    with (ROOT / "data/raw.csv").open(newline="", encoding="utf-8") as source:
        first_message = json.loads(json.dumps(inputs(next(csv.DictReader(source)))))
    print("1.3.5 score after CSV-to-JSON exchange:", predict(model, first_message)["probability_subscribed"])


if __name__ == "__main__":
    main()

