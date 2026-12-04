import json
from pathlib import Path
import random
import subprocess
import tempfile

def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), "-c", "user.name=Course", "-c", "user.email=course@example.invalid", *args], text=True, stderr=subprocess.DEVNULL).strip()

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    git(root, "init", "-b", "main")
    (root/"config.json").write_text(json.dumps({"seed":7,"multiplier":2}), encoding="utf-8")
    (root/"requirements.txt").write_text("numpy==2.2.3\n", encoding="utf-8")
    git(root, "add", ".")
    git(root, "commit", "-m", "Record inputs")
    git(root, "switch", "-c", "improve-check")
    (root/"review.txt").write_text("Expected doubled input 3 is 6.\n", encoding="utf-8")
    git(root, "add", ".")
    git(root, "commit", "-m", "Add checked expectation")
    print("changed files", git(root, "diff", "--name-only", "main...improve-check"))
    git(root, "switch", "main")
    git(root, "merge", "--no-ff", "improve-check", "-m", "Integrate reviewed check")
    print("review file present", (root/"review.txt").is_file())
    config=json.loads((root/"config.json").read_text())
    first=random.Random(config["seed"]).randint(1,10)
    second=random.Random(config["seed"]).randint(1,10)
    print("seed repeats", first==second)
