import json
from tempfile import TemporaryDirectory
from pathlib import Path
weight,rate,gradient = 1.,.1,2.5
first = weight-rate*gradient
with TemporaryDirectory() as folder:
    path = Path(folder)/"checkpoint.json"
    path.write_text(json.dumps({"schema":"sim-v1","step":1,"weight":first,"ranks":[0,1]}))
    saved = json.loads(path.read_text())
    assert saved["schema"]=="sim-v1" and saved["ranks"]==[0,1]
    resumed = saved["weight"]-rate*gradient
continuous = weight-2*rate*gradient
print(resumed,continuous)
assert abs(resumed-continuous)<1e-12
