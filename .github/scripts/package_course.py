"""Build the course ZIP from tracked files, preserving the manifest's byte hashes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[2]


def archive_bytes(raw, expected, mixed):
    if hashlib.sha256(raw).hexdigest() == expected:
        return raw
    # Git normalizes text on import. Reconstruct only a representation that
    # matches the recorded SHA-256, including the few mixed-ending originals.
    lf = raw.replace(b"\r\n", b"\n")
    for candidate in (lf, lf.replace(b"\n", b"\r\n")):
        if hashlib.sha256(candidate).hexdigest() == expected:
            return candidate
    if mixed:
        # Store only the less frequent ending and its one-based line numbers.
        lines = lf.split(b"\n")
        if "crlf" in mixed:
            crlf_lines = mixed["crlf"]
        else:
            crlf_lines = set(range(1, len(lines))).difference(mixed["lf"])
        for number in crlf_lines:
            lines[number - 1] += b"\r"
        candidate = b"\n".join(lines)
        if hashlib.sha256(candidate).hexdigest() == expected:
            return candidate
    raise ValueError("content differs from the course manifest")


def build(destination, tag):
    if tag:
        if not re.fullmatch(r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", tag):
            raise ValueError("expected a vMAJOR.MINOR.PATCH tag")
        headings = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()
        if f"## {tag[1:]}" != next((line for line in headings if line.startswith("## ")), None):
            raise ValueError("tag must match the current CHANGELOG.md version")

    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")[:-1]
    hashes = json.loads((ROOT / "course-manifest.json").read_bytes())["sha256"]
    missing = hashes.keys() - set(files)
    if missing:
        raise ValueError(f"untracked manifest entries: {sorted(missing)}")
    mixed = json.loads(Path(__file__).with_name("archive-newlines.json").read_bytes())
    # Replace the output only after all entries have been verified and written.
    with TemporaryDirectory(dir=destination.parent) as temp:
        archive = Path(temp) / "course.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as bundle:
            for name in files:
                path = ROOT / name
                if path.is_symlink():
                    raise ValueError(f"{name}: expected a regular course file")
                data = path.read_bytes()
                if name in hashes:
                    try:
                        data = archive_bytes(data, hashes[name], mixed.get(name))
                    except ValueError as error:
                        raise ValueError(f"{name}: {error}") from error
                bundle.writestr("machine-learning-course/" + name, data)
        archive.replace(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--tag", help="Require a version tag matching the changelog")
    args = parser.parse_args()
    build(args.destination.resolve(), args.tag)
