from utils import read_file, timeit
import argparse
from pathlib import Path
import logging
import sys


@timeit
def aoc(data: str):
    print(data)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(levelname)s %(name)s: %(message)s",
    )
    args = sys.argv
    p = argparse.ArgumentParser()
    p.add_argument("data")
    args = p.parse_args()
    aoc(args.data)
