from pathlib import Path
import json,hashlib
import pandas as pd
ROOT=Path(__file__).resolve().parent
contract=json.loads((ROOT/"data-contract.json").read_text())
tables={name:pd.read_csv(ROOT/f"data/{name}.csv",dtype=str) for name in ["train","development","test"]}
assert [len(tables[k]) for k in ["train","development","test"]]==[12,4,4]
for i,left in enumerate(tables):
    a=tables[left]
    assert a.order_id.is_unique and a.customer_id.is_unique
    for right in list(tables)[i+1:]:
        b=tables[right]
        assert set(a.customer_id).isdisjoint(b.customer_id)
        assert set(a.order_id).isdisjoint(b.order_id)
        assert pd.to_datetime(a.submitted).max()<pd.to_datetime(b.submitted).min()
        assert pd.to_datetime(a.label_available).max()<pd.to_datetime(b.submitted).min()
for name,expected in contract["sha256"].items():
    assert hashlib.sha256((ROOT/"data"/name).read_bytes()).hexdigest()==expected
assert pd.to_datetime(tables["train"].label_available).max()<pd.Timestamp(contract["train_boundary"])
print("PASS counts, identifiers, customer separation, chronology, training label maturity and immutable fixture hashes")
