import json
import platform
import sys
from pathlib import Path

record = {
    "python": platform.python_version(),
    "script_name": Path(sys.argv[0]).name,
    "input": [2, 4, 6],
    "total": sum([2, 4, 6]),
}
print(record["input"], record["total"])
print("interpreter identified", bool(sys.executable))
print("environment recorded", bool(record["python"]))
print(json.loads(json.dumps(record))["total"])
