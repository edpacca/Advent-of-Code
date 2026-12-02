import time
import logging

from functools import wraps
from pathlib import Path

logger = logging.getLogger(__name__)


def read_file(path) -> str:
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
        return data


def read_lines(data: str) -> list[str]:
    return [d for d in data]


def read_aoc_input(aoc_dir: str) -> str:
    input_file = "input.txt"
    filepath = Path(Path(__file__).parent / aoc_dir / input_file)
    data = read_file(filepath)
    logger.info("reading file: %s", filepath)
    return data


def timeit(func):
    @wraps(func)
    def _wrapper(*args, **kwargs):
        start = time.monotonic()
        result = func(*args, **kwargs)
        elapsed = time.monotonic() - start
        logger.info("%s took %.6fs", func.__name__, elapsed)
        return result

    return _wrapper
