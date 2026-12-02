import math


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

    print(f"Top three are: {sorted_counter}")

    return math.prod(sorted_counter)


def part2(parsed_data):
    sorted_counter = list(
        dict(sorted(parsed_data.items(), key=lambda item: item[1])).keys()
    )[:3]

    print(f"Bottom three are: {sorted_counter}")

    return math.prod(sorted_counter)


def solve(part, input_path):
    with open(input_path, "r") as f:
        parsed_data = parse_input(f.read())

    answers = "\n--- ANSWERS ---"

    if part is None or part == 1:
        print("--- PART 1 ---")
        answer1 = part1(parsed_data)
        answers += f"\nPART1 - The product of the 3 most common is {answer1}."

    if part is None or part == 2:
        print("\n--- PART 2 ---")
        answer2 = part2(parsed_data)
        answers += f"\nPART2 - The product of the 3 least common is {answer2}."

    print(answers)
