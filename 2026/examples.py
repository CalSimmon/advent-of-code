"""Check each day's solution against the puzzle examples.

Each solution module lists the example answers it should produce in EXAMPLES,
keyed by part, then by example file number (inputs/day_XX/exampleN.txt):

    EXAMPLES = {
        1: {1: 4},          # part 1 on example1.txt should give 4
        2: {1: 12, 2: 7},   # part 2 on example1.txt and example2.txt
    }

An answer of None means it hasn't been filled in yet: the case still runs so
you can see what the code gives, but it neither passes nor fails.

Used by `main.py -t` and by test_examples.py (pytest).
"""

import importlib
from dataclasses import dataclass
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_PATH / "inputs"


def input_file(day, example=None):
    name = f"example{example}.txt" if example else "input.txt"
    return INPUT_PATH / f"day_{day:02d}" / name


def implemented_days():
    return sorted(
        int(path.stem.removeprefix("day_"))
        for path in (SCRIPT_PATH / "solutions").glob("day_[0-9][0-9].py")
    )


def load(day):
    return importlib.import_module(f"solutions.day_{day:02d}")


@dataclass(frozen=True)
class Case:
    day: int
    part: int
    example: int
    expected: object

    @property
    def path(self):
        return input_file(self.day, self.example)

    @property
    def id(self):
        return f"day{self.day:02d}-part{self.part}-example{self.example}"

    @property
    def label(self):
        return f"part {self.part}, example{self.example}"


def cases(day, part=None):
    examples = getattr(load(day), "EXAMPLES", {})
    return [
        Case(day, p, example, expected)
        for p, by_example in sorted(examples.items())
        if part in (None, p)
        for example, expected in sorted(by_example.items())
    ]


def missing_input(case):
    """Why this case can't run, or None if its example file is ready."""
    if not case.path.exists():
        return f"{case.path.relative_to(SCRIPT_PATH)} not found"
    if not case.path.read_text().strip():
        return f"{case.path.relative_to(SCRIPT_PATH)} is empty"
    return None


def solve(case):
    module = load(case.day)
    parsed = module.parse_input(case.path.read_text())
    return getattr(module, f"part{case.part}")(parsed)


def report(day, part=None):
    """Print a line per example case for one day. Returns False if any failed."""
    day_cases = cases(day, part)
    if not day_cases:
        print("  No EXAMPLES set for this day")
        return True

    ok = True
    for case in day_cases:
        if reason := missing_input(case):
            print(f"  -  {case.label}: skipped, {reason}")
            continue
        try:
            actual = solve(case)
        except Exception as e:
            ok = False
            print(f"  ✗  {case.label}: raised {type(e).__name__}: {e}")
            continue
        if case.expected is None:
            print(f"  ?  {case.label}: got {actual} (no expected answer set)")
        elif actual == case.expected:
            print(f"  ✓  {case.label}: {actual}")
        else:
            ok = False
            print(f"  ✗  {case.label}: got {actual}, expected {case.expected}")
    return ok
