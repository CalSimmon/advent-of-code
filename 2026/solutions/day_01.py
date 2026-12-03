import logging
import math

log = logging.getLogger(__name__)

ANSWERS = {
    1: "The product of the 3 most common is {}.",
    2: "The product of the 3 least common is {}.",
}

EXAMPLES = {
    1: {1: 186276},
    2: {1: 193050},
}


def parse_input(data):
    data_list = [int(x) for x in data.splitlines()]
    counter = {}
    for id in data_list:
        if id in counter.keys():
            counter[id] += 1
        else:
            counter[id] = 1

    return counter


def part1(parsed_data):
    sorted_counter = list(
        dict(sorted(parsed_data.items(), key=lambda item: item[1], reverse=True)).keys()
    )[:3]

    log.debug("Top three are: %s", sorted_counter)

    return math.prod(sorted_counter)


def part2(parsed_data):
    sorted_counter = list(
        dict(sorted(parsed_data.items(), key=lambda item: item[1])).keys()
    )[:3]

    log.debug("Bottom three are: %s", sorted_counter)

    return math.prod(sorted_counter)
