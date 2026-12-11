"""Command line entry point: `uv run aoc run 1` or `uv run aoc new 1`."""

import argparse
import importlib
import os
import sys
import time
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / "inputs"
DAYS = ROOT / "src" / "aoc" / "days"
TESTS = ROOT / "tests"

DAY_TEMPLATE = '''"""Advent of Code {year}, day {day}: https://adventofcode.com/{year}/day/{day}"""


def parse(data: str) -> list[str]:
    return data.strip().splitlines()


def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError
'''

TEST_TEMPLATE = '''import pytest

from aoc.days import day{day:02d} as day

EXAMPLE = """\\
"""


@pytest.mark.skip(reason="add the example")
def test_part1():
    assert day.part1(EXAMPLE) == 0


@pytest.mark.skip(reason="add the example")
def test_part2():
    assert day.part2(EXAMPLE) == 0
'''


def input_path(day: int) -> Path:
    return INPUTS / f"day{day:02d}.txt"


def run(day: int, parts: list[int], path: Path | None) -> None:
    module = importlib.import_module(f"aoc.days.day{day:02d}")
    path = path or input_path(day)
    if not path.exists():
        sys.exit(f"No input at {path}. Set AOC_SESSION and run `aoc new {day}`, or paste it there.")
    data = path.read_text()
    for part in parts:
        start = time.perf_counter()
        try:
            answer = getattr(module, f"part{part}")(data)
        except NotImplementedError:
            print(f"Day {day} part {part}: not solved yet")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Day {day} part {part}: {answer}  ({elapsed:.1f} ms)")


def fetch_input(day: int) -> None:
    path = input_path(day)
    if path.exists():
        return
    session = os.environ.get("AOC_SESSION")
    if not session:
        print(f"AOC_SESSION not set; paste your input into {path.relative_to(ROOT)}")
        return
    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": "github.com/Amereth/advent-of-code-2026-python",
        },
    )
    with urllib.request.urlopen(request) as response:
        path.write_bytes(response.read())
    print(f"Downloaded {path.relative_to(ROOT)}")


def write_once(path: Path, content: str) -> None:
    if path.exists():
        print(f"Exists, left alone: {path.relative_to(ROOT)}")
        return
    path.write_text(content)
    print(f"Created {path.relative_to(ROOT)}")


def new(day: int) -> None:
    write_once(DAYS / f"day{day:02d}.py", DAY_TEMPLATE.format(year=YEAR, day=day))
    write_once(TESTS / f"test_day{day:02d}.py", TEST_TEMPLATE.format(day=day))
    INPUTS.mkdir(exist_ok=True)
    fetch_input(day)


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description=f"Advent of Code {YEAR}")
    commands = parser.add_subparsers(dest="command", required=True)

    run_cmd = commands.add_parser("run", help="solve a day against its input")
    run_cmd.add_argument("day", type=int)
    run_cmd.add_argument("-p", "--part", type=int, choices=[1, 2], help="only this part")
    run_cmd.add_argument("-i", "--input", type=Path, help="input file (default: inputs/dayNN.txt)")

    new_cmd = commands.add_parser("new", help="scaffold a day and fetch its input")
    new_cmd.add_argument("day", type=int)

    args = parser.parse_args()
    if args.command == "run":
        run(args.day, [args.part] if args.part else [1, 2], args.input)
    else:
        new(args.day)


if __name__ == "__main__":
    main()
