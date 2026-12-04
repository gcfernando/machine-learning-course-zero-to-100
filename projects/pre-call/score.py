"""Score one JSON request from a terminal with the frozen local model."""
import argparse
import json

from service import ROOT, predict, trusted_load


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", required=True, help="Path to a JSON object in pre-call-v1 format")
    args = parser.parse_args()
    digest = (ROOT / "evidence/approved-digest.txt").read_text().strip()
    model = trusted_load(ROOT / "evidence/approved-model.json", digest)
    try:
        with open(args.request, encoding="utf-8-sig") as src:
            result = predict(model, json.load(src))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"Invalid request: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
