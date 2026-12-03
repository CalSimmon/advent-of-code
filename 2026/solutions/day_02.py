import logging

log = logging.getLogger(__name__)

ANSWERS = {
    1: "Moved {} total spaces",
    2: "Moved {} total spaces",
}

EXAMPLES = {
    1: {1: 16},
    2: {1: 31, 2: 32},
}


def parse_input(data):
    pattern = "roygbv"
    return (pattern, data.strip())


def part1(parsed_data):
    curr_idx = 0
    pattern, data = parsed_data
    total = 0
    for c in data:
        idx = pattern.index(c)
        dist = 0
        if idx <= curr_idx:
            dist = (len(pattern) - curr_idx) + idx
        else:
            dist = idx - curr_idx
        total += dist
        curr_idx = idx
        log.debug("Moved %s spaces to next %s", dist, c)

    return total


def part2(parsed_data):
    curr_idx = 0
    pattern, data = parsed_data
    used = set(data)
    num_transitions = len(used) - 1
    transition = 0
    while used:
        max = ("", 0, 0)
        for c in used:
            idx = pattern.index(c)
            if idx == curr_idx:
                max = (c, 0, idx)
                break
            else:
                if idx <= curr_idx:
                    dist = (len(pattern) - curr_idx) + idx
                else:
                    dist = idx - curr_idx
                if dist > max[1]:
                    max = (c, dist, idx)
        transition += max[1]
        log.debug(
            "Transition from %s to %s is %s spaces", pattern[curr_idx], max[0], max[1]
        )
        curr_idx = max[2]
        used.remove(max[0])

    total = ((len(data) - num_transitions) * len(pattern)) + transition
    return total
