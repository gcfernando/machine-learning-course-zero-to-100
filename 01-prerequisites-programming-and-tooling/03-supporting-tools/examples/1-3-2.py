from pathlib import Path
import subprocess
import tempfile
with tempfile.TemporaryDirectory() as work:
    def git(*args):
        return subprocess.check_output(["git", "-C", work, *args], text=True)
    git("init", "--quiet")
    path = Path(work) / "count.txt"
    path.write_text("2 parcels", encoding="utf-8")
    git("add", "count.txt")
    git("-c", "user.name=Course Demo", "-c", "user.email=demo@example.invalid", "commit", "--quiet", "-m", "Save parcel count")
    path.write_text("3 parcels", encoding="utf-8")
    (Path(work) / "notes.txt").write_text("Check the source", encoding="utf-8")
    print(git("status", "--short"), end="")
