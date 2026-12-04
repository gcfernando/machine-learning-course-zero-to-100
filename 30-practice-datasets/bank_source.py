"""Audit an optional official UCI download. The default course exercises run offline."""
import argparse
import csv
import hashlib
from io import BytesIO, StringIO
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

SOURCE = "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip"


def audit(payload):
    with ZipFile(BytesIO(payload)) as outer, ZipFile(BytesIO(outer.read("bank.zip"))) as original:
        data = original.read("bank-full.csv")
    reader = csv.DictReader(StringIO(data.decode("utf-8")), delimiter=";")
    fields = reader.fieldnames
    assert fields and {"balance","duration","y"} <= set(fields)
    count = positives = unknown = 0
    for row in reader:
        assert None not in row and None not in row.values() and row["y"] in {"yes","no"}
        count += 1
        positives += row["y"] == "yes"
        unknown += row["contact"] == "unknown"
    return dict(source=SOURCE,member="bank.zip/bank-full.csv",rows=count,columns=fields,
                positives=positives,unknown_contact=unknown,outer_sha256=hashlib.sha256(payload).hexdigest(),
                csv_sha256=hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--archive", type=Path, help="Local copy of the official outer ZIP")
    source.add_argument("--download", action="store_true", help="Fetch the public UCI ZIP into memory")
    args = parser.parse_args()
    if args.archive:
        payload = args.archive.read_bytes()
    else:
        with urlopen(SOURCE, timeout=60) as response:
            payload = response.read()
    report = audit(payload)
    print(json.dumps(report,indent=2))
