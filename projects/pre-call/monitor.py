"""Replay frozen HTTP predictions and reconcile only outcomes available at a cutoff."""
import json
from datetime import datetime, timedelta
from threading import Thread

from check_service import request
from service import ROOT, SCHEMA, create_server, trusted_load


def snapshot(ledger, rows, cutoff):
    visible = [r for r in rows if datetime.fromisoformat(r["prediction_time_utc"]) <= cutoff]
    labelled = [r for r in visible if datetime.fromisoformat(r["label_available_at_utc"]) <= cutoff]
    squared_errors = [(ledger[r["call_id"]]["probability_subscribed"] - r["subscribed_within_7d"])**2 for r in labelled]
    return dict(as_of=cutoff.date().isoformat(), predicted=len(visible), labelled=len(labelled),
                pending=len(visible)-len(labelled), brier=sum(squared_errors)/len(labelled) if labelled else None)


def main():
    digest = (ROOT / "evidence/approved-digest.txt").read_text().strip()
    model = trusted_load(ROOT / "evidence/approved-model.json", digest)
    rows = [r for r in json.loads((ROOT / "data/clean.json").read_text()) if r["customer_id"].startswith("customer-3-")]
    ledger = {}
    with create_server(model) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            for row in rows + rows[:3]:
                payload = dict(schema=SCHEMA, prior_contacts=row["prior_contacts"], channel=row["channel"])
                status, result, _ = request(f"http://127.0.0.1:{server.server_port}/predict", payload)
                assert status == 200 and result["version"] == model["version"]
                previous = ledger.setdefault(row["call_id"], result)
                assert previous == result, "replayed response changed"
        finally:
            server.shutdown()
            thread.join()
    assert len(ledger) == len(rows) == 96
    start = min(datetime.fromisoformat(r["prediction_time_utc"]) for r in rows)
    snapshots = [snapshot(ledger, rows, start + timedelta(days=d)) for d in (0, 16, 26)]
    assert snapshots[0]["labelled"] == 0 and snapshots[0]["brier"] is None
    assert 0 < snapshots[1]["labelled"] < snapshots[1]["predicted"] == 96
    assert snapshots[2]["labelled"] == 96 and snapshots[2]["pending"] == 0
    return dict(model_sha256=digest, total_requests=99, unique_predictions=len(ledger), snapshots=snapshots)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
