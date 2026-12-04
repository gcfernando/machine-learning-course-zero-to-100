import hashlib
raw = b"id,items\nA,2\n"
metadata = {"source": "synthetic-v1", "owner": "course", "rows": 1,
            "sha256": hashlib.sha256(raw).hexdigest()}
print(metadata["source"], metadata["rows"])
print(hashlib.sha256(raw).hexdigest() == metadata["sha256"])
print(hashlib.sha256(raw.replace(b"A,2", b"A,3")).hexdigest() == metadata["sha256"])
