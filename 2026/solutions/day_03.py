import logging
from itertools import combinations
from bisect import insort, bisect_right
from operator import itemgetter

log = logging.getLogger(__name__)

ANSWERS = {
    1: "Map contains {} squares.",
    2: "Map contains {} squares.",
}

EXAMPLES = {
    1: {1: 2},
    2: {1: 3, 2: 5},
}


def parse_input(data):
    rows = [{y for y, c in enumerate(row) if c == "#"} for row in data.splitlines()]
    return rows


def matches_per_point(rows):
    by_y = itemgetter(1)
    seen = []
    result = {}
    for x in reversed(range(len(rows))):
        for y in rows[x]:
            insort(seen, (x, y), key=by_y)
        for y in rows[x]:
            result[(x, y)] = seen[bisect_right(seen, y, key=by_y) :]
    return result


def part1(parsed_data):
    squares = 0
    n = len(parsed_data)
    for x, cols in enumerate(parsed_data):
        for y1, y2 in combinations(sorted(cols), 2):
            x2 = x + (y2 - y1)
            if x2 < n and y1 in parsed_data[x2] and y2 in parsed_data[x2]:
                log.debug(
                    "Found square at coords: %s, %s, %s, %s",
                    (x, y1),
                    (x, y2),
                    (x2, y1),
                    (x2, y2),
                )
                squares += 1

    return squares


def part2(parsed_data):
    matches = matches_per_point(parsed_data)
    squares = 0
    point_set = set(matches)
    n = len(parsed_data)
    for (x, y), pts in matches.items():
        for x2, y2 in pts:
            diff_x = x2 - x
            diff_y = y2 - y
            if (y - diff_x) >= 0 and (x2 + diff_y) < n:
                shift_pt1 = (x + diff_y, y - diff_x)
                shift_pt2 = (x2 + diff_y, y2 - diff_x)
            else:
                continue
            if shift_pt1 in point_set and shift_pt2 in point_set:
                log.debug(
                    "Found square at coords %s, %s, %s, %s",
                    (x, y),
                    (x2, y2),
                    shift_pt1,
                    shift_pt2,
                )
                squares += 1

    return squares
