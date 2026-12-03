import logging

log = logging.getLogger(__name__)

ANSWERS = {
    1: "{}",
    2: "{}",
}

# Expected answers to the puzzle examples: {part: {example file number: answer}}.
# Leave an answer as None until you know it; -t then just shows what you got.
EXAMPLES = {
    1: {1: None},
    2: {1: None},
}


def parse_input(data):
    # Function for parsing input.
    data_list = data.splitlines()
    return data_list


def part1(parsed_data):
    total_value = 0
    return total_value


def part2(parsed_data):
    total_value = 0
    return total_value
