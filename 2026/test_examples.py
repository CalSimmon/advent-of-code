"""One pytest case per (day, part, example) listed in each solution's EXAMPLES.

Run from the 2026 folder:
    pytest                 # every day
    pytest -k day03        # one day
    pytest -k "day03 and part2"
"""

import pytest

import examples

CASES = [case for day in examples.implemented_days() for case in examples.cases(day)]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case.id)
def test_example(case):
    if reason := examples.missing_input(case):
        pytest.skip(reason)
    actual = examples.solve(case)
    if case.expected is None:
        pytest.skip(f"no expected answer set (got {actual})")
    assert actual == case.expected
