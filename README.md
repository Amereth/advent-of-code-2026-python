# Advent of Code 2026 (Python)

Solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python 3.15.

## Setup

Tool versions are pinned in `mise.toml` (Python 3.15, uv).

```sh
mise install   # Python + uv
uv sync        # create .venv with dev tools
```

## Usage

```sh
uv run aoc new 1        # create src/aoc/days/day01.py, tests/test_day01.py, fetch input
uv run aoc run 1        # solve both parts against inputs/day01.txt
uv run aoc run 1 -p 2   # only part 2
uv run pytest           # run the example tests
uv run ruff check .     # lint
uv run ruff format .    # format
```

Each day is a module in `src/aoc/days/` with `part1(data: str)` and `part2(data: str)`.

## Inputs

`aoc new` downloads the day's input when `AOC_SESSION` holds your adventofcode.com session
cookie; otherwise paste it into `inputs/dayNN.txt`. Inputs are gitignored, since Advent of
Code asks that puzzle inputs not be shared publicly.
