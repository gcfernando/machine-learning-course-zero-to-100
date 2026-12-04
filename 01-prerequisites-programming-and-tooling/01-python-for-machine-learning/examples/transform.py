import argparse
import logging
from pathlib import Path
from parcel_tools import parse_count

def read_counts(path):
    counts = []
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            counts.append(parse_count(line))
    return counts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).parent.parent / "data/counts.txt"))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    counts = read_counts(args.input)
    logging.info("accepted %s counts", len(counts))
    print("total parcels", sum(counts))

if __name__ == "__main__":
    main()
