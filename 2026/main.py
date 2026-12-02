from utils import timeit, read_aoc_input
import sys
import argparse
import logging
import subprocess
import shutil
from pathlib import Path

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO, stream=sys.stdout, format="%(levelname)s %(name)s: %(message)s"
)


def run_aoc(day: int):
    base = f"aoc{day}"
    logger.info(f"running {base}")
    data = read_aoc_input(base)
    result = subprocess.run(
        ["python", "-m", f"{base}.{base}", data],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    print(result.stdout)
    logger.info(result.returncode)
    return result


def setup_aoc_day(day: int):
    cwd = Path.cwd()
    template_path = Path(cwd / "template")
    copy_path = Path(cwd / f"aoc{day}")
    try:
        shutil.copytree(template_path, copy_path, dirs_exist_ok=False)
        aoc_file = Path(copy_path / "aoc.py")
        new_aoc_file = Path(copy_path / f"aoc{day}.py")
        shutil.move(aoc_file, new_aoc_file)
    except FileExistsError:
        logger.error(f"Aborted setup, folder exists already at {copy_path}")


@timeit
def main(*args, **kwargs):
    args = sys.argv
    p = argparse.ArgumentParser()
    p.add_argument("day")
    p.add_argument("-s", "--setup", action="store_true")
    args = p.parse_args()
    day = int(args.day)
    setup = args.setup
    if setup:
        setup_aoc_day(day)
    else:
        run_aoc(day)


if __name__ == "__main__":
    main()
