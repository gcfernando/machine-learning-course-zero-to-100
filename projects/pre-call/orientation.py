"""Small, independent checks on the actual teaching records. Run from any folder."""
from collections import Counter
import csv

from contract import ROOT, clean
from portable_approval import TRUSTED_SHA256
from service import SCHEMA, predict, trusted_load


def read_calls():
    with (ROOT / "data/raw.csv").open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def inputs(row):
    count = row["prior_contacts"]
    return dict(schema=SCHEMA, prior_contacts=None if count in ("", None) else int(count),
                channel=row["channel"])


def main():
    rows = read_calls()
    accepted, audit, rejected = clean(rows)
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    print("0   First request:", inputs(rows[0]))
    print("0.1 First recorded outcome:", rows[0]["subscribed_within_7d"])
    pair = [r for r in accepted if r["customer_id"] == "customer-0-01"]
    print("0.2 Calls and customers:", len(pair), len({r["customer_id"] for r in pair}))
    print("0.3 Inputs available:", list(inputs(rows[2]))[1:])
    print("0.4 Intake:", dict(Counter(entry["status"] for entry in audit)))
    print("0.5 Same inputs:", inputs(pair[0]) == inputs(pair[1]),
          "outcomes:", [r["subscribed_within_7d"] for r in pair])
    print("0.6 One out of two:", 100 * sum(r["subscribed_within_7d"] for r in pair) / len(pair), "%")
    request = inputs(rows[0])
    result = predict(model, request)
    same = result == predict(model, dict(request, prior_contacts=int(model["median"])))
    print("0.7 Blank agrees with fitted median:", same)
    print("Example response:", result)
    print("Quarantined records:", [r["call_id"] for r in rejected])


if __name__ == "__main__":
    main()

