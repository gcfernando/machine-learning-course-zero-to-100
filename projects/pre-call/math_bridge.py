"""Reproduce the Chapter 33 hand calculations on the shared call table."""
from datetime import datetime
import math

from contract import ROOT
from orientation import inputs, read_calls
from portable_approval import TRUSTED_SHA256
from service import SCHEMA, predict, trusted_load


def main():
    rows = read_calls()[:4]
    labels = [int(row["subscribed_within_7d"]) for row in rows]
    print("33   calls, subscriptions:", len(rows), sum(labels))
    running = [sum(labels[:end]) for end in range(1, len(labels) + 1)]
    print("33.1 running subscriptions:", running)
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)

    def phone_probability(count):
        request = dict(schema=SCHEMA, prior_contacts=count, channel="phone")
        return predict(model, request)["probability_subscribed"]

    percent = [100 * phone_probability(i) for i in range(4)]
    print("33.1.st01 percentage-point change, 0 to 3 contacts:", round(percent[3] - percent[0], 2))
    timestamps = [datetime.fromisoformat(r["prediction_time_utc"]) for r in rows]
    days = (timestamps[1] - timestamps[0]).days
    print("33.1.1 time between the first two opportunities, days:", days)
    print("33.1.1.1 positive share:", sum(labels) / len(labels), "opportunities per customer:",
          len(rows) / len({r["customer_id"] for r in rows}))

    print("33.2 function values for counts 0, 1, 2 and 3:", [round(x, 2) for x in percent])
    print("33.2.1 count probes where the score reaches 32%:",
          [i for i, value in enumerate(percent) if value >= 32])
    print("33.3 expanded sum:", " + ".join(str(y) for y in labels), "=", sum(labels))
    print("33.3.1 observed mean:", sum(labels) / len(labels))

    weekdays = [time.weekday() for time in timestamps[:2]]
    angles = [2 * math.pi * day / 7 for day in weekdays]
    print("33.4 weekday indices:", weekdays, "cycle coordinates:",
          [(round(math.cos(a), 4), round(math.sin(a), 4)) for a in angles])
    print("33.4.1 seven-day phase probe:",
          [round(math.sin(2 * math.pi * day / 7), 6) for day in [0, 1.75, 3.5, 5.25, 7]])

    pair = rows[2:4]
    print("33.5 counterexample:", inputs(pair[0]) == inputs(pair[1]), labels[2:])
    assert inputs(pair[0]) == inputs(pair[1])
    assert predict(model, inputs(pair[0])) == predict(model, inputs(pair[1]))
    print("33.5.1 equal input, same frozen artifact: equal response")


if __name__ == "__main__":
    main()

