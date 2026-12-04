"""Persist fitted HTTP predictions, recover from a stopped worker, and reconcile labels."""
import json
import argparse
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
from threading import Thread

from check_service import request
from monitor import snapshot
from service import ROOT, SCHEMA, create_server, trusted_load
from datetime import datetime, timedelta


def add_prediction(db, identity, payload, result, digest):
    record = (json.dumps(payload, sort_keys=True), json.dumps(result, sort_keys=True), digest)
    with db:
        inserted = db.execute("INSERT OR IGNORE INTO predictions VALUES (?, ?, ?, ?)", (identity, *record))
        if inserted.rowcount:
            return "inserted"
        saved = db.execute("SELECT payload, result, digest FROM predictions WHERE id=?", (identity,)).fetchone()
        if saved != record:
            raise ValueError(f"Conflicting replay for {identity}")
        return "replayed"


def simulate_crash(path):
    # This subprocess owns a temporary database. Leave one transaction uncommitted.
    db = sqlite3.connect(path)
    db.execute("INSERT INTO predictions VALUES ('interrupted', '{}', '{}', 'uncommitted')")
    os._exit(17)


def main():
    digest = (ROOT / "evidence/approved-digest.txt").read_text().strip()
    model = trusted_load(ROOT / "evidence/approved-model.json", digest)
    rows = [r for r in json.loads((ROOT / "data/clean.json").read_text())
            if r["customer_id"].startswith("customer-3-")]
    counts = {"inserted": 0, "replayed": 0}
    with tempfile.TemporaryDirectory() as work, create_server(model) as server:
        path = Path(work) / "decisions.sqlite"
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            db = sqlite3.connect(path)
            try:
                db.execute("CREATE TABLE predictions (id TEXT PRIMARY KEY, payload TEXT NOT NULL, result TEXT NOT NULL, digest TEXT NOT NULL)")
                for i, row in enumerate(rows + rows[:3]):
                    payload = dict(schema=SCHEMA, prior_contacts=row["prior_contacts"], channel=row["channel"])
                    status, result, _ = request(f"http://127.0.0.1:{server.server_port}/predict", payload)
                    assert status == 200 and result["version"] == model["version"]
                    counts[add_prediction(db, row["call_id"], payload, result, digest)] += 1
                    if i == 2:
                        db.close()
                        killed = subprocess.run([sys.executable, __file__, "--crash", str(path)])
                        assert killed.returncode == 17
                        db = sqlite3.connect(path)
                        assert db.execute("SELECT COUNT(*) FROM predictions").fetchone()[0] == 3
                        assert db.execute("SELECT COUNT(*) FROM predictions WHERE id='interrupted'").fetchone()[0] == 0
                try:
                    add_prediction(db, row["call_id"], dict(payload, channel="changed"), result, digest)
                except ValueError as exc:
                    assert "Conflicting replay" in str(exc)
                else:
                    raise AssertionError("A changed request reused an existing ID")
                stored = {identity: json.loads(value) for identity,value in db.execute("SELECT id,result FROM predictions")}
            finally:
                db.close()
        finally:
            server.shutdown()
            thread.join()
    assert counts == {"inserted": 96, "replayed": 3}
    start = min(datetime.fromisoformat(r["prediction_time_utc"]) for r in rows)
    snapshots = [snapshot(stored, rows, start + timedelta(days=d)) for d in (0,16,26)]
    assert [s["labelled"] for s in snapshots] == [0,35,96]
    return {"model_sha256":digest,"writes":counts,"committed_rows_recovered":3,
            "uncommitted_rows_recovered":0,"conflicting_request_rejected":True,"snapshots":snapshots}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--crash", metavar="TEMP_DATABASE", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.crash is not None:
        simulate_crash(args.crash)
    else:
        print(json.dumps(main(), indent=2))
